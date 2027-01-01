# BỘ TEST CASE – LUỒNG 4: KHÁM BỆNH VÀ BỆNH ÁN

> Dự án: KCPM – PetCare · Thành viên: Lâm
10 test case: **9 PASS, 1 FAIL, 0 BLOCKED, 0 NOT RUN**.

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu và bước thực hiện | Kết quả mong đợi | Kết quả thực tế | Trạng thái | Minh chứng |
|---|---|---|---|---|---|---|---|---|
| TC-MED-001 | FR-30 | Xem ca được phân công | Đăng nhập demo_doctor | Mở /doctor, lọc Hôm nay | Thấy ca của Milo được phân cho bác sĩ | Hiện ca của Milo được phân trong ngày | PASS |  |
| TC-MED-002 | FR-31 | Chuyển sang Đang khám | Ca Đã xác nhận | Bấm Khám bệnh, quay lại danh sách | Trạng thái là Đang khám | Trạng thái cập nhật thành Đang khám | PASS |  |
| TC-MED-003 | FR-31, FR-32, FR-33 | Lập bệnh án hợp lệ | Ca Đang khám | Triệu chứng: Bỏ ăn 2 ngày; chẩn đoán: Rối loạn tiêu hóa; đơn: Men tiêu hóa 5 ngày; 38.5°C; 12 kg; 100 bpm; tái khám 2027-01-08; Hoàn tất | Lưu thành công, ca Đã hoàn thành | Hiện thông báo lưu thành công, ca chuyển Đã hoàn thành | PASS |  |
| TC-MED-004 | FR-36 | Xem lịch sử bệnh án | Đã chạy TC-MED-003 | Mở Bệnh sử của Milo | Hiện đúng dữ liệu đã nhập | Đúng chỉ số, triệu chứng, chẩn đoán, đơn thuốc, tái khám 2027-01-08 | PASS |  |
| TC-MED-005 | FR-32 | Thiếu chẩn đoán trên giao diện | Ca Milo ngày 02/01 chưa hoàn thành | Bỏ trống chẩn đoán, Hoàn tất | Không lưu, báo phải nhập | Cuộn lên ô Chẩn đoán, báo Please fill out this field | PASS |  |
| TC-MED-006 | FR-32 | Thiếu chẩn đoán khi gửi thẳng server | Một ca mới chưa hoàn thành | Postman: gửi diagnosis rỗng | Server từ chối, ca không hoàn thành (giả định theo trường bắt buộc trên form) | Server trả 302, chấp nhận yêu cầu có chẩn đoán rỗng (BUG-MED-02) | FAIL | [postman-run.png](../evidence/medical/postman-run.png), [BUG-MED-02.png](../evidence/medical/BUG-MED-02.png) |
| TC-MED-007 | FR-34 | Upload ảnh hợp lệ | Ca chưa hoàn thành | Đính kèm .png dưới 5 MB, Hoàn tất | Lưu được và xem được file | Lưu thành công, ảnh hiển thị trong bệnh án | PASS | [TC-MED-007.png](../evidence/medical/TC-MED-007.png) |
| TC-MED-008 | FR-34, NFR-03 | Upload sai định dạng | Ca chưa hoàn thành | Đính kèm .txt (All files), Hoàn tất | Bị từ chối, báo lỗi, ca không hoàn thành | Báo chỉ chấp nhận PNG/JPG/JPEG/WEBP, ca vẫn Đang khám. Dữ liệu đã nhập bị mất (BUG-MED-01) | PASS | [TC-MED-008.png](../evidence/medical/TC-MED-008.png) |
| TC-MED-009 | FR-04, NFR-02 | Khách hàng không mở được trang khám | Đăng nhập demo_customer | Mở /doctor/exams/<id> | HTTP 403 | Hiện 403 Forbidden (giao diện và Postman) | PASS | [TC-MED-009.png](../evidence/medical/TC-MED-009.png), [postman-run.png](../evidence/medical/postman-run.png) |
| TC-MED-010 | FR-05, NFR-01 | POST thiếu CSRF | Đăng nhập demo_doctor | Postman: POST không có csrf_token | HTTP 400 | Server trả 400 | PASS | [postman-run.png](../evidence/medical/postman-run.png) |