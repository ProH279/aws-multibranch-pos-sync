# Multi-Branch Point of Sale (POS) System with Data Synchronization
Môn học: Điện toán Đám mây (Cloud Computing) - Đợt 2, HK1 2026-2027
Giảng viên hướng dẫn: ThS. Huỳnh Xuân Phụng 
# Thành viên thực hiện (Cá Nhân)
Trần Huy Hoàng MSSV 24110017
# Role: Full-Stack Cloud Developer & Solution Architect (Thiết kế kiến trúc, Frontend Offline-first, Backend Serverless, Data Pipeline)
## 2. Giới thiệu đề tài

Hệ thống quản lý bán hàng (POS) đa chi nhánh hỗ trợ hoạt động liên tục ngay cả khi mất kết nối Internet (**Offline-first**). Khi chi nhánh có mạng trở lại, dữ liệu hóa đơn và biến động tồn kho sẽ tự động đồng bộ về trung tâm, xử lý xung đột tồn kho giữa các chi nhánh và tổng hợp báo cáo doanh thu theo thời gian thực.

# Các chức năng chính (Phase 1 - 4 tuần)
- **Offline-first Web POS:** Lưu trữ danh mục sản phẩm, giỏ hàng và hóa đơn tạm thời tại trình duyệt bằng **IndexedDB** khi ngoại tuyến.
- **Data Synchronization API:** Đồng bộ dữ liệu từ chi nhánh lên Cloud thông qua **Amazon API Gateway** và **AWS Lambda**.
- **Inventory Conflict Resolution:** Xử lý xung đột trừ tồn kho đồng thời bằng cơ chế *Optimistic Locking* (`version` check) và *Atomic Counters* trên **Amazon DynamoDB**.
- **Branch Revenue Reporting:** Lưu trữ lịch sử giao dịch trên **Amazon S3**, tự động phân tích schema bằng **AWS Glue** và truy vấn báo cáo doanh thu từng chi nhánh qua **Amazon Athena**.



## 3. Kiến trúc hệ thống & Quy chuẩn AWS Learner Lab

### Kiến trúc tổng thể

![Architecture Diagram](./docs/architecture/pos-architecture.png)

### Tuân thủ quy định AWS Learner Lab
- **Region triển khai:** `us-east-1` (N. Virginia)
- **IAM Role:** Sử dụng `LabRole` mặc định (không khởi tạo IAM User/Role mới).
- **Resource Tagging:** Tất cả tài nguyên đều được gắn tag:
  - `Project`: `MultiBranch-POS`
  - `Owner`: `<24110017>`

---

## 4. Tiến độ thực hiện (4 Tuần)

- [x] **Tuần 1:** Khảo sát dịch vụ AWS, thiết kế kiến trúc, tạo khung database (DynamoDB, S3), gắn Tag và thiết lập Repository.
- [ ] **Tuần 2:** Xây dựng giao diện Web POS (IndexedDB), viết Lambda đồng bộ & xử lý xung đột tồn kho, cấu hình API Gateway.
- [ ] **Tuần 3:** Tích hợp luồng ETL (S3 -> Glue -> Athena), thiết lập giám sát CloudWatch và bảo mật API.
- [ ] **Tuần 4:** Kiểm thử toàn hệ thống (online/offline), tối ưu chi phí, dọn dẹp tài nguyên và quay video demo.

---

## 5. Định hướng mở rộng (Large-scale Special Topic)
- **Phase 2:** Dự báo nhu cầu hàng hóa (Demand Forecasting) và tự động đặt hàng bổ sung (Automatic Reordering).
- **Phase 3:** Hệ thống tích điểm & chăm sóc khách hàng thân thiết (Customer Loyalty Program).
- **Hướng nghiên cứu:** Đồng bộ dữ liệu phân tán không xung đột sử dụng cấu trúc dữ liệu **CRDTs (Conflict-free Replicated Data Types)**.

