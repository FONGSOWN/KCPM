# TEST PLAN – LUỒNG 5: HÓA ĐƠN, THANH TOÁN VÀ QUẢN TRỊ

> Dự án: KCPM – PetCare · Thành viên: Nhân
> Cập nhật: 2027-01-01

## Mục tiêu

Kiểm thử chức năng lập hóa đơn, phương thức thanh toán, in hóa đơn, phân quyền xem hóa đơn và doanh thu trên dashboard admin.

## Phạm vi

Trong phạm vi:

- Lập hóa đơn từ lịch đã hoàn thành, route `/cashier/invoices/new/<id>`.
- Phụ phí thuốc và hạng mục phụ phí.
- Phương thức thanh toán: Tiền mặt, Chuyển khoản.
- In hóa đơn, route `/invoices/<id>/print`.
- Phân quyền: chủ hóa đơn, người không sở hữu, chưa đăng nhập.
- Doanh thu trên `/admin`.

Ngoài phạm vi:

- Đặt lịch, duyệt lịch (Luồng 3).
- Bệnh án, đơn thuốc (Luồng 4).
- Quản lý thú cưng (Luồng 2).
- Đăng nhập, đăng ký chung (Luồng 1).

## Môi trường

- Hệ điều hành: Windows.
- Chạy ứng dụng: VS Code, lệnh `python app.py`, địa chỉ `http://127.0.0.1:5000`.
- Cơ sở dữ liệu: SQLite, tạo dữ liệu bằng `seed_demo.py`.

## Tài khoản

- `cashier`: thu ngân. Dùng cho TC-PAY-01, 02, 03, 08, 11.
- `nahn`: khách hàng, chủ hóa đơn INV-4. Dùng cho TC-PAY-09.
- `demo_customer`: khách hàng, không phải chủ INV-4. Dùng cho TC-PAY-10.
- `admin_demo`: quản trị. Dùng cho TC-PAY-12.

Mật khẩu không ghi trong tài liệu. Mật khẩu nằm trong environment Postman (kiểu secret) và file `.env` cục bộ, không commit lên Git.

## Dữ liệu kiểm thử

- Lịch A: lịch số 7, đã hoàn thành, có hóa đơn INV-4.
- Lịch B: cần một lịch đã hoàn thành và chưa có hóa đơn. Chưa xác định.
- Lịch C: lịch số 12, trạng thái Đã xác nhận. Cần kiểm tra lại trạng thái trước khi chạy.
- Hóa đơn INV-4: thuộc tài khoản `nahn`.
- Lịch số 6: đã có hóa đơn từ trước, không dùng cho TC-PAY-01.

## Công cụ

- Postman: collection `PetCare-Payment`, folder `Payment/Admin`, environment `PetCare-Local`.
- Newman: chưa thiết lập.
- Jenkins, SonarQube, Codecept: chưa áp dụng cho Luồng 5.

## Loại test

- Positive và negative.
- Validation dữ liệu đầu vào.
- Phân quyền (IDOR).
- CSRF và xác thực.

## Tiêu chí kết quả

- PASS: kết quả thực tế khớp kết quả mong đợi trong test case.
- FAIL: kết quả thực tế khác kết quả mong đợi, có minh chứng.
- Chưa chạy: chưa thực hiện. Không ghi kết quả.
- Mỗi kết quả có minh chứng lưu trong `docs/testing/evidence/payment/`.

## Rủi ro và lưu ý

- Tài khoản trong environment phải khớp với tài khoản ghi trong test case trước khi chạy.
- Mỗi lần đổi tài khoản: đăng xuất, xóa cookie `127.0.0.1`, rồi đăng nhập lại. Nếu không, phiên cũ vẫn được giữ.
- Biến `csrf` phải được lấy lại từ phiên đang đăng nhập. Nếu không, request đăng xuất và các request POST sẽ báo 400.
