# WORKLOG — Nhật ký thực hiện đồ án

**Đề tài:** Multi-Branch Point of Sale (POS) System with Data Synchronization  
**Sinh viên thực hiện:** Trần Huy Hoàng — MSSV: `24110017`  
**Môn học:** Điện toán đám mây (Cloud Computing)  
**Repository GitHub:** https://github.com/ProH279/aws-multibranch-pos-sync  

---

## Tuần 1: Khởi tạo đề tài, Thiết kế kiến trúc & Hạ tầng nền tảng (10/12/2026 – 11/12/2026)

* **Tổng thời gian thực hiện Tuần 1:** **6.5 giờ**
* **Môi trường AWS:** Account ID `3814-9214-1808` | Region `us-east-1` (N. Virginia)
* **Chi phí thực tế:** **`$0.00 / $50.00`**

### 1. Nhật ký phân bổ thời gian chi tiết (6.5 giờ)

| Ngày | Khung giờ | Hạng mục công việc | Thời lượng | Kết quả / Minh chứng |
| :--- | :--- | :--- | :---: | :--- |
| **10/12/2026** | 20:30 – 21:30 | Khởi tạo Repository GitHub (`aws-multibranch-pos-sync`), cấu hình Git local, thiết lập cấu trúc thư mục và viết `README.md`. | **1.0 giờ** | Repo cấu trúc chuẩn (`frontend/`, `backend/`, `analytics/`, `evidence/`). |
| **10/12/2026** | 21:30 – 23:15 | Phân tích luồng dữ liệu & Thiết kế sơ đồ kiến trúc hệ thống Serverless (`pos-architecture.html` & `.png`). | **1.75 giờ** | [00_architecture_diagram.png](evidence/week1/00_architecture_diagram.png) |
| **10/12/2026** | 23:15 – 00:00 | Khởi động AWS Academy Learner Lab, kiểm tra `IAM LabRole`, tạo S3 Bucket `pos-multibranch-datalake-24110017`, tạo 2 bảng DynamoDB (`Inventory`, `Orders` chế độ On-demand) và gắn đủ Tag. | **0.75 giờ** | [02_iam_labrole.png](evidence/week1/02_iam_labrole.png), [03_s3_bucket_tags.png](evidence/week1/03_s3_bucket_tags.png), [04_dynamodb_inventory.png](evidence/week1/04_dynamodb_inventory.png), [05_dynamodb_orders.png](evidence/week1/05_dynamodb_orders.png) |
| **11/12/2026** | 00:00 – 01:02 | Thu thập ảnh minh chứng ban đầu, kiểm tra ngân sách (`$0.00 / $50.00`), tắt Lab (`End Lab`) và khởi tạo nhật ký `WORKLOG.md`. | **1.0 giờ** | [01_lab_budget.png](evidence/week1/01_lab_budget.png) |
| **11/12/2026** | 12:58 – 14:58 | Tổ chức lại thư mục minh chứng chuẩn `evidence/week1/` trên GitHub, chuẩn hóa liên kết trực tiếp, rà soát quy định R4 và hoàn thiện báo cáo tiến độ. | **2.0 giờ** | Hoàn thiện thư mục `evidence/week1/` và `WORKLOG.md`. |
| **Tổng cộng** | | **Hoàn thành 100% mục tiêu Tuần 1** | **6.5 giờ** | |

### 2. Chi tiết hạ tầng nền tảng đã khởi tạo
* **AWS IAM:** Sử dụng quyền mặc định `LabRole` của Learner Lab (tuân thủ quy định không tạo mới IAM User/Role).
* **Amazon S3:** Bucket `pos-multibranch-datalake-24110017` (`us-east-1`, Block all public access, mã hóa SSE-S3).
* **Amazon DynamoDB:**
  * Bảng `Inventory`: Partition key `branch_id` (`String`), Sort key `product_id` (`String`), Capacity mode: **On-demand**.
  * Bảng `Orders`: Partition key `branch_id` (`String`), Sort key `order_id` (`String`), Capacity mode: **On-demand**.
* **Tagging:** Toàn bộ tài nguyên S3 và DynamoDB đều được gắn đủ 2 tag: `Project: MultiBranch-POS` và `Owner: 24110017`.

### 3. Khai báo sử dụng công cụ AI (AI Usage Disclosure)
* **GitHub Copilot (VS Code):** Hỗ trợ dựng khung mã HTML/SVG hiển thị sơ đồ kiến trúc hệ thống dựa trên các dịch vụ AWS đã thiết kế. Sinh viên trực tiếp thiết kế kiến trúc 2 phân luồng, định nghĩa khóa chính/khóa phụ DynamoDB, chỉnh sửa tọa độ luồng dữ liệu và xuất ảnh PNG độ phân giải cao.
* **Google Gemini (Web):** Hỗ trợ rà soát lỗi cấu hình Git, định dạng ảnh và đối chiếu danh mục kiểm tra kỹ thuật trên AWS Learner Lab (`LabRole`, `On-demand`, `Tagging`). Sinh viên trực tiếp thao tác trên AWS Console, chụp ảnh minh chứng thực tế và viết báo cáo.

### 4. Kế hoạch thực hiện Tuần 2
* Phát triển giao diện Web POS mô phỏng 2 chi nhánh (Store A & Store B) tích hợp lưu trữ cục bộ bằng **IndexedDB** cho phép bán hàng khi offline.
* Lập trình hàm **AWS Lambda (Python)** xử lý API đồng bộ đơn hàng và kiểm tra xung đột tồn kho (*Optimistic Locking*) trên DynamoDB.