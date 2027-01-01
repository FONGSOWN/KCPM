# BÁO CÁO TUẦN 3 – LUỒNG 5: HÓA ĐƠN, THANH TOÁN VÀ QUẢN TRỊ

> Dự án: KCPM – PetCare · Thành viên: Nhân
> Cập nhật: 2027-01-01

## Tuần trước

- Chưa triển khai kiểm thử Luồng 5.

## Tuần này

- Clone repository, cài môi trường, chạy ứng dụng và tạo dữ liệu demo bằng `seed_demo.py`.
- Thiết kế 12 test case cho hóa đơn và thanh toán. Commit `a76aafa docs(payment): design 12 test cases for invoice and payment`.
- Xây dựng request Postman trong folder `Payment/Admin`: đăng nhập, lấy CSRF, lập hóa đơn, lập hóa đơn trùng, đăng xuất, xem hóa đơn theo quyền.
- Chạy 5 test case: TC-PAY-01, TC-PAY-03, TC-PAY-09, TC-PAY-10 đạt PASS. TC-PAY-02 đang chờ xác nhận.
- Ghi kết quả vào `docs/testing/test-cases/payment.md`. Commit `1d4bf8e test(payment): record results and evidence`.
- Chụp và lưu 4 minh chứng vào `docs/testing/evidence/payment/`.
- Soạn test plan, ma trận truy xuất, báo cáo kết quả và báo cáo tuần.

## Khó khăn và cách xử lý

- Đăng xuất báo 400: biến `csrf` trong environment không khớp với phiên hiện tại. Cách xử lý: xóa cookie `127.0.0.1`, đăng nhập lại, rồi lấy CSRF mới.
- TC-PAY-10 cho 200 trong lần chạy đầu: phiên đang là `nahn`, là chủ hóa đơn INV-4 nên 200 là đúng. Cách xử lý: đăng nhập `demo_customer`, chạy lại và nhận 403.
- Lịch số 6 không lập được hóa đơn: lịch đã có hóa đơn từ trước. Cách xử lý: dùng lịch số 7 cho TC-PAY-01.
- Tài khoản và mật khẩu trong tài liệu không khớp với dữ liệu trên máy. Cách xử lý: ghi rõ tài khoản thực tế trong test plan.
- Push bị từ chối vì remote có commit mới. Cách xử lý: `git pull --rebase origin main`, rồi push lại.

## Kế hoạch tuần tới

- Xác nhận lý do 400 của TC-PAY-02 bằng nội dung thông báo và trạng thái lịch số 12.
- Chạy TC-PAY-04, 05, 06, 07, 08, 11, 12 và ghi kết quả thực tế.
- Xuất collection Postman `PetCare-Payment` vào `postman/collections/` và commit.
- Cập nhật test report và ma trận truy xuất sau khi có đủ kết quả.
