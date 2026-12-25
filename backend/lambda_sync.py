import json
import os
from datetime import datetime, timezone
from decimal import Decimal
import boto3
from boto3.dynamodb.conditions import Key
from boto3.dynamodb.types import TypeSerializer
from botocore.exceptions import ClientError

REGION = os.environ.get("AWS_REGION", "us-east-1")
INVENTORY_TABLE = os.environ.get("INVENTORY_TABLE", "Inventory")
ORDERS_TABLE = os.environ.get("ORDERS_TABLE", "Orders")

dynamodb_resource = boto3.resource("dynamodb", region_name=REGION)
dynamodb_client = boto3.client("dynamodb", region_name=REGION)
inventory_table = dynamodb_resource.Table(INVENTORY_TABLE)
serializer = TypeSerializer()

CORS_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
}


class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return int(obj) if obj % 1 == 0 else float(obj)
        return super().default(obj)


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": CORS_HEADERS,
        "body": json.dumps(body, cls=DecimalEncoder, ensure_ascii=False),
    }


def seed_inventory():
    """Nạp dữ liệu sản phẩm mẫu cho 2 chi nhánh STORE_A và STORE_B."""
    now = datetime.now(timezone.utc).isoformat()
    sample_products = [
        ("P001", "Cà phê sữa đá", 29000, 20),
        ("P002", "Trà đào cam sả", 45000, 15),
        ("P003", "Bánh mì thịt nguội", 35000, 10),
        ("P004", "Matcha đá xay", 55000, 12),
        ("P005", "Nước suối đóng chai", 15000, 50),
    ]

    inserted = 0
    with inventory_table.batch_writer() as batch:
        for branch_id in ["STORE_A", "STORE_B"]:
            for pid, name, price, qty in sample_products:
                batch.put_item(
                    Item={
                        "branch_id": branch_id,
                        "product_id": pid,
                        "product_name": name,
                        "price": price,
                        "stock_qty": qty,
                        "version": 1,
                        "updated_at": now,
                    }
                )
                inserted += 1

    return response(200, {"message": "Seeded Inventory successfully", "items_inserted": inserted})


def get_products(branch_id):
    if not branch_id:
        return response(400, {"error": "Missing query parameter: branch_id"})

    res = inventory_table.query(KeyConditionExpression=Key("branch_id").eq(branch_id))
    return response(200, {"branch_id": branch_id, "products": res.get("Items", [])})


def validate_order(payload):
    """Return an error message if an order cannot be written safely."""
    if not isinstance(payload, dict):
        return "Order must be a JSON object"

    for field in ("branch_id", "order_id"):
        value = payload.get(field)
        if not isinstance(value, str) or not value.strip() or len(value.encode("utf-8", errors="replace")) > 255:
            return f"{field} must be a non-empty string of at most 255 bytes"

    if "created_at_offline" in payload:
        timestamp = payload["created_at_offline"]
        try:
            if datetime.fromisoformat(timestamp).utcoffset() is None:
                return "created_at_offline must include a timezone"
        except (TypeError, ValueError):
            return "created_at_offline must be an ISO 8601 timestamp"

    items = payload.get("items")
    # Reserve one of DynamoDB's 100 transaction actions for the order.
    if not isinstance(items, list) or not 1 <= len(items) <= 99:
        return "items must contain between 1 and 99 products"

    product_ids = set()
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            return f"items[{index}] must be an object"

        product_id = item.get("product_id")
        if not isinstance(product_id, str) or not product_id.strip() or len(product_id.encode("utf-8", errors="replace")) > 255:
            return f"items[{index}].product_id must be a non-empty string of at most 255 bytes"
        if product_id in product_ids:
            return f"Duplicate product_id at items[{index}]"
        product_ids.add(product_id)

        for field, minimum in (("qty", 1), ("price", 0), ("expected_version", 1)):
            value = item.get(field)
            if type(value) is not int or not minimum <= value <= 2**53 - 1:
                return f"items[{index}].{field} must be an integer between {minimum} and 9007199254740991"

    return None


def sync_order(payload):
    """
    Đồng bộ 1 đơn hàng bằng DynamoDB Transaction (Atomic):
    - Kiểm tra version (Optimistic Locking) và tồn kho >= số lượng mua cho từng sản phẩm.
    - Ghi đơn hàng vào bảng Orders (chống trùng lặp bằng attribute_not_exists).
    """
    error = validate_order(payload)
    if error:
        return response(400, {"error": error})

    branch_id = payload["branch_id"]
    order_id = payload.get("order_id")
    items = payload.get("items", [])
    created_at_offline = payload.get("created_at_offline", datetime.now(timezone.utc).isoformat())

    now = datetime.now(timezone.utc).isoformat()
    total_amount = sum(int(i["price"]) * int(i["qty"]) for i in items)
    transact_items = []

    # 1. Trừ tồn kho + tăng version (Optimistic Locking)
    for item in items:
        transact_items.append(
            {
                "Update": {
                    "TableName": INVENTORY_TABLE,
                    "Key": {
                        "branch_id": {"S": branch_id},
                        "product_id": {"S": item["product_id"]},
                    },
                    "UpdateExpression": "SET stock_qty = stock_qty - :qty, version = version + :inc, updated_at = :now",
                    "ConditionExpression": "version = :expected_version AND stock_qty >= :qty",
                    "ExpressionAttributeValues": {
                        ":qty": {"N": str(int(item["qty"]))},
                        ":inc": {"N": "1"},
                        ":expected_version": {"N": str(int(item["expected_version"]))},
                        ":now": {"S": now},
                    },
                }
            }
        )

    # 2. Ghi hóa đơn vào bảng Orders (chống ghi đè đơn đã đồng bộ)
    order_record = {
        "branch_id": branch_id,
        "order_id": order_id,
        "items": items,
        "total_amount": total_amount,
        "status": "SYNCED",
        "created_at_offline": created_at_offline,
        "synced_at": now,
    }
    transact_items.append(
        {
            "Put": {
                "TableName": ORDERS_TABLE,
                "Item": {k: serializer.serialize(v) for k, v in order_record.items()},
                "ConditionExpression": "attribute_not_exists(order_id)",
            }
        }
    )

    try:
        dynamodb_client.transact_write_items(TransactItems=transact_items)
        return response(
            200,
            {
                "status": "SYNCED",
                "order_id": order_id,
                "branch_id": branch_id,
                "total_amount": total_amount,
                "synced_at": now,
            },
        )
    except ClientError as e:
        if e.response["Error"]["Code"] == "TransactionCanceledException":
            reasons = e.response.get("CancellationReasons", [])
            return response(
                409,
                {
                    "status": "CONFLICT",
                    "order_id": order_id,
                    "error": "Xung đột phiên bản tồn kho (Optimistic Locking), hết hàng, hoặc đơn hàng đã tồn tại.",
                    "reasons": [r.get("Code") for r in reasons],
                },
            )
        return response(500, {"error": str(e)})


def lambda_handler(event, context):
    # Chế độ chạy nhanh từ Lambda Test Event để nạp dữ liệu mẫu
    if event.get("action") == "seed":
        return seed_inventory()

    # Hỗ trợ cả HTTP API (v2.0) và REST API (v1.0)
    method = event.get("requestContext", {}).get("http", {}).get("method") or event.get("httpMethod", "")
    path = event.get("rawPath") or event.get("path", "")

    if method == "OPTIONS":
        return response(200, {"message": "CORS OK"})

    if method == "GET" and path.endswith("/products"):
        params = event.get("queryStringParameters") or {}
        return get_products(params.get("branch_id"))

    if method == "POST" and path.endswith("/sync/orders"):
        raw_body = event.get("body") or "{}"
        try:
            payload = json.loads(raw_body) if isinstance(raw_body, str) else raw_body
        except ValueError:
            return response(400, {"error": "Invalid JSON body"})
        return sync_order(payload)

    return response(404, {"error": f"Route not found: {method} {path}"})
