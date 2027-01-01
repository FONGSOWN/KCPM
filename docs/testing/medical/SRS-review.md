# Rà soát SRS – Luồng 4: Khám bệnh và bệnh án
Nguồn: docs/SRS_PetCare.md, app.py, templates/exam_form.html

| Mã | Yêu cầu | Tiêu chí chấp nhận | Điểm cần làm rõ |
|---|---|---|---|
| FR-30 | Xem ca khám trong ngày | Bác sĩ thấy lịch được phân công cho mình theo ngày | |
| FR-31 | Cập nhật trạng thái | Đã xác nhận → Đang khám → Đã hoàn thành | SRS không nói ca ở trạng thái khác (chờ duyệt, đã hủy) có được khám không |
| FR-32 | Lập bệnh án | Lưu được triệu chứng, chẩn đoán, đơn thuốc, nhiệt độ, cân nặng, nhịp tim | SRS không nêu trường bắt buộc và khoảng giá trị hợp lệ; form đánh dấu bắt buộc chẩn đoán và đơn thuốc |
| FR-33 | Đặt lịch tái khám | Ghi được ngày tái khám trong bệnh án | SRS không nói có được chọn ngày trong quá khứ không |
| FR-34 | Upload file bệnh án | Đính kèm được ảnh X-quang / kết quả xét nghiệm | |
| FR-36 | Lịch sử bệnh án | Bác sĩ xem toàn bộ lịch sử khám của một thú cưng | |
| FR-04, NFR-02 | Phân quyền | Vai trò không được phép nhận HTTP 403 | |
| FR-05, NFR-01 | CSRF | POST không có token hợp lệ bị từ chối | |
| NFR-03 | Upload | Chỉ PNG/JPG/JPEG/WEBP, tối đa 5 MB | |
| NFR-04 | Hiệu năng | Trang phản hồi dưới 2 giây (dưới 1.000 bệnh án) | Chưa kiểm thử tuần này |

Ghi chú: SRS viết "chuẩn đoán", cách viết đúng là "chẩn đoán".