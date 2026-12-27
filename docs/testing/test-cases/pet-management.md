# BỘ TEST CASE – LUỒNG 2: QUẢN LÝ THÚ CƯNG (PET MANAGEMENT)

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y (Flask + SQLite)  
> **Phạm vi:** `/pets`, `/pets/new`, `/pets/<id>/edit`, `/pets/<id>/delete`, `/pets/<id>/vaccinations` (và tương tác `/login`, `/dat-lich` trong E2E)  
> **Yêu cầu SRS liên quan:** FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-04, FR-05, NFR-01, NFR-02, NFR-03, NFR-04  
> **Tổng hợp kết quả thực thi:** **25 Test Case** — **23 PASS (92%)**, **2 FAIL (8%: `TC-PET-09`, `TC-E2E-01`)**, **0 NOT RUN**, **0 BLOCKED**  
> **Tài liệu liên quan:** [SRS-review.md](../pet-management/SRS-review.md), [traceability-matrix.md](../pet-management/traceability-matrix.md), [test-report.md](../pet-management/test-report.md), [final-report.md](../pet-management/final-report.md)

---

## Nhóm 1: Authentication, Authorization & Xem danh sách thú cưng

### TC-PET-01: Truy cập `/pets` khi chưa đăng nhập
- **ID:** `TC-PET-01`
- **Mục tiêu:** Kiểm tra hệ thống chặn người dùng chưa đăng nhập truy cập trang danh sách thú cưng và chuyển hướng về trang đăng nhập.
- **Requirement ID:** FR-11, FR-04
- **Loại test:** Authentication Testing (Negative)
- **Tiền điều kiện:** Chưa đăng nhập (không có session cookie).
- **Dữ liệu kiểm thử:** `GET /pets`
- **Các bước thực hiện:**
  1. Xóa toàn bộ cookie phiên làm việc.
  2. Gửi `GET /pets` (không follow redirect).
- **Kết quả mong đợi:** HTTP `302 Found`, header `Location` chứa `/login?next=/pets`.
- **Kết quả thực tế:** HTTP `302 Found`, redirect về `/login` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-02: Xem danh sách thú cưng với tài khoản CUSTOMER
- **ID:** `TC-PET-02`
- **Mục tiêu:** Xác nhận khách hàng đã đăng nhập xem được danh sách (và thông tin chi tiết trên card) các thú cưng thuộc sở hữu của mình, không thấy thú cưng của khách hàng khác.
- **Requirement ID:** FR-11
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản role `CUSTOMER`.
- **Dữ liệu kiểm thử:** `GET /pets`
- **Các bước thực hiện:**
  1. Đăng nhập thành công qua `POST /login`.
  2. Gửi `GET /pets`.
- **Kết quả mong đợi:** HTTP `200 OK`, `Content-Type: text/html`, hiển thị danh sách thú cưng thuộc customer đang đăng nhập (không hiển thị thú cưng của customer khác).
- **Kết quả thực tế:** HTTP `200 OK`, trả về trang HTML danh sách thú cưng, chỉ hiển thị pet của customer đang đăng nhập (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-03: Role không phải CUSTOMER truy cập `/pets`
- **ID:** `TC-PET-03`
- **Mục tiêu:** Kiểm tra phân quyền RBAC từ chối vai trò không phải `CUSTOMER` (như `DOCTOR` hoặc `ADMIN`) khi truy cập route quản lý thú cưng của khách hàng.
- **Requirement ID:** FR-04, NFR-02
- **Loại test:** Authorization Testing (RBAC Negative)
- **Tiền điều kiện:** Đã đăng nhập bằng tài khoản `ADMIN` hoặc `DOCTOR`.
- **Dữ liệu kiểm thử:** `GET /pets`, `GET /pets/new`
- **Các bước thực hiện:**
  1. Đăng nhập bằng tài khoản `DOCTOR` (hoặc `ADMIN`).
  2. Gửi `GET /pets`.
- **Kết quả mong đợi:** HTTP `403 Forbidden`.
- **Kết quả thực tế:** Server trả về HTTP `403 Forbidden` (đạt trên Pytest).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt)

---

## Nhóm 2: Thêm thú cưng (Create Pet) & Upload ảnh

### TC-PET-04: Mở form thêm thú cưng mới
- **ID:** `TC-PET-04`
- **Mục tiêu:** Xác nhận khách hàng mở được form thêm thú cưng mới kèm CSRF token hợp lệ.
- **Requirement ID:** FR-10, FR-05
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập với role `CUSTOMER`.
- **Dữ liệu kiểm thử:** `GET /pets/new`
- **Các bước thực hiện:**
  1. Gửi `GET /pets/new`.
- **Kết quả mong đợi:** HTTP `200 OK`, form chứa input `csrf_token`, `name`, `species`.
- **Kết quả thực tế:** HTTP `200 OK`, HTML form có chứa `csrf_token` và các trường nhập liệu (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-05: Thêm thú cưng hợp lệ với đầy đủ thông tin
- **ID:** `TC-PET-05`
- **Mục tiêu:** Kiểm tra chức năng thêm mới thú cưng khi nhập đầy đủ các trường thông tin hợp lệ.
- **Requirement ID:** FR-10
- **Loại test:** Positive Testing (Equivalence Partitioning - Valid)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `name="Buddy"`, `species="Chó"`, `breed="Golden Retriever"`, `birth_date="2022-05-10"`, `gender="Đực"`, `weight="12.5"`, `medical_history="Khỏe mạnh"`, `allergies="Không"`
- **Các bước thực hiện:**
  1. Lấy `csrf_token` từ `/pets/new`.
  2. Gửi `POST /pets/new` với dữ liệu trên.
- **Kết quả mong đợi:** HTTP `302 Found` redirect về `/pets`; khi `GET /pets` thấy xuất hiện `"Buddy"`.
- **Kết quả thực tế:** HTTP `302 Found` redirect về `/pets`, lưu bản ghi vào SQLite và hiển thị `"Buddy"` trên `/pets` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-06: Thêm thú cưng chỉ với các trường bắt buộc
- **ID:** `TC-PET-06`
- **Mục tiêu:** Kiểm tra thêm thú cưng thành công khi chỉ điền hai trường bắt buộc (`name`, `species`) và bỏ trống các trường tùy chọn.
- **Requirement ID:** FR-10
- **Loại test:** Equivalence Partitioning (Minimal Valid)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `name="Miu"`, `species="Mèo"`, các trường khác để trống.
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` chỉ với `csrf_token`, `name`, `species`.
- **Kết quả mong đợi:** HTTP `302 Found` redirect về `/pets`; thú cưng `"Miu"` được lưu vào DB.
- **Kết quả thực tế:** HTTP `302 Found` redirect về `/pets`, bản ghi `"Miu"` được lưu vào DB (đạt trên Pytest).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt)

### TC-PET-07: Thêm thú cưng thiếu trường bắt buộc (`name`, `species`)
- **ID:** `TC-PET-07`
- **Mục tiêu:** Kiểm tra validation từ chối tạo thú cưng khi thiếu `name` và `species`.
- **Requirement ID:** FR-10
- **Loại test:** Validation Testing (Negative)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `name=""`, `species=""`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` với `name` và `species` rỗng.
- **Kết quả mong đợi:** Không redirect (HTTP `200 OK`), render lại form kèm thông báo lỗi `"Tên và loài thú cưng là bắt buộc."`, không tạo bản ghi mới trong DB.
- **Kết quả thực tế:** HTTP `200 OK`, không có header `Location` redirect, render lại form kèm thông báo lỗi và không lưu DB (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-08: Boundary Value – Độ dài `name` vượt quá 100 ký tự
- **ID:** `TC-PET-08`
- **Mục tiêu:** Kiểm tra xử lý biên khi nhập tên thú cưng dài vượt quá giới hạn 100 ký tự.
- **Requirement ID:** FR-10
- **Loại test:** Boundary Value Analysis
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `name = "A" * 150`, `species = "Chó"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` với `name` dài 150 ký tự.
  2. Kiểm tra bản ghi trong DB.
- **Kết quả mong đợi:** Hệ thống không lỗi 500; lưu `name` được cắt tối đa 100 ký tự (`name[:100]`).
- **Kết quả thực tế:** Không phát sinh lỗi 500; dữ liệu lưu trong DB được cắt còn đúng 100 ký tự (đạt trên Pytest).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt)

### TC-PET-09: Boundary Value – Cân nặng âm (`weight = -5`)
- **ID:** `TC-PET-09`
- **Mục tiêu:** Kiểm tra hệ thống có từ chối giá trị cân nặng âm (`weight = -5`) khi tạo thú cưng hay không.
- **Requirement ID:** FR-10
- **Loại test:** Boundary Value Analysis / Validation
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `name="TestWeight"`, `species="Chó"`, `weight="-5"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` với `weight="-5"`.
- **Kết quả mong đợi:** Mong đợi hệ thống từ chối cân nặng âm (HTTP `200 OK`, hiển thị lỗi validation).
- **Kết quả thực tế:** **BUG-PET-01** — Server trả về `302 Found` redirect về `/pets`, chấp nhận và lưu cân nặng âm (`-5`) vào DB mà không báo lỗi validation (`AssertionError: assert 302 == 200`).
- **Trạng thái:** **FAIL**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [07-pytest-results.png](../evidence/pet-management/07-pytest-results.png), [09-bug-reports.png](../evidence/pet-management/09-bug-reports.png)

### TC-PET-10: Tạo thú cưng với CSRF token không hợp lệ
- **ID:** `TC-PET-10`
- **Mục tiêu:** Kiểm tra cơ chế bảo vệ CSRF từ chối yêu cầu tạo thú cưng có `csrf_token` sai hoặc không khớp session.
- **Requirement ID:** FR-05, NFR-01
- **Loại test:** Security Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`.
- **Dữ liệu kiểm thử:** `csrf_token="invalid-token"`, `name="Hacker Pet"`, `species="Mèo"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` với `csrf_token="invalid-token"`.
- **Kết quả mong đợi:** HTTP `400 Bad Request`, thú cưng không được tạo.
- **Kết quả thực tế:** HTTP `400 Bad Request`, yêu cầu bị từ chối và không tạo bản ghi (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-11: Upload ảnh thú cưng hợp lệ (PNG)
- **ID:** `TC-PET-11`
- **Mục tiêu:** Kiểm tra upload ảnh định dạng `.png` hợp lệ (< 5 MB) khi tạo thú cưng.
- **Requirement ID:** FR-14, NFR-03
- **Loại test:** Positive Testing (File Upload)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** File ảnh PNG hợp lệ (< 5 MB), `name="PhotoPet"`, `species="Mèo"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` dạng `multipart/form-data` kèm file `pet.png`.
- **Kết quả mong đợi:** HTTP `302 Found`, file được lưu vào `static/uploads/pets/` với tên ngẫu nhiên, `image_path` lưu trong DB.
- **Kết quả thực tế:** HTTP `302 Found`, file ảnh được lưu vào thư mục `uploads/pets/*.png` và ghi nhận `image_path` trong DB (đạt trên Pytest).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt)

### TC-PET-12: Upload file sai định dạng (`.exe` / `.txt`)
- **ID:** `TC-PET-12`
- **Mục tiêu:** Kiểm tra hệ thống chặn upload file không thuộc danh sách định dạng ảnh cho phép (PNG/JPG/JPEG/WEBP).
- **Requirement ID:** FR-14, NFR-03
- **Loại test:** Security / Negative Testing (File Upload)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** File `malware.exe` (hoặc `note.txt`), `name="BadFilePet"`, `species="Chó"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` dạng `multipart/form-data` kèm file `.exe`.
- **Kết quả mong đợi:** HTTP `200 OK` (render lại form), flash lỗi `"Chỉ chấp nhận ảnh định dạng PNG, JPG, JPEG hoặc WEBP."`, không lưu file và không tạo pet.
- **Kết quả thực tế:** HTTP `200 OK`, từ chối upload với thông báo flash lỗi định dạng, không lưu file và không tạo pet (đạt trên Pytest).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt)

### TC-PET-13: Upload file vượt quá giới hạn 5 MB
- **ID:** `TC-PET-13`
- **Mục tiêu:** Kiểm tra giới hạn dung lượng upload tối đa 5 MB (`MAX_CONTENT_LENGTH`).
- **Requirement ID:** FR-14, NFR-03
- **Loại test:** Boundary Value Analysis (File Size > 5 MB)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** File `.png` kích thước 5.5 MB (> 5 * 1024 * 1024 bytes).
- **Các bước thực hiện:**
  1. Gửi `POST /pets/new` với file 5.5 MB.
- **Kết quả mong đợi:** HTTP `413 Request Entity Too Large` (Flask `MAX_CONTENT_LENGTH`).
- **Kết quả thực tế:** Server trả về HTTP `413 Request Entity Too Large` (đạt trên Pytest).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt)

---

## Nhóm 3: Xem chi tiết, Chỉnh sửa thú cưng (Update Pet) & IDOR

### TC-PET-14: Mở form xem chi tiết / chỉnh sửa thú cưng
- **ID:** `TC-PET-14`
- **Mục tiêu:** Xác nhận khách hàng mở được trang chi tiết/chỉnh sửa của thú cưng thuộc sở hữu kèm `csrf_token` và dữ liệu hiện tại.
- **Requirement ID:** FR-12
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu thú cưng `{{petId}}`.
- **Dữ liệu kiểm thử:** `GET /pets/{{petId}}/edit`
- **Các bước thực hiện:**
  1. Gửi `GET /pets/{{petId}}/edit`.
- **Kết quả mong đợi:** HTTP `200 OK`, hiển thị thông tin hiện tại của thú cưng và `csrf_token`.
- **Kết quả thực tế:** HTTP `200 OK`, form hiển thị thông tin thú cưng và có `csrf_token` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-15: Cập nhật thông tin thú cưng hợp lệ
- **ID:** `TC-PET-15`
- **Mục tiêu:** Kiểm tra cập nhật thành công thông tin, cân nặng, tiền sử bệnh của thú cưng.
- **Requirement ID:** FR-12
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`, có `csrf_token`.
- **Dữ liệu kiểm thử:** `name="Buddy Updated"`, `weight="13.2"`, `medical_history="Updated via test"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/{{petId}}/edit` với dữ liệu mới.
  2. Kiểm tra lại `GET /pets`.
- **Kết quả mong đợi:** HTTP `302 Found` redirect về `/pets`; danh sách `/pets` hiển thị `"Buddy Updated"` và cân nặng `13.2`.
- **Kết quả thực tế:** HTTP `302 Found` redirect về `/pets`, dữ liệu cập nhật thành công và hiển thị `"Buddy Updated"` trên `/pets` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-16: Cập nhật thú cưng với `name` rỗng
- **ID:** `TC-PET-16`
- **Mục tiêu:** Kiểm tra validation không cho phép cập nhật tên thú cưng thành rỗng.
- **Requirement ID:** FR-12
- **Loại test:** Validation Testing (Negative)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Dữ liệu kiểm thử:** `name=""`, `species="Chó"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/{{petId}}/edit` với `name` rỗng.
- **Kết quả mong đợi:** HTTP `200 OK` (không redirect), không ghi đè tên rỗng vào DB.
- **Kết quả thực tế:** HTTP `200 OK`, không redirect, không ghi đè dữ liệu rỗng vào DB (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-17: Truy cập / sửa thú cưng không tồn tại hoặc của khách hàng khác (IDOR)
- **ID:** `TC-PET-17`
- **Mục tiêu:** Kiểm tra cơ chế chống IDOR (`pet_or_404`) ngăn khách hàng truy cập/sửa thú cưng của khách hàng khác hoặc ID không tồn tại.
- **Requirement ID:** FR-12, NFR-02
- **Loại test:** Security / Authorization Testing (IDOR)
- **Tiền điều kiện:** Đã đăng nhập Customer A; tồn tại pet thuộc Customer B (hoặc ID `999999` không tồn tại).
- **Dữ liệu kiểm thử:** `GET /pets/<pet_B_id>/edit`, `GET /pets/999999/edit`
- **Các bước thực hiện:**
  1. Customer A gửi `GET /pets/<pet_B_id>/edit` và `GET /pets/999999/edit`.
- **Kết quả mong đợi:** HTTP `404 Not Found` (bị chặn bởi `pet_or_404`).
- **Kết quả thực tế:** Server trả về HTTP `404 Not Found` cho cả pet không tồn tại và pet của customer khác (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

---

## Nhóm 4: Quản lý sổ tiêm phòng (Vaccinations)

### TC-PET-18: Xem sổ tiêm phòng của thú cưng
- **ID:** `TC-PET-18`
- **Mục tiêu:** Kiểm tra khách hàng xem được trang sổ tiêm phòng của thú cưng thuộc sở hữu.
- **Requirement ID:** FR-15
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Dữ liệu kiểm thử:** `GET /pets/{{petId}}/vaccinations`
- **Các bước thực hiện:**
  1. Gửi `GET /pets/{{petId}}/vaccinations`.
- **Kết quả mong đợi:** HTTP `200 OK`, trả về trang HTML sổ tiêm phòng của bé.
- **Kết quả thực tế:** HTTP `200 OK`, trả về trang HTML sổ tiêm phòng kèm `csrf_token` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-19: Thêm mũi tiêm phòng hợp lệ
- **ID:** `TC-PET-19`
- **Mục tiêu:** Kiểm tra thêm mới bản ghi tiêm phòng với dữ liệu hợp lệ vào sổ tiêm của thú cưng.
- **Requirement ID:** FR-15
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`, có `csrf_token`.
- **Dữ liệu kiểm thử:** `vaccine_name="Rabies"`, `vaccinated_on="2026-01-15"`, `due_on="2027-01-15"`, `note="Added via test"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/{{petId}}/vaccinations` với dữ liệu trên.
  2. Kiểm tra `GET /pets/{{petId}}/vaccinations`.
- **Kết quả mong đợi:** HTTP `302 Found` redirect về `/pets/{{petId}}/vaccinations`; trang hiển thị mũi tiêm `"Rabies"`.
- **Kết quả thực tế:** HTTP `302 Found` redirect về trang tiêm phòng và hiển thị mũi tiêm `"Rabies"` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-20: Thêm mũi tiêm phòng thiếu trường bắt buộc
- **ID:** `TC-PET-20`
- **Mục tiêu:** Kiểm tra validation từ chối lưu mũi tiêm khi thiếu tên vắc-xin hoặc ngày tiêm.
- **Requirement ID:** FR-15
- **Loại test:** Validation Testing (Negative)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Dữ liệu kiểm thử:** `vaccine_name=""`, `vaccinated_on=""`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/{{petId}}/vaccinations` với `vaccine_name` và `vaccinated_on` rỗng.
- **Kết quả mong đợi:** HTTP `200 OK` (không redirect), hiển thị thông báo lỗi `"Vui lòng nhập tên vắc-xin và ngày tiêm."`, không lưu DB.
- **Kết quả thực tế:** HTTP `200 OK`, không redirect, không lưu bản ghi vào DB (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-21: Kiểm tra quyền truy cập tiêm phòng với vai trò DOCTOR (đối chiếu SRS FR-15)
- **ID:** `TC-PET-21`
- **Mục tiêu:** Kiểm tra hành vi phân quyền thực tế khi tài khoản `DOCTOR` truy cập route `/pets/<id>/vaccinations` và đối chiếu với SRS FR-15.
- **Requirement ID:** FR-15, FR-04
- **Loại test:** Authorization / SRS Discrepancy Test
- **Tiền điều kiện:** Đã đăng nhập `DOCTOR`.
- **Dữ liệu kiểm thử:** `GET /pets/<pet_id>/vaccinations`
- **Các bước thực hiện:**
  1. Bác sĩ gửi `GET /pets/<pet_id>/vaccinations`.
- **Kết quả mong đợi:** Theo code hiện tại (`@role_required("CUSTOMER")`), trả về `403 Forbidden`. (Ghi nhận khác biệt với SRS FR-15).
- **Kết quả thực tế:** Server trả về HTTP `403 Forbidden` (khớp code hiện tại, đồng thời ghi nhận sai lệch đặc tả `SRS-GAP-01`).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [SRS-review.md](../pet-management/SRS-review.md)

---

## Nhóm 5: Xóa thú cưng (Delete Pet)

### TC-PET-22: Xóa thú cưng với CSRF token sai
- **ID:** `TC-PET-22`
- **Mục tiêu:** Kiểm tra bảo vệ CSRF ngăn chặn thao tác xóa thú cưng khi token không hợp lệ.
- **Requirement ID:** FR-13, FR-05
- **Loại test:** Security Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Dữ liệu kiểm thử:** `csrf_token="invalid-token"`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/{{petId}}/delete` với `csrf_token="invalid-token"`.
- **Kết quả mong đợi:** HTTP `400 Bad Request`, thú cưng vẫn tồn tại trong DB.
- **Kết quả thực tế:** HTTP `400 Bad Request`, thú cưng không bị xóa (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-23: Xóa thú cưng không tồn tại hoặc của người khác
- **ID:** `TC-PET-23`
- **Mục tiêu:** Kiểm tra chống IDOR khi xóa thú cưng không tồn tại hoặc thuộc sở hữu của khách hàng khác.
- **Requirement ID:** FR-13, NFR-02
- **Loại test:** Security / Negative Testing (IDOR)
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `POST /pets/999999/delete` (hoặc pet của customer khác).
- **Các bước thực hiện:**
  1. Gửi `POST /pets/999999/delete` kèm `csrf_token` hợp lệ.
- **Kết quả mong đợi:** HTTP `404 Not Found`.
- **Kết quả thực tế:** HTTP `404 Not Found` (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

### TC-PET-24: Xóa thú cưng hợp lệ
- **ID:** `TC-PET-24`
- **Mục tiêu:** Kiểm tra xóa thành công thú cưng thuộc sở hữu (chưa có lịch hẹn) và cascade xóa dữ liệu tiêm phòng liên quan.
- **Requirement ID:** FR-13
- **Loại test:** Positive Testing
- **Tiền điều kiện:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`, có `csrf_token` hợp lệ.
- **Dữ liệu kiểm thử:** `POST /pets/{{petId}}/delete`
- **Các bước thực hiện:**
  1. Gửi `POST /pets/{{petId}}/delete` kèm `csrf_token` hợp lệ.
  2. Kiểm tra `GET /pets` và bảng `pets`, `vaccinations`.
- **Kết quả mong đợi:** HTTP `302 Found` redirect về `/pets`; thú cưng và các bản ghi `vaccinations` liên quan bị xóa khỏi DB.
- **Kết quả thực tế:** HTTP `302 Found` redirect về `/pets`; thú cưng và các bản ghi `vaccinations` liên quan bị xóa khỏi DB (đạt trên cả Pytest & Newman).
- **Trạng thái:** **PASS**
- **Minh chứng:** [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [newman-report.html](../evidence/pet-management/newman-report.html)

---

## Nhóm 6: End-to-End (E2E)

### TC-E2E-01: Kịch bản E2E trọn vẹn Luồng 2 + Tương tác Đặt lịch
- **ID:** `TC-E2E-01`
- **Mục tiêu:** Kiểm chứng luồng nghiệp vụ liên hoàn từ đăng nhập, xem, thêm, sửa, thêm mũi tiêm phòng, đặt lịch khám cho thú cưng đến xóa thú cưng.
- **Requirement ID:** FR-10..FR-15, FR-20
- **Loại test:** End-to-End Testing
- **Tiền điều kiện:** Có tài khoản Customer thử nghiệm, có bác sĩ và lịch trực trong DB test.
- **Dữ liệu kiểm thử:** Customer test, Pet `"E2E_Milu"`, Vaccine `"5-in-1"`, Lịch khám ngày mai.
- **Các bước thực hiện:**
  1. Đăng nhập khách hàng (`POST /login`).
  2. Xem danh sách thú cưng (`GET /pets`).
  3. Thêm thú cưng mới (`POST /pets/new`).
  4. Xem/Cập nhật thông tin thú cưng (`POST /pets/<id>/edit`).
  5. Thêm mũi tiêm phòng (`POST /pets/<id>/vaccinations`).
  6. Đặt lịch khám cho thú cưng vừa tạo (`POST /dat-lich`).
  7. Xác nhận lịch hẹn gắn đúng `pet_id` trong `/appointments`.
  8. Xóa thú cưng (`POST /pets/<id>/delete`) và dọn dẹp dữ liệu thử nghiệm.
- **Kết quả mong đợi:** Toàn bộ chuỗi thao tác thành công, dữ liệu đồng nhất qua từng bước và được dọn dẹp sau test.
- **Kết quả thực tế:** **BUG-PET-02** — Các bước 1–7 **PASS** (đặt lịch thành công với `pet_id` và `pet_name = "E2E_Milu_Updated"`); tại bước 8, khi xóa thú cưng đã có lịch hẹn trong `appointments`, server gặp lỗi **HTTP 500 `sqlite3.IntegrityError: FOREIGN KEY constraint failed`** tại `app.py:700`.
- **Trạng thái:** **FAIL**
- **Minh chứng:** [pytest_e2e_log.txt](../evidence/pet-management/pytest_e2e_log.txt), [08-e2e-results.png](../evidence/pet-management/08-e2e-results.png), [09-bug-reports.png](../evidence/pet-management/09-bug-reports.png)
