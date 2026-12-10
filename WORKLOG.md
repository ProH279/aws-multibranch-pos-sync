# WORKLOG — Nhật ký thực hiện đồ án

**Đề tài:** Multi-Branch Point of Sale (POS) System with Data Synchronization  
**Sinh viên thực hiện:** Trần Huy Hoàng — MSSV: 24110017  
**Môn học:** Điện toán đám mây (Cloud Computing)  

---

## Tuần 1: Khởi tạo đề tài, Thiết kế kiến trúc & Hạ tầng nền tảng (10/12/2026)

### 1. Công việc đã hoàn thành
- **Khởi tạo Repository & Quản lý mã nguồn:**
  - Thiết lập cấu trúc thư mục chuẩn trên GitHub (`frontend/`, `backend/`, `analytics/`, `docs/`), cấu hình `.gitignore`, `README.md` và `WORKLOG.md`.
- **Thiết kế kiến trúc hệ thống (System Architecture):**
  - Hoàn thiện sơ đồ kiến trúc tổng thể (`docs/architecture/pos-architecture.html` và `pos-architecture.png`) gồm 2 phân luồng chính:
    1. *Real-time Sync & Inventory Conflict Resolution:* Web POS App (Offline-first với IndexedDB) $\rightarrow$ Amazon API Gateway $\rightarrow$ AWS Lambda (`LabRole`) $\rightarrow$ Amazon DynamoDB (`Inventory`, `Orders` áp dụng Optimistic Locking).
    2. *Branch Revenue Analytics Pipeline:* DynamoDB $\rightarrow$ AWS Lambda (Data Exporter) $\rightarrow$ Amazon S3 Data Lake $\rightarrow$ AWS Glue (Crawler & Data Catalog) $\rightarrow$ Amazon Athena (truy vấn SQL doanh thu theo chi nhánh).
- **Khởi tạo hạ tầng nền tảng trên AWS Learner Lab (`us-east-1` - Account ID: `3814-9214-1808`):**
  - Kiểm tra và xác nhận sử dụng quyền sẵn có `IAM Role: LabRole` (tuân thủ quy định không tự tạo IAM User/Role).
  - Tạo S3 Bucket `pos-multibranch-datalake-24110017` phục vụ lưu trữ Data Lake.
  - Tạo 2 bảng Amazon DynamoDB ở chế độ **On-demand** để tối ưu chi phí:
    - `Inventory` (PK: `branch_id` [String], SK: `product_id` [String]).
    - `Orders` (PK: `branch_id` [String], SK: `order_id` [String]).
  - Gắn đầy đủ 2 Tag chuẩn (`Project: MultiBranch-POS`, `Owner: 24110017`) cho toàn bộ tài nguyên S3 và DynamoDB.
- **Thu thập minh chứng & Theo dõi chi phí:**
  - Lưu trữ 5 ảnh chụp màn hình đầy đủ Account ID, Region và mốc thời gian tại `docs/screenshots/week1/`.
  - Kiểm tra ngân sách Lab cuối phiên: **Used $0.00 / $50.00**.

### 2. Khai báo sử dụng công cụ AI (AI Usage Disclosure)
- Sử dụng **GitHub Copilot** kết hợp bộ quy tắc thiết kế mã nguồn mở **`diagram-design`** để hỗ trợ dựng mã HTML/SVG cho sơ đồ kiến trúc hệ thống; sinh viên trực tiếp kiểm tra bố cục, hiệu chỉnh luồng dữ liệu và xuất ảnh độ phân giải cao.
- Sử dụng **Gemini** để rà soát cấu trúc tài liệu `README.md`, `WORKLOG.md` và đối chiếu checklist kỹ thuật triển khai trên AWS Learner Lab.

### 3. Kế hoạch Tuần 2
- Xây dựng giao diện Web POS mô phỏng 2 chi nhánh (Store A & Store B) tích hợp lưu trữ Offline bằng IndexedDB.
- Viết hàm AWS Lambda xử lý đồng bộ đơn hàng và kiểm tra xung đột tồn kho (Optimistic Locking) với DynamoDB.