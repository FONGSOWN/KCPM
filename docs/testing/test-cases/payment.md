# Bộ test case – Luồng 5: Hóa đơn, thanh toán và quản trị

> Dự án: PetCare (Flask + SQLite)
> Phạm vi: `/cashier`, `/cashier/invoices/new/<id>`, `/invoices/<id>/print`, `/admin` (doanh thu)
> Yêu cầu SRS liên quan: FR-40, FR-41, FR-42, FR-43, FR-44, FR-45, FR-52, NFR-02
> Tổng kết: **12 Test Case** | PASS: 4 | FAIL: 0 | BLOCKED: 0 | Chưa chạy: 8

---

## Nhóm 1: Lập hóa đơn (FR-41, FR-42)

### TC-PAY-01: Lập hóa đơn hợp lệ

- **ID:** `TC-PAY-01`
- **Mục tiêu:** Lập hóa đơn đúng khi lịch đã hoàn thành.
- **Requirement ID:** FR-41, FR-42
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Lịch A (lịch số 7) ở trạng thái Đã hoàn thành, chưa có hóa đơn. Đăng nhập `cashier`.
- **Dữ liệu kiểm thử:** Thuốc `50000`; hạng mục "Băng gạc" `20000`; phương thức Tiền mặt.
- **Các bước thực hiện:**
  1. Mở `/cashier/invoices/new/<id lịch A>`.
  2. Nhập thuốc và hạng mục, chọn Tiền mặt.
  3. Bấm Lập hóa đơn.
- **Kết quả mong đợi:** Chuyển sang trang in hóa đơn. Tổng tiền = giá dịch vụ + 50000 + 20000.
- **Kết quả thực tế:** POST trả về 302, Location có id hóa đơn 4.
- **Trạng thái:** PASSED
- **Minh chứng:** [TC-PAY-01.png](../evidence/payment/TC-PAY-01.png)

### TC-PAY-02: Không lập hóa đơn khi lịch chưa hoàn thành

- **ID:** `TC-PAY-02`
- **Mục tiêu:** Chặn lập hóa đơn cho lịch chưa khám xong.
- **Requirement ID:** FR-41
- **Loại test:** Negative Testing
- **Tiền điều kiện:** Lịch C ở trạng thái Đã xác nhận. Đăng nhập `cashier`.
- **Dữ liệu kiểm thử:** Không cần.
- **Các bước thực hiện:**
  1. Mở `/cashier/invoices/new/<id lịch C>`.
- **Kết quả mong đợi:** HTTP 400, không tạo hóa đơn.

### TC-PAY-03: Không lập hóa đơn trùng

- **ID:** `TC-PAY-03`
- **Mục tiêu:** Mỗi lịch chỉ có một hóa đơn.
- **Requirement ID:** FR-41
- **Loại test:** Negative Testing (Duplicate)
- **Tiền điều kiện:** Lịch A đã có hóa đơn từ TC-PAY-01. Đăng nhập `cashier`.
- **Dữ liệu kiểm thử:** Dữ liệu bất kỳ hợp lệ.
- **Các bước thực hiện:**
  1. Mở lại `/cashier/invoices/new/<id lịch A>` và gửi form.
- **Kết quả mong đợi:** HTTP 400, không tạo thêm hóa đơn.
- **Kết quả thực tế:** Gửi lại form cho lịch A trả về 400.
- **Trạng thái:** PASSED
- **Minh chứng:** [TC-PAY-03.png](../evidence/payment/TC-PAY-03.png)

### TC-PAY-04: Nhiều hạng mục phụ phí

- **ID:** `TC-PAY-04`
- **Mục tiêu:** Tổng phụ phí bằng tổng các hạng mục.
- **Requirement ID:** FR-42
- **Loại test:** Positive Testing (Multiple Items)
- **Tiền điều kiện:** Lịch B đã hoàn thành, chưa có hóa đơn.
- **Dữ liệu kiểm thử:** 3 hạng mục: `10000`, `20000`, `30000`.
- **Các bước thực hiện:**
  1. Thêm 3 hạng mục, bấm Lập hóa đơn.
  2. Mở trang in hóa đơn.
- **Kết quả mong đợi:** Tổng = giá dịch vụ + 60000.

### TC-PAY-05: Phí thuốc không phải số

- **ID:** `TC-PAY-05`
- **Mục tiêu:** Từ chối dữ liệu số không hợp lệ.
- **Requirement ID:** FR-42
- **Loại test:** Validation Testing (Negative)
- **Tiền điều kiện:** Lịch B chưa có hóa đơn.
- **Dữ liệu kiểm thử:** Thuốc = `abc`.
- **Các bước thực hiện:**
  1. Nhập `abc` vào ô thuốc, bấm Lập hóa đơn.
- **Kết quả mong đợi:** Hiện thông báo "Chi phí phải là số nguyên không âm." Không tạo hóa đơn.

---

## Nhóm 2: Phương thức thanh toán (FR-43)

### TC-PAY-06: Chọn chuyển khoản

- **ID:** `TC-PAY-06`
- **Mục tiêu:** Lưu đúng phương thức chuyển khoản.
- **Requirement ID:** FR-43
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Một lịch đã hoàn thành chưa có hóa đơn (dùng lịch B nếu TC-PAY-04 chưa lấy).
- **Dữ liệu kiểm thử:** Chuyển khoản.
- **Các bước thực hiện:**
  1. Chọn Chuyển khoản, lập hóa đơn.
  2. Mở trang in.
- **Kết quả mong đợi:** Hóa đơn ghi "Chuyển khoản".

### TC-PAY-07: Phương thức không hợp lệ

- **ID:** `TC-PAY-07`
- **Mục tiêu:** Kiểm tra hệ thống xử lý phương thức ngoài danh sách cho phép.
- **Requirement ID:** FR-43
- **Loại test:** Negative / Boundary
- **Tiền điều kiện:** Lịch có đủ điều kiện lập hóa đơn.
- **Dữ liệu kiểm thử:** Sửa giá trị `payment_method` thành `Thẻ` (dùng Postman hoặc F12).
- **Các bước thực hiện:**
  1. Gửi form với phương thức `Thẻ`.
- **Kết quả mong đợi:** Từ chối. Nếu hệ thống tự đổi sang Tiền mặt, ghi đúng hành vi đó và trạng thái FAIL.

---

## Nhóm 3: In và xem hóa đơn (FR-44, FR-45)

### TC-PAY-08: In hóa đơn

- **ID:** `TC-PAY-08`
- **Mục tiêu:** Trang in hiển thị đủ thông tin.
- **Requirement ID:** FR-44
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Hóa đơn của TC-PAY-01 đã tồn tại. Đăng nhập `cashier`.
- **Dữ liệu kiểm thử:** `/invoices/<id>/print`.
- **Các bước thực hiện:**
  1. Mở trang in.
- **Kết quả mong đợi:** Hiện tên khách, tên thú cưng, dịch vụ, các hạng mục và tổng tiền.

### TC-PAY-09: Khách xem hóa đơn của mình

- **ID:** `TC-PAY-09`
- **Mục tiêu:** Khách hàng xem được hóa đơn thuộc về mình.
- **Requirement ID:** FR-45, NFR-02
- **Loại test:** Authorization (Positive)
- **Tiền điều kiện:** Hóa đơn INV-4 (của lịch A) thuộc tài khoản `nahn`. Đăng nhập `nahn`.
- **Dữ liệu kiểm thử:** `/invoices/4/print`.
- **Các bước thực hiện:**
  1. Mở trang in hóa đơn INV-4.
- **Kết quả mong đợi:** HTTP 200, hiển thị hóa đơn.
- **Kết quả thực tế:** GET trang in trả về 200 khi đăng nhập bằng chủ hóa đơn.
- **Trạng thái:** PASSED
- **Minh chứng:** [TC-PAY-09.png](../evidence/payment/TC-PAY-09.png)

### TC-PAY-10: Khách xem hóa đơn của người khác (IDOR)

- **ID:** `TC-PAY-10`
- **Mục tiêu:** Chặn khách hàng xem hóa đơn của khách khác.
- **Requirement ID:** NFR-02, FR-45
- **Loại test:** Security / Authorization (IDOR)
- **Tiền điều kiện:** Hóa đơn INV-4 thuộc tài khoản `nahn`. Đăng nhập `demo_customer` (không phải chủ hóa đơn).
- **Dữ liệu kiểm thử:** `/invoices/4/print`.
- **Các bước thực hiện:**
  1. Đăng nhập khách hàng không sở hữu hóa đơn.
  2. Mở trang in hóa đơn đó.
- **Kết quả mong đợi:** HTTP 403.
- **Kết quả thực tế:** GET trang in trả về 403 khi đăng nhập bằng khách không sở hữu.
- **Trạng thái:** PASSED
- **Minh chứng:** [TC-PAY-10.png](../evidence/payment/TC-PAY-10.png)

---

## Nhóm 4: Phân quyền và bảo vệ (NFR-02, FR-04)

### TC-PAY-11: Chưa đăng nhập không lập hóa đơn

- **ID:** `TC-PAY-11`
- **Mục tiêu:** Trang thu ngân yêu cầu đăng nhập.
- **Requirement ID:** NFR-02, FR-04
- **Loại test:** Authentication (Negative)
- **Tiền điều kiện:** Đã đăng xuất.
- **Dữ liệu kiểm thử:** `/cashier/invoices/new/<id lịch A>`.
- **Các bước thực hiện:**
  1. Mở URL trên khi chưa đăng nhập.
- **Kết quả mong đợi:** Chuyển về trang đăng nhập.

### TC-PAY-12: Doanh thu trên dashboard admin

- **ID:** `TC-PAY-12`
- **Mục tiêu:** Doanh thu trên dashboard khớp với tổng các hóa đơn.
- **Requirement ID:** FR-52
- **Loại test:** Positive / Data Consistency
- **Tiền điều kiện:** Có ít nhất một hóa đơn. Đăng nhập `admin_demo`.
- **Dữ liệu kiểm thử:** `/admin`.
- **Các bước thực hiện:**
  1. Ghi lại con số "Tổng doanh thu thu y tế" trên dashboard.
  2. Cộng tổng các hóa đơn trong danh sách của thu ngân.
- **Kết quả mong đợi:** Hai con số bằng nhau.

---

