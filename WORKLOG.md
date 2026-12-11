# WORKLOG — Nhật ký thực hiện đồ án

**Đề tài:** Multi-Branch Point of Sale (POS) System with Data Synchronization  
**Sinh viên thực hiện:** Trần Huy Hoàng — MSSV: `24110017`  
**Repository GitHub:** https://github.com/ProH279/aws-multibranch-pos-sync  

---

## Tuần 1: Khởi tạo đề tài, Thiết kế kiến trúc & Hạ tầng nền tảng (10/12/2026 – 11/12/2026)

* **Tổng thời gian thực hiện:** **8.0 giờ**
* **Môi trường AWS:** Account `3814-9214-1808` | Region `us-east-1` | Chi phí: **`$0.00 / $50.00`**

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
* **Kiến trúc hệ thống:** [00_architecture_diagram.png](evidence/week1/00_architecture_diagram.png)
* **Phân quyền & Ngân sách Lab:** [01_lab_budget.png](evidence/week1/01_lab_budget.png), [02_iam_labrole.png](evidence/week1/02_iam_labrole.png)
* **Hạ tầng lưu trữ (Tags `Project: MultiBranch-POS`, `Owner: 24110017`):**
  * S3 Data Lake (`pos-multibranch-datalake-24110017`): [03_s3_bucket_tags.png](evidence/week1/03_s3_bucket_tags.png)
  * DynamoDB `Inventory` & `Orders` (On-demand): [04_dynamodb_inventory.png](evidence/week1/04_dynamodb_inventory.png), [05_dynamodb_orders.png](evidence/week1/05_dynamodb_orders.png)

### 3. Kế hoạch Tuần 2
* Xây dựng giao diện Web POS mô phỏng 2 chi nhánh (Store A & Store B) tích hợp lưu trữ Offline bằng IndexedDB.
* Viết hàm AWS Lambda (Python) xử lý API đồng bộ đơn hàng và kiểm tra xung đột tồn kho (Optimistic Locking) với DynamoDB.