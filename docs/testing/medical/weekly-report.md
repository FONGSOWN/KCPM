# BÁO CÁO TUẦN – LUỒNG 4: KHÁM BỆNH VÀ BỆNH ÁN

> Dự án: KCPM – PetCare · Thành viên: Lâm 

## Tuần trước
Chưa triển khai kiểm thử Luồng 4. (Sửa nếu bạn đã làm việc khác.)

## Tuần này
- Clone repository, cài môi trường, seed dữ liệu, chạy web.
- Chạy Pytest có sẵn: 48 passed, 2 failed (thuộc Luồng 2).
- Rà soát SRS, lập test plan, 10 test case, ma trận truy xuất; chuẩn bị Postman Collection.
- Chạy đủ 10 test case: 9 PASS, 1 FAIL.
- Chạy Postman folder Medical: 9 request, 8 PASS, 1 FAIL. Minh chứng: [postman-run.png](../evidence/medical/postman-run.png).
- Ghi nhận BUG-MED-02: server nhận bệnh án không có chẩn đoán. Minh chứng: [BUG-MED-02.png](../evidence/medical/BUG-MED-02.png).
- Ghi nhận BUG-MED-01: mất dữ liệu form khi upload file sai định dạng. Minh chứng: [TC-MED-008.png](../evidence/medical/TC-MED-008.png).

## Khó khăn và quan sát
- Mới bắt đầu môn học và các công cụ.
- /doctor/login chọn sẵn tab Khách hàng.
- Trang đăng nhập hiển thị mật khẩu tài khoản thử nghiệm (chuyển Luồng 1).
- SRS chưa nêu trường bắt buộc và khoảng giá trị hợp lệ của bệnh án.

## Kế hoạch tuần tới
Theo dõi sửa lỗi và chạy lại TC-MED-006, test giá trị biên, E2E với nhóm, thử Newman.