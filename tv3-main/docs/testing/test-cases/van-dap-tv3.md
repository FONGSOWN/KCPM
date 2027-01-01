# Câu hỏi vấn đáp TV3

## 9. Câu hỏi vấn đáp

1. **Em làm gì?** Kiểm chứng luồng đặt lịch theo FR-20 đến FR-25, không viết lại chức năng.
2. **Đặt lịch chạy thế nào?** Form gửi `POST /dat-lich`; server kiểm tra ngày, dịch vụ, thú cưng, giờ trống, rồi lưu với trạng thái Chờ duyệt.
3. **Chống trùng lịch thế nào?** Hai lớp: kiểm tra giờ trống, và unique index theo bác sĩ, ngày, giờ, trừ lịch đã hủy.
4. **Sao cần lớp thứ hai?** Hai người có thể cùng thấy một giờ trống rồi gửi gần như cùng lúc.
5. **Lỗi nào đáng chú ý?** Không chọn bác sĩ thì đặt được 23:45, vì code chỉ kiểm tra giờ trống khi có bác sĩ.
6. **Trùng lịch sao không trả 409?** App là web HTML: chuyển hướng (302) và hiện thông báo lỗi. Vì vậy test phải kiểm tra nội dung trang hoặc database.
7. **CSRF token là gì?** Mã gắn với phiên, gửi kèm form POST để chặn trang khác giả mạo yêu cầu. Thiếu thì nhận 400.
8. **Test biên ở đâu?** Khung đầu 08:00, khung cuối 16:00, hủy đúng 4 giờ và thiếu 1 phút.
9. **Test hủy 4 giờ sao ổn định?** Em thay đồng hồ của app bằng giờ cố định (monkeypatch).
10. **Pytest khác Newman?** Pytest gọi app qua test client và kiểm tra database; Newman gửi HTTP thật tới server đang chạy.
11. **Verification khác Validation?** Verification: đúng đặc tả không. Validation: đúng nhu cầu người dùng không.
12. **Em có dùng AI không?** Trả lời trung thực theo quy định môn học: AI hỗ trợ soạn và chạy test, còn em đã chạy lại và hiểu những gì (chỉ nói sau khi đã làm thật).
