"""Export a snapshot of synced orders for Glue and Athena.

When deployed with this filename, set the Lambda handler to
lambda_export_orders.lambda_handler.
"""

import json
from decimal import Decimal

import boto3

TABLE_NAME = "Orders"
BUCKET_NAME = "pos-multibranch-datalake-24110017"
S3_KEY = "orders/orders.json"

table = boto3.resource("dynamodb").Table(TABLE_NAME)
s3 = boto3.client("s3")


class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return int(obj) if obj % 1 == 0 else float(obj)
        return super().default(obj)


def lambda_handler(event, context):
    print("Starting DynamoDB to S3 export...")

    response = table.scan()
    orders = response.get("Items", [])
    while "LastEvaluatedKey" in response:
        response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
        orders.extend(response.get("Items", []))

    print(f"Total orders scanned: {len(orders)}")
    synced_orders = [order for order in orders if order.get("status") == "SYNCED"]

    records = [
        {
            "order_id": order["order_id"],
            "branch_id": order["branch_id"],
            "created_at_offline": order["created_at_offline"],
            "synced_at": order["synced_at"],
            "status": order["status"],
            "total_amount": order["total_amount"],
            "total_quantity": sum(item["qty"] for item in order["items"]),
        }
        for order in synced_orders
    ]
    json_lines = "\n".join(
        json.dumps(record, cls=DecimalEncoder, ensure_ascii=False)
        for record in records
    )
    total_revenue = sum(order["total_amount"] for order in synced_orders)
    s3_path = f"s3://{BUCKET_NAME}/{S3_KEY}"

    # Replace the previous snapshot so a rerun does not append duplicate rows.
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=S3_KEY,
        Body=json_lines.encode("utf-8"),
        ContentType="application/x-ndjson",
    )

    print(f"Exported orders: {len(records)}")
    print(f"Total revenue: {total_revenue} VND")
    print(f"Export successful: {s3_path}")
    return {
        "statusCode": 200,
        "message": "Export successful",
        "total_orders_scanned": len(orders),
        "exported_orders": len(records),
        "total_revenue": int(total_revenue),
        "s3_path": s3_path,
    }
