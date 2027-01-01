# MA TRẬN TRUY XUẤT – LUỒNG 5: HÓA ĐƠN, THANH TOÁN VÀ QUẢN TRỊ

> Dự án: KCPM – PetCare · Thành viên: Nhân
> Cập nhật: 2027-01-01

## Theo yêu cầu SRS

- FR-41 (lập hóa đơn khi lịch đã hoàn thành)
  - Test case: TC-PAY-01, TC-PAY-02, TC-PAY-03
  - Kết quả: TC-PAY-01 PASS, TC-PAY-03 PASS, TC-PAY-02 chờ xác nhận lý do 400
  - Minh chứng: [TC-PAY-01.png](../evidence/payment/TC-PAY-01.png), [TC-PAY-03.png](../evidence/payment/TC-PAY-03.png)

- FR-42 (phụ phí thuốc, hạng mục, kiểm tra số)
  - Test case: TC-PAY-01, TC-PAY-04, TC-PAY-05
  - Kết quả: TC-PAY-01 PASS, TC-PAY-04 và TC-PAY-05 chưa chạy
  - Minh chứng: [TC-PAY-01.png](../evidence/payment/TC-PAY-01.png)

- FR-43 (phương thức thanh toán)
  - Test case: TC-PAY-06, TC-PAY-07
  - Kết quả: chưa chạy

- FR-44 (trang in hóa đơn)
  - Test case: TC-PAY-08
  - Kết quả: chưa chạy

- FR-45 (khách xem hóa đơn của mình)
  - Test case: TC-PAY-09, TC-PAY-10
  - Kết quả: TC-PAY-09 PASS, TC-PAY-10 PASS
  - Minh chứng: [TC-PAY-09.png](../evidence/payment/TC-PAY-09.png), [TC-PAY-10.png](../evidence/payment/TC-PAY-10.png)

- NFR-02 (bảo mật, phân quyền)
  - Test case: TC-PAY-09, TC-PAY-10, TC-PAY-11
  - Kết quả: TC-PAY-09 PASS, TC-PAY-10 PASS, TC-PAY-11 chưa chạy
  - Minh chứng: [TC-PAY-09.png](../evidence/payment/TC-PAY-09.png), [TC-PAY-10.png](../evidence/payment/TC-PAY-10.png)

- FR-04 (trang thu ngân yêu cầu đăng nhập)
  - Test case: TC-PAY-11
  - Kết quả: chưa chạy

- FR-52 (doanh thu dashboard khớp hóa đơn)
  - Test case: TC-PAY-12
  - Kết quả: chưa chạy

## Theo test case

- TC-PAY-01: FR-41, FR-42. PASS. Minh chứng [TC-PAY-01.png](../evidence/payment/TC-PAY-01.png).
- TC-PAY-02: FR-41. Chờ xác nhận. Chưa có minh chứng.
- TC-PAY-03: FR-41. PASS. Minh chứng [TC-PAY-03.png](../evidence/payment/TC-PAY-03.png).
- TC-PAY-04: FR-42. Chưa chạy.
- TC-PAY-05: FR-42. Chưa chạy.
- TC-PAY-06: FR-43. Chưa chạy.
- TC-PAY-07: FR-43. Chưa chạy.
- TC-PAY-08: FR-44. Chưa chạy.
- TC-PAY-09: FR-45, NFR-02. PASS. Minh chứng [TC-PAY-09.png](../evidence/payment/TC-PAY-09.png).
- TC-PAY-10: NFR-02, FR-45. PASS. Minh chứng [TC-PAY-10.png](../evidence/payment/TC-PAY-10.png).
- TC-PAY-11: NFR-02, FR-04. Chưa chạy.
- TC-PAY-12: FR-52. Chưa chạy.
