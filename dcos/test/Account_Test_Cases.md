# TEST CASE – LUỒNG 1: TÀI KHOẢN VÀ PHÂN QUYỀN

**Dự án:** Website quản lý thú y PetCare  
**Phạm vi:** Đăng ký, đăng nhập, đăng xuất, kiểm tra dữ liệu tài khoản và phân quyền.  
**Người thực hiện:** Huỳnh Kiệt 
**Môi trường:** Python Flask, SQLite, trình duyệt web.

## 1. Quy ước trạng thái kiểm thử

| Trạng thái | Ý nghĩa |
|---|---|
| NOT RUN | Chưa thực hiện kiểm thử |
| PASS | Kết quả thực tế đúng với mong đợi |
| FAIL | Kết quả thực tế không đúng mong đợi |
| BLOCKED | Không thể thực hiện do lỗi môi trường hoặc thiếu điều kiện |

## 2. Kiểm thử chức năng đăng ký

| Test ID | Nội dung kiểm thử | Dữ liệu đầu vào | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|
| TC-REG-001 | Đăng ký với dữ liệu hợp lệ | Họ tên, username, email, SĐT, mật khẩu hợp lệ | Đăng ký thành công, chuyển đến trang đăng nhập | PASS |
| TC-REG-002 | Bỏ trống họ tên | full_name rỗng | Hiển thị thông báo thông tin không hợp lệ | PASS |
| TC-REG-003 | Bỏ trống username | username rỗng | Hiển thị thông báo thông tin không hợp lệ | PASS |
| TC-REG-004 | Bỏ trống email | email rỗng | Hiển thị thông báo thông tin không hợp lệ | PASS |
| TC-REG-005 | Bỏ trống số điện thoại | phone rỗng | Hiển thị thông báo thông tin không hợp lệ | PASS |
| TC-REG-006 | Bỏ trống mật khẩu | password rỗng | Hiển thị thông báo thông tin không hợp lệ | PASS |
| TC-REG-007 | Mật khẩu dưới 8 ký tự | password = 1234567 | Không cho đăng ký | PASS |
| TC-REG-008 | Email sai định dạng | email = abc123 | Không cho đăng ký | PASS |
| TC-REG-009 | Số điện thoại không hợp lệ | phone = abcxyz | Không cho đăng ký | PASS |
| TC-REG-010 | Username đã tồn tại | Username trùng tài khoản cũ | Hiển thị thông báo tên đăng nhập hoặc email đã được sử dụng | PASS |
| TC-REG-011 | Email đã tồn tại | Email trùng tài khoản cũ | Hiển thị thông báo tên đăng nhập hoặc email đã được sử dụng | PASS |
| TC-REG-012 | Kiểm tra vai trò mặc định | Đăng ký tài khoản mới | Tài khoản được tạo với vai trò CUSTOMER | PASS |

## 3. Kiểm thử chức năng đăng nhập

| Test ID | Nội dung kiểm thử | Dữ liệu đầu vào | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|
| TC-LOG-001 | Đăng nhập đúng thông tin | Username và mật khẩu chính xác | Đăng nhập thành công và chuyển đến trang phù hợp | PASS |
| TC-LOG-002 | Sai mật khẩu | Username đúng, mật khẩu sai | Không cho đăng nhập | PASS |
| TC-LOG-003 | Username không tồn tại | Username không có trong hệ thống | Không cho đăng nhập | PASS |
| TC-LOG-004 | Bỏ trống username | Username rỗng | Không cho đăng nhập | PASS |
| TC-LOG-005 | Bỏ trống mật khẩu | Password rỗng | Không cho đăng nhập | PASS |
| TC-LOG-006 | Tài khoản bị vô hiệu hóa | Tài khoản có is_active = 0 | Không cho đăng nhập | BLOCKED |
| TC-LOG-007 | Đăng nhập bằng tài khoản CUSTOMER | Tài khoản khách hàng hợp lệ | Xác thực thành công | PASS |
| TC-LOG-008 | Đăng nhập bằng tài khoản DOCTOR | Tài khoản bác sĩ hợp lệ | Xác thực thành công | PASS |
| TC-LOG-009 | Đăng nhập bằng tài khoản CASHIER | Tài khoản thu ngân hợp lệ | Xác thực thành công | PASS |
| TC-LOG-010 | Đăng nhập bằng tài khoản ADMIN | Tài khoản quản trị hợp lệ | Xác thực thành công | PASS |

## 4. Kiểm thử chức năng đăng xuất

| Test ID | Nội dung kiểm thử | Dữ liệu đầu vào | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|
| TC-OUT-001 | Đăng xuất khi đã đăng nhập | Người dùng đang đăng nhập, gửi POST /logout hợp lệ | Hệ thống xóa session và chuyển về trang đăng nhập | PASS |
| TC-OUT-002 | Truy cập trang cần đăng nhập sau đăng xuất | Đăng xuất rồi truy cập trang được bảo vệ | Hệ thống yêu cầu đăng nhập lại | PASS |
| TC-OUT-003 | Gửi GET đến endpoint đăng xuất | GET /logout | Phương thức không được hỗ trợ | BLOCKED |
| TC-OUT-004 | Gửi POST đăng xuất không có CSRF token hợp lệ | POST /logout thiếu hoặc sai CSRF token | Hệ thống từ chối yêu cầu | BLOCKED |

## 5. Kiểm thử phân quyền

| Test ID | Nội dung kiểm thử | Tiền điều kiện | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|
| TC-AUTH-001 | CUSTOMER truy cập chức năng quản lý thú cưng | Đăng nhập CUSTOMER | Được phép truy cập | PASS |
| TC-AUTH-002 | CUSTOMER truy cập trang quản trị | Đăng nhập CUSTOMER | Bị từ chối truy cập | PASS |
| TC-AUTH-003 | DOCTOR truy cập trang chỉ dành cho ADMIN | Đăng nhập DOCTOR | Bị từ chối truy cập | PASS |
| TC-AUTH-004 | CASHIER truy cập trang chỉ dành cho ADMIN | Đăng nhập CASHIER | Bị từ chối truy cập | PASS |
| TC-AUTH-005 | ADMIN truy cập trang quản trị | Đăng nhập ADMIN | Được phép truy cập | PASS |
| TC-AUTH-006 | Người chưa đăng nhập truy cập chức năng yêu cầu đăng nhập | Chưa đăng nhập | Chuyển hướng đến trang đăng nhập | PASS |
| TC-AUTH-007 | Người dùng truy cập endpoint không thuộc quyền của mình | Đăng nhập bằng vai trò không được cấp quyền | Hệ thống từ chối với lỗi 403 | PASS |

## 6. Dữ liệu kiểm thử đề xuất

| Trường dữ liệu | Giá trị |
|---|---|
| Họ tên | Nguyễn Văn Đạt |
| Username | test_account_01 |
| Email | test01@petcare.vn |
| Số điện thoại | 0909123456 |
| Mật khẩu | Test@123456 |
| Địa chỉ | Quận 5, TP.HCM |

**Lưu ý:** Khi chạy lại kiểm thử đăng ký, cần đổi username và email để tránh dữ liệu trùng đã được tạo từ lần chạy trước.

## 7. Quy trình thực hiện kiểm thử

1. Khởi động ứng dụng PetCare.
2. Mở trình duyệt và truy cập website.
3. Chuẩn bị tài khoản thử nghiệm theo từng vai trò.
4. Thực hiện lần lượt từng Test Case.
5. Ghi nhận kết quả thực tế.
6. Chụp ảnh màn hình làm bằng chứng.
7. Đánh dấu PASS, FAIL hoặc BLOCKED.
8. Ghi nhận lỗi nếu kết quả không đúng mong đợi.

## 8. Bảng tổng hợp kết quả

| Chỉ tiêu | Số lượng |
|---|---:|
| Tổng số Test Case | 33 |
| Số Test Case đã thực hiện | 0 |
| PASS | 30 |
| FAIL | 0 |
| BLOCKED | 3 |
| NOT RUN | 0 |
