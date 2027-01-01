# TEST PLAN – LUỒNG 4: KHÁM BỆNH VÀ BỆNH ÁN

> Dự án: KCPM – PetCare · Thành viên: Lâm 

## Mục tiêu và phạm vi
Kiểm thử xem ca khám, trạng thái ca, lập bệnh án, tái khám, upload, lịch sử bệnh án (FR-30 đến FR-34, FR-36), phân quyền và CSRF. Ngoài phạm vi: lịch trực (FR-35), hóa đơn.

## Môi trường
- Windows, VS Code, Command Prompt; web tại http://127.0.0.1:5000
- Cấu hình chung: .env.example. Bí mật (.env, mật khẩu) không commit.
- Dữ liệu: seed_demo.py (demo_doctor, demo_customer, demo_cashier)

## Loại test
Positive, negative, phân quyền, bảo mật (CSRF), thủ công trên giao diện, Postman.

## Tiêu chí
PASS khi kết quả thực tế khớp toàn bộ kết quả mong đợi. Không ghi kết quả khi chưa chạy.