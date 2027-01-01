# BÁO CÁO KẾT QUẢ KIỂM THỬ – LUỒNG 5: HÓA ĐƠN, THANH TOÁN VÀ QUẢN TRỊ

> Dự án: KCPM – PetCare · Thành viên: Nhân
> Cập nhật: 2027-01-01

## Tổng hợp

- Tổng số test case: 12.
- Đã chạy: 5 (4 PASS, 1 chờ xác nhận).
- Chưa chạy: 7.
- FAIL: 0.

## Kết quả từng test case

- TC-PAY-01 (lập hóa đơn hợp lệ): PASS. POST trả về 302, Location có id hóa đơn 4. Minh chứng [TC-PAY-01.png](../evidence/payment/TC-PAY-01.png).
- TC-PAY-02 (lịch chưa hoàn thành): chờ xác nhận. Trả về 400 nhưng chưa kiểm tra nội dung thông báo và trạng thái lịch số 12.
- TC-PAY-03 (lập hóa đơn trùng): PASS. Gửi lại form cho lịch số 7 trả về 400. Minh chứng [TC-PAY-03.png](../evidence/payment/TC-PAY-03.png).
- TC-PAY-04 (nhiều hạng mục): chưa chạy.
- TC-PAY-05 (phí thuốc không phải số): chưa chạy.
- TC-PAY-06 (chuyển khoản): chưa chạy.
- TC-PAY-07 (phương thức không hợp lệ): chưa chạy.
- TC-PAY-08 (in hóa đơn): chưa chạy.
- TC-PAY-09 (chủ hóa đơn xem hóa đơn): PASS. Đăng nhập `nahn`, GET `/invoices/4/print` trả về 200. Minh chứng [TC-PAY-09.png](../evidence/payment/TC-PAY-09.png).
- TC-PAY-10 (người khác xem hóa đơn): PASS. Đăng nhập `demo_customer`, GET `/invoices/4/print` trả về 403. Minh chứng [TC-PAY-10.png](../evidence/payment/TC-PAY-10.png).
- TC-PAY-11 (chưa đăng nhập): chưa chạy.
- TC-PAY-12 (doanh thu dashboard): chưa chạy.

## Lỗi ghi nhận

- Chưa có lỗi nào được xác nhận trong lần chạy này.

## Ghi chú

- TC-PAY-01 dùng lịch số 7, vì lịch số 6 đã có hóa đơn từ trước.
- Lần chạy đầu của TC-PAY-10 dùng nhầm phiên `nahn`, cho kết quả 200. Đã chạy lại với `demo_customer` và cho kết quả 403 đúng kỳ vọng.
- Trước khi chuyển TC-PAY-02 sang PASS, cần xem nội dung thông báo lỗi trong tab Body và kiểm tra trạng thái lịch số 12 trong trang admin.
