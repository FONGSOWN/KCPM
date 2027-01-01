# BÁO CÁO KẾT QUẢ KIỂM THỬ – LUỒNG 4: KHÁM BỆNH VÀ BỆNH ÁN

> Dự án: KCPM – PetCare · Thành viên: Lâm 

| Bộ kiểm thử | Đã chạy | PASS | FAIL | Chưa chạy |
|---|---|---|---|---|
| Test case Luồng 4 | 10 | 9 | 1 | 0 |
| Postman, folder Medical (9 request) | 9 | 8 | 1 | 0 |
| Pytest có sẵn của cả dự án | 50 | 48 | 2 | 0 |

Hai test Pytest FAIL thuộc Luồng 2 (cân nặng âm; xóa thú cưng đã có lịch hẹn). Chưa viết Pytest riêng cho Luồng 4.

## Lỗi ghi nhận
**BUG-MED-01** (đề xuất, mức thấp đến trung bình, chờ nhóm trưởng xác nhận): form khám mất dữ liệu đã nhập khi upload file sai định dạng.
Tái hiện: mở trang khám, điền các ô, đính kèm test.txt, bấm Hoàn tất ca khám.
Mong đợi: báo lỗi và giữ dữ liệu. Thực tế: báo lỗi, dữ liệu bị mất.
Minh chứng: [TC-MED-008.png](../evidence/medical/TC-MED-008.png).

**BUG-MED-02** (đề xuất, mức trung bình đến cao): server chấp nhận bệnh án có chẩn đoán rỗng. Tái hiện: gửi POST /doctor/exams/<id> có CSRF token hợp lệ, diagnosis rỗng. Mong đợi: từ chối. Thực tế: trả 302. Nguyên nhân (đọc app.py): doctor_exam không kiểm tra diagnosis trước khi lưu; chỉ form phía trình duyệt bắt buộc.
Đã xác nhận trên giao diện: bệnh án của Mimi được lưu với “Chưa ghi nhận chẩn đoán”.
Minh chứng: [BUG-MED-02.png](../evidence/medical/BUG-MED-02.png), [postman-run.png](../evidence/medical/postman-run.png).