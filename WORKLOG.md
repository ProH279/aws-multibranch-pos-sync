# WORKLOG — Nhật ký thực hiện đồ án

**Đề tài:** Multi-Branch Point of Sale (POS) System with Data Synchronization  
**Sinh viên thực hiện:** Trần Huy Hoàng — MSSV: `24110017`  
**Repository GitHub:** https://github.com/ProH279/aws-multibranch-pos-sync  

---

## Tuần 1: Khởi tạo đề tài, Thiết kế kiến trúc & Hạ tầng nền tảng (10/12/2026 – 11/12/2026)

- **Tổng thời gian thực hiện:** **8.0 giờ**
- **Môi trường AWS:** Account `3814-9214-1808` | Region `us-east-1` | Chi phí: **`$0.00 / $50.00`**

### 1. Phân bổ thời gian thực hiện (8.0 giờ)
| Ngày | Khung giờ | Công việc thực hiện | Thời lượng |
| :--- | :--- | :--- | :---: |
| **10/12/2026** | 20:30 – 21:30 | Khởi tạo Repo GitHub, cấu hình Git, tạo cấu trúc thư mục và viết `README.md`. | **1.0 giờ** |
| **10/12/2026** | 21:30 – 23:15 | Thiết kế sơ đồ kiến trúc Serverless (`pos-architecture.html` & ảnh PNG). | **1.75 giờ** |
| **10/12/2026** | 23:15 – 00:00 | Khởi tạo hạ tầng AWS Learner Lab (`LabRole`, S3 Bucket, 2 bảng DynamoDB On-demand, Tags). | **0.75 giờ** |
| **11/12/2026** | 00:00 – 01:02 | Lưu trữ 5 ảnh minh chứng ban đầu, kiểm tra ngân sách và tắt Lab (`End Lab`). | **1.0 giờ** |
| **11/12/2026** | 12:58 – 14:58 | Tổ chức lại thư mục `evidence/week1/`, chuẩn hóa liên kết và cập nhật `WORKLOG.md`. | **2.0 giờ** |
| **11/12/2026** | 22:30 – 24:00 | Rà soát toàn bộ liên kết minh chứng trên GitHub, hiệu chỉnh định dạng báo cáo chuẩn Markdown. | **1.5 giờ** |
| **Tổng cộng** | | **Hoàn thành mục tiêu Tuần 1** | **8.0 giờ** |

### 2. Kết quả & Minh chứng (`evidence/week1/`)
- **Kiến trúc hệ thống:** [00_architecture_diagram.png](evidence/week1/00_architecture_diagram.png)
- **Phân quyền & Ngân sách Lab:** [01_lab_budget.png](evidence/week1/01_lab_budget.png), [02_iam_labrole.png](evidence/week1/02_iam_labrole.png)
- **Hạ tầng lưu trữ (Tags `Project: MultiBranch-POS`, `Owner: 24110017`):**
  - S3 Data Lake (`pos-multibranch-datalake-24110017`): [03_s3_bucket_tags.png](evidence/week1/03_s3_bucket_tags.png)
  - DynamoDB `Inventory` & `Orders` (On-demand): [04_dynamodb_inventory.png](evidence/week1/04_dynamodb_inventory.png), [05_dynamodb_orders.png](evidence/week1/05_dynamodb_orders.png)

### 3. Kế hoạch Tuần 2
- Xây dựng giao diện Web POS mô phỏng 2 chi nhánh (Store A & Store B) tích hợp lưu trữ Offline bằng IndexedDB.
- Viết hàm AWS Lambda (Python) xử lý API đồng bộ đơn hàng và kiểm tra xung đột tồn kho (Optimistic Locking) với DynamoDB.

---

## Tuần 2: Backend Sync API, Offline-First Web POS & Kiểm thử xung đột (17/12/2026 – 18/12/2026)

- **Tổng thời gian thực hiện:** **8.0 giờ** (Lũy kế: **16.0 giờ**)
- **Tuân thủ hạ tầng:** Region `us-east-1` | IAM Role: `LabRole` | Tags: `Project=MultiBranch-POS`, `Owner=24110017`

### 1. Phân bổ thời gian thực hiện & Commit GitHub (8.0 giờ)
| Giai đoạn | Hạng mục công việc | Thời lượng | Commit GitHub | Minh chứng |
| :--- | :--- | :---: | :--- | :--- |
| Giai đoạn 1 | Viết `backend/lambda_sync.py`, triển khai Lambda `pos-sync-handler` (Python, Optimistic Locking + DynamoDB Transaction), gắn `LabRole` & Tags | **2.0 giờ** | [`b35b220`](https://github.com/ProH279/aws-multibranch-pos-sync/commit/b35b220) | [02_lambda_config_tags.png](evidence/week2/02_lambda_config_tags.png) |
| Giai đoạn 1 | Chạy Test Event `SeedData` nạp 10 sản phẩm mẫu (`STORE_A`, `STORE_B`, `version=1`) vào bảng DynamoDB `Inventory` | **1.0 giờ** | [`b35b220`](https://github.com/ProH279/aws-multibranch-pos-sync/commit/b35b220) | [01_dynamodb_inventory_seeded.png](evidence/week2/01_dynamodb_inventory_seeded.png) |
| Giai đoạn 2 | Tạo HTTP API Gateway `pos-sync-api`, cấu hình routes `GET /products` & `POST /sync/orders`, bật CORS | **2.0 giờ** | [`9810ced`](https://github.com/ProH279/aws-multibranch-pos-sync/commit/9810ced) | [03a_apigateway_routes.png](evidence/week2/03a_apigateway_routes.png)<br>[03b_apigateway_cors_url.png](evidence/week2/03b_apigateway_cors_url.png) |
| Giai đoạn 2 | Kiểm thử endpoint `GET /products?branch_id=STORE_A` trên trình duyệt trả về JSON 5 sản phẩm | **0.5 giờ** | [`9810ced`](https://github.com/ProH279/aws-multibranch-pos-sync/commit/9810ced) | [04_api_test_get_products.png](evidence/week2/04_api_test_get_products.png) |
| Giai đoạn 3 | Xây dựng giao diện Web POS Offline-first (`frontend/index.html`) sử dụng IndexedDB queue & kết nối API Gateway | **1.5 giờ** | [`7ddd084`](https://github.com/ProH279/aws-multibranch-pos-sync/commit/7ddd084) | [frontend/index.html](frontend/index.html) |
| Giai đoạn 3 | Kiểm thử đồng bộ Online/Offline (`PENDING` → `SYNCED`) & kịch bản xung đột `409 CONFLICT` (2 tab trình duyệt), hoàn thiện `WORKLOG.md` | **1.0 giờ** | [`ffe6497`](https://github.com/ProH279/aws-multibranch-pos-sync/commit/ffe6497) | [05_web_pos_synced.png](evidence/week2/05_web_pos_synced.png)<br>[06_web_pos_conflict_409.png](evidence/week2/06_web_pos_conflict_409.png) |
| **Tổng cộng** | **Hoàn thành mục tiêu Tuần 2** | **8.0 giờ** | | |

### 2. Thông số triển khai Backend
- **Lambda Function:** `pos-sync-handler` (`us-east-1`, `LabRole`)
- **API Gateway (HTTP API):** `pos-sync-api`
- **Invoke URL:** `https://6shvzatwd3.execute-api.us-east-1.amazonaws.com`
- **Routes:** `GET /products?branch_id=<STORE_A|STORE_B>` và `POST /sync/orders`
- **Database:** DynamoDB `Inventory` (10 items seeded, `version=1`) & `Orders`

### 3. Ghi chú kỹ thuật
- Khắc phục lỗi `iam:CreateRole` trên AWS Academy Learner Lab bằng cách chọn `Use an existing role -> LabRole` trong mục **Additional settings -> Execution role** của Lambda.
- Cấu hình CORS (`Access-Control-Allow-Origin: *`, `Access-Control-Allow-Headers: content-type`, methods `GET, POST, OPTIONS`) cho phép Web POS client gọi API từ `http://localhost:8000`.
- Khắc phục lỗi `ERR_TIMED_OUT` khi gọi endpoint `execute-api.us-east-1.amazonaws.com` (bị treo bước TLS handshake do mạng hiện tại) bằng cách bật Cloudflare WARP (`Traffic and DNS (UDP)`).
- Kiểm thử thành công Optimistic Locking: 2 tab trình duyệt gửi đơn cùng `version` của sản phẩm `P002` — đơn đầu `SYNCED` (tồn kho giảm từ `15` xuống `14`, tăng lên `v2`), đơn sau bị từ chối với mã `409 CONFLICT`.
## Tuần 3 — Báo cáo doanh thu và giám sát trên AWS (24/12/2026)

| Hạng mục | Kết quả | Minh chứng |
| --- | --- | --- |
| Lambda và S3 | `pos-export-orders` xuất 4 đơn `SYNCED` sang `orders/orders.json`, tổng 132.000 đồng. | [Cấu hình Lambda](evidence/week3/01_lambda_export_config.png), [kết quả chạy](evidence/week3/02_lambda_export_success.png), [tệp S3](evidence/week3/03_s3_orders_json.png) |
| AWS Glue | `pos-orders-crawler` hoàn tất trong 37 giây và cập nhật Data Catalog trong `pos_analytics_db`. | [Lần chạy crawler](evidence/week3/04_glue_crawler_success.png), [schema](evidence/week3/05_glue_table_schema.png) |
| Athena | Truy vấn doanh thu theo chi nhánh và đối chiếu tổng 4 đơn, 132.000 đồng với Lambda. | [Doanh thu theo chi nhánh](evidence/week3/06_athena_revenue_branch.png), [đối chiếu tổng](evidence/week3/07_athena_revenue_reconciliation.png) |
| CloudWatch | Log ghi nhận hai lần xuất thành công. Đã cấu hình alarm `pos-export-orders-errors` theo ngưỡng `Errors >= 1` trong 5 phút. Tại thời điểm chụp ảnh, alarm ở trạng thái `Insufficient data`. | [CloudWatch Logs](evidence/week3/09_cloudwatch_logs.png), [cấu hình alarm](evidence/week3/10_cloudwatch_alarm.png) |
| Kiểm tra đầu vào API | `POST /sync/orders` trả `400` với `qty: 0` và trả `200 SYNCED` cho đơn `W3-VALIDATION-200-01` của `STORE_A`, trị giá 29.000 đồng. Qua GET sau khi đồng bộ, sinh viên xác nhận tồn kho P001 giảm 17 → 16 và phiên bản tăng 4 → 5. | [Phản hồi 400](evidence/week3/08a_api_validation_400.png), [phản hồi 200](evidence/week3/08b_api_validation_200.png) |
| Kiểm thử tích hợp | Chạy lại Lambda xuất dữ liệu và truy vấn Athena. Kết quả tăng từ 4 đơn / 132.000 đồng lên 5 đơn / 161.000 đồng, khớp với đơn mới trị giá 29.000 đồng. | [Lambda xuất lại](evidence/week3/11_lambda_reexport_5_orders.png), [Athena đối chiếu](evidence/week3/12_athena_reconciliation_5_orders.png) |

### Phân bổ thời gian dự kiến

| Hạng mục | Dự kiến |
| --- | ---: |
| Viết, triển khai Lambda xuất đơn và kiểm tra tệp S3 | 1,5 giờ |
| Thiết lập Glue, crawler và kiểm tra schema | 1 giờ |
| Viết truy vấn Athena và đối chiếu dữ liệu ban đầu | 1 giờ |
| Kiểm tra CloudWatch Logs và cấu hình alarm | 1 giờ |
| Bổ sung kiểm tra đầu vào, sửa lỗi deploy và kiểm thử API | 2 giờ |
| Kiểm thử tích hợp sau đơn mới và tổng hợp minh chứng | 1,5 giờ |
| **Tổng dự kiến** | **8 giờ** |

**Tổng thời lượng thực tế tuần 3:** 8 giờ, do sinh viên xác nhận. Thời lượng từng hạng mục trong bảng là ước tính.

**Hỗ trợ AI:** ChatGPT hỗ trợ soạn mã Lambda xuất dữ liệu, truy vấn SQL, hướng dẫn cấu hình và tổng hợp minh chứng. Sinh viên triển khai và kiểm thử trên AWS Learner Lab.

## Tuần 4 — Kiểm thử tích hợp, demo và dọn tài nguyên (01/01/2027)

**Vai trò:** Sinh viên thực hiện kiểm thử Web POS và AWS Learner Lab, quay video demo và dọn tài nguyên. ChatGPT hỗ trợ hướng dẫn kiểm thử, đối chiếu kết quả và tổng hợp minh chứng.

| Hạng mục | Kết quả | Minh chứng |
| --- | --- | --- |
| Tạo đơn khi giả lập offline | Đơn `ORD-1798749874647-622` của `STORE_A`, trị giá 29.000 đồng, được lưu vào IndexedDB với trạng thái `PENDING`. | [Đơn PENDING](evidence/week4/01_offline_order_pending.png) |
| Đồng bộ khi online | Cùng đơn chuyển sang `SYNCED`, hàng đợi còn 0 đơn. Tồn kho `P001` giảm 16 → 15, phiên bản tăng v5 → v6. | [Đơn SYNCED](evidence/week4/02_offline_order_synced.png) |
| Đối chiếu Lambda và Athena | Lambda xuất 6 đơn lên S3. Athena ghi nhận 6 dòng, 6 mã đơn duy nhất và tổng 190.000 đồng, tăng 1 đơn và 29.000 đồng so với cuối tuần 3. | [Kết quả Lambda](evidence/week4/03_lambda_export_after_offline_sync.png), [Kết quả Athena](evidence/week4/04_athena_reconciliation_after_offline_sync.png) |
| Rà soát chi phí | Learner Lab hiển thị đã sử dụng 0,10 USD trên hạn mức 50 USD tại thời điểm chụp. | [Ngân sách Learner Lab](evidence/week4/05_lab_budget.png) |
| Quay demo | Sinh viên đã quay video trình bày luồng tạo đơn offline, đồng bộ và đối chiếu doanh thu. | Video lưu riêng. |
| Dọn tài nguyên | AWS xác nhận xóa API `pos-sync-api` và Glue crawler `pos-orders-crawler`. | [Xóa API Gateway](evidence/week4/06a_cleanup_api_gateway.png), [Xóa Glue crawler](evidence/week4/09a_cleanup_glue_crawler.png) |
| Dọn Glue Catalog và Lambda | Xóa database `pos_analytics_db` và hai hàm Lambda của đồ án. | [Glue Catalog](evidence/week4/09b_cleanup_glue_catalog.png), [Lambda](evidence/week4/06b_cleanup_lambda.png) |
| Dọn CloudWatch | Xóa alarm và hai log group Lambda của đồ án. | [Alarm](evidence/week4/10a_cleanup_cloudwatch_alarm.png), [Log groups](evidence/week4/10b_cleanup_cloudwatch_logs.png) |
| Dọn DynamoDB và S3 | Xóa hai bảng `Inventory`, `Orders` và bucket `pos-multibranch-datalake-24110017`. | [DynamoDB](evidence/week4/07_cleanup_dynamodb.png), [S3](evidence/week4/08_cleanup_s3.png) |
| Kết thúc Learner Lab | Sau khi dọn tài nguyên, Learner Lab hiển thị 0,10 USD đã dùng trên hạn mức 50 USD. Bộ đếm phiên về 00:00. | [Ngân sách cuối buổi](evidence/week4/11_lab_budget_final.png), [Kết thúc phiên](evidence/week4/12_end_lab.png) |

### Phân bổ thời gian ước tính

| Công việc | Thời lượng ước tính |
| --- | ---: |
| Khởi chạy Web POS, xử lý lỗi đường dẫn và kiểm thử offline → online | 2 giờ |
| Kiểm tra tồn kho, chạy Lambda và đối chiếu Athena | 1,5 giờ |
| Chuẩn bị kịch bản, quay và xem lại video demo | 1,5 giờ |
| Rà soát ngân sách, dọn tài nguyên và kết thúc Learner Lab | 2 giờ |
| Tổng hợp minh chứng và cập nhật WORKLOG | 1 giờ |
| **Tổng phân bổ** | **8 giờ** |

**Tổng thời lượng thực tế tuần 4:** 8 giờ, do sinh viên xác nhận. Thời lượng từng hạng mục, bao gồm thời gian làm video demo, là ước tính.
