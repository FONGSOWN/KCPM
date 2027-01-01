# BÁO CÁO THỰC THI KIỂM THỬ – LUỒNG 1

**Dự án:** Website quản lý thú y PetCare  
**Luồng kiểm thử:** Tài khoản và phân quyền  
**Người thực hiện:** Huỳnh Kiệt  
**Môi trường:** Python Flask, SQLite, trình duyệt web

## 1. Mục tiêu

Thực hiện kiểm thử các chức năng đăng ký, đăng nhập, đăng xuất, kiểm tra dữ liệu tài khoản và phân quyền người dùng trên hệ thống PetCare.

## 2. Kết quả thực thi

| Chỉ tiêu | Số lượng |
|---|---:|
| Tổng số Test Case | 33 |
| PASS | 30 |
| FAIL | 0 |
| BLOCKED | 3 |
| NOT RUN | 0 |

## 3. Các Test Case chưa thể thực hiện

| Test ID | Nội dung | Lý do |
|---|---|---|
| TC-LOG-006 | Tài khoản bị vô hiệu hóa | Chưa thực hiện được thao tác kiểm thử trên database |
| TC-OUT-003 | Gửi GET đến endpoint đăng xuất | Không thể sử dụng Postman |
| TC-OUT-004 | POST đăng xuất thiếu CSRF token | Không thể sử dụng Postman |

## 4. Nhận xét

Các Test Case đã thực hiện cho thấy những chức năng đăng ký, đăng nhập và phân quyền cơ bản hoạt động đúng theo kết quả mong đợi.

Tuy nhiên, vẫn còn 3 Test Case ở trạng thái BLOCKED do hạn chế về điều kiện kiểm thử và công cụ hỗ trợ. Vì vậy, chưa thể kết luận toàn bộ chức năng tài khoản và phân quyền đã được kiểm thử hoàn chỉnh.

## 5. Kết luận

Luồng 1 đã hoàn thành phần lớn hoạt động kiểm thử chức năng. Các kết quả thực tế, trạng thái kiểm thử và những trường hợp chưa thể thực hiện đã được ghi nhận để phục vụ việc đánh giá và hoàn thiện hệ thống.