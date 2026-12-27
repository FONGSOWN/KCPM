# BỘ TEST CASE – LUỒNG 2: QUẢN LÝ THÚ CƯNG (PET MANAGEMENT)

> **Dự án:** PetCare (Flask + SQLite)  
> **Phạm vi:** `/pets`, `/pets/new`, `/pets/<id>/edit`, `/pets/<id>/delete`, `/pets/<id>/vaccinations`  
> **Trạng thái ban đầu:** Bản thiết kế gốc (đánh dấu `NOT RUN` trước khi thực thi).  
> **Bản đã cập nhật kết quả thực tế (23 PASS, 2 FAIL):** Xem [docs/testing/test-cases/pet-management.md](../test-cases/pet-management.md), [traceability-matrix.md](traceability-matrix.md), [test-report.md](test-report.md) và [final-report.md](final-report.md).

---

## Nhóm 1: Authentication, Authorization & View Pets

### TC-PET-01: Truy cập `/pets` khi chưa đăng nhập
- **Requirement ID:** FR-11, FR-04
- **Loại test:** Authentication Testing (Negative)
- **Preconditions:** Chưa đăng nhập (không có session cookie).
- **Test Data:** `GET /pets`
- **Test Steps:**
  1. Xóa toàn bộ cookie phiên làm việc.
  2. Gửi `GET /pets` (không follow redirect).
- **Expected Result:** HTTP `302 Found`, header `Location` chứa `/login?next=/pets`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-02: Xem danh sách thú cưng với tài khoản CUSTOMER
- **Requirement ID:** FR-11
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập bằng tài khoản role `CUSTOMER`.
- **Test Data:** `GET /pets`
- **Test Steps:**
  1. Đăng nhập thành công qua `POST /login`.
  2. Gửi `GET /pets`.
- **Expected Result:** HTTP `200 OK`, `Content-Type: text/html`, hiển thị danh sách thú cưng thuộc customer đang đăng nhập (không hiển thị thú cưng của customer khác).
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-03: Role không phải CUSTOMER truy cập `/pets`
- **Requirement ID:** FR-04, NFR-02
- **Loại test:** Authorization Testing (RBAC Negative)
- **Preconditions:** Đã đăng nhập bằng tài khoản `ADMIN` hoặc `DOCTOR`.
- **Test Data:** `GET /pets`, `GET /pets/new`
- **Test Steps:**
  1. Đăng nhập bằng tài khoản `DOCTOR` (hoặc `ADMIN`).
  2. Gửi `GET /pets`.
- **Expected Result:** HTTP `403 Forbidden`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

---

## Nhóm 2: Create Pet & Upload Image

### TC-PET-04: Mở form thêm thú cưng mới
- **Requirement ID:** FR-10, FR-05
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập với role `CUSTOMER`.
- **Test Data:** `GET /pets/new`
- **Test Steps:**
  1. Gửi `GET /pets/new`.
- **Expected Result:** HTTP `200 OK`, form chứa input `csrf_token`, `name`, `species`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-05: Thêm thú cưng hợp lệ với đầy đủ thông tin
- **Requirement ID:** FR-10
- **Loại test:** Positive Testing (Equivalence Partitioning - Valid)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** `name="Buddy"`, `species="Chó"`, `breed="Golden Retriever"`, `birth_date="2022-05-10"`, `gender="Đực"`, `weight="12.5"`, `medical_history="Khỏe mạnh"`, `allergies="Không"`
- **Test Steps:**
  1. Lấy `csrf_token` từ `/pets/new`.
  2. Gửi `POST /pets/new` với dữ liệu trên.
- **Expected Result:** HTTP `302 Found` redirect về `/pets`; khi `GET /pets` thấy xuất hiện "Buddy".
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-06: Thêm thú cưng chỉ với các trường bắt buộc
- **Requirement ID:** FR-10
- **Loại test:** Equivalence Partitioning (Minimal Valid)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** `name="Miu"`, `species="Mèo"`, các trường khác để trống.
- **Test Steps:**
  1. Gửi `POST /pets/new` chỉ với `csrf_token`, `name`, `species`.
- **Expected Result:** HTTP `302 Found` redirect về `/pets`; thú cưng "Miu" được lưu vào DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-07: Thêm thú cưng thiếu trường bắt buộc (`name`, `species`)
- **Requirement ID:** FR-10
- **Loại test:** Validation Testing (Negative)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** `name=""`, `species=""`
- **Test Steps:**
  1. Gửi `POST /pets/new` với `name` và `species` rỗng.
- **Expected Result:** Không redirect (HTTP `200 OK`), render lại form kèm thông báo lỗi `"Tên và loài thú cưng là bắt buộc."`, không tạo bản ghi mới trong DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-08: Boundary Value – Độ dài `name` vượt quá 100 ký tự
- **Requirement ID:** FR-10
- **Loại test:** Boundary Value Analysis
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** `name = "A" * 150`, `species = "Chó"`
- **Test Steps:**
  1. Gửi `POST /pets/new` với `name` dài 150 ký tự.
  2. Kiểm tra bản ghi trong DB.
- **Expected Result:** Hệ thống không lỗi 500; lưu `name` được cắt tối đa 100 ký tự (`name[:100]`).
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-09: Boundary Value – Cân nặng âm (`weight = -5`)
- **Requirement ID:** FR-10
- **Loại test:** Boundary Value Analysis / Validation
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** `name="TestWeight"`, `species="Chó"`, `weight="-5"`
- **Test Steps:**
  1. Gửi `POST /pets/new` với `weight="-5"`.
- **Expected Result:** Mong đợi hệ thống từ chối cân nặng âm (hiển thị lỗi validation). *(Lưu ý: cần kiểm tra thực tế xem backend có chặn không).*
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-10: Tạo thú cưng với CSRF token không hợp lệ
- **Requirement ID:** FR-05, NFR-01
- **Loại test:** Security Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`.
- **Test Data:** `csrf_token="invalid-token"`, `name="Hacker Pet"`, `species="Mèo"`
- **Test Steps:**
  1. Gửi `POST /pets/new` với `csrf_token="invalid-token"`.
- **Expected Result:** HTTP `400 Bad Request`, thú cưng không được tạo.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-11: Upload ảnh thú cưng hợp lệ (PNG)
- **Requirement ID:** FR-14, NFR-03
- **Loại test:** Positive Testing (File Upload)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** File ảnh PNG hợp lệ (< 5 MB), `name="PhotoPet"`, `species="Mèo"`
- **Test Steps:**
  1. Gửi `POST /pets/new` dạng `multipart/form-data` kèm file `pet.png`.
- **Expected Result:** HTTP `302 Found`, file được lưu vào `static/uploads/pets/` với tên ngẫu nhiên, `image_path` lưu trong DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-12: Upload file sai định dạng (`.exe` / `.txt`)
- **Requirement ID:** FR-14, NFR-03
- **Loại test:** Security / Negative Testing (File Upload)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** File `malware.exe` (hoặc `note.txt`), `name="BadFilePet"`, `species="Chó"`
- **Test Steps:**
  1. Gửi `POST /pets/new` dạng `multipart/form-data` kèm file `.exe`.
- **Expected Result:** HTTP `200 OK` (render lại form), flash lỗi `"Chỉ chấp nhận ảnh định dạng PNG, JPG, JPEG hoặc WEBP."`, không lưu file và không tạo pet.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-13: Upload file vượt quá giới hạn 5 MB
- **Requirement ID:** FR-14, NFR-03
- **Loại test:** Boundary Value Analysis (File Size > 5 MB)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** File `.png` kích thước 5.5 MB (> 5 * 1024 * 1024 bytes).
- **Test Steps:**
  1. Gửi `POST /pets/new` với file 5.5 MB.
- **Expected Result:** HTTP `413 Request Entity Too Large` (Flask `MAX_CONTENT_LENGTH`).
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

---

## Nhóm 3: Update Pet & IDOR

### TC-PET-14: Mở form chỉnh sửa thú cưng
- **Requirement ID:** FR-12
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu thú cưng `{{petId}}`.
- **Test Data:** `GET /pets/{{petId}}/edit`
- **Test Steps:**
  1. Gửi `GET /pets/{{petId}}/edit`.
- **Expected Result:** HTTP `200 OK`, hiển thị thông tin hiện tại của thú cưng và `csrf_token`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-15: Cập nhật thông tin thú cưng hợp lệ
- **Requirement ID:** FR-12
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`, có `csrf_token`.
- **Test Data:** `name="Buddy Updated"`, `weight="13.2"`, `medical_history="Updated via test"`
- **Test Steps:**
  1. Gửi `POST /pets/{{petId}}/edit` với dữ liệu mới.
  2. Kiểm tra lại `GET /pets`.
- **Expected Result:** HTTP `302 Found` redirect về `/pets`; danh sách `/pets` hiển thị `"Buddy Updated"` và cân nặng `13.2`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-16: Cập nhật thú cưng với `name` rỗng
- **Requirement ID:** FR-12
- **Loại test:** Validation Testing (Negative)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Test Data:** `name=""`, `species="Chó"`
- **Test Steps:**
  1. Gửi `POST /pets/{{petId}}/edit` với `name` rỗng.
- **Expected Result:** HTTP `200 OK` (không redirect), không ghi đè tên rỗng vào DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-17: Truy cập / sửa thú cưng không tồn tại hoặc của khách hàng khác (IDOR)
- **Requirement ID:** FR-12, NFR-02
- **Loại test:** Security / Authorization Testing (IDOR)
- **Preconditions:** Đã đăng nhập Customer A; tồn tại pet thuộc Customer B (hoặc ID `999999` không tồn tại).
- **Test Data:** `GET /pets/<pet_B_id>/edit`, `GET /pets/999999/edit`
- **Test Steps:**
  1. Customer A gửi `GET /pets/<pet_B_id>/edit` và `GET /pets/999999/edit`.
- **Expected Result:** HTTP `404 Not Found` (bị chặn bởi `pet_or_404`).
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

---

## Nhóm 4: Vaccinations

### TC-PET-18: Xem sổ tiêm phòng của thú cưng
- **Requirement ID:** FR-15
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Test Data:** `GET /pets/{{petId}}/vaccinations`
- **Test Steps:**
  1. Gửi `GET /pets/{{petId}}/vaccinations`.
- **Expected Result:** HTTP `200 OK`, trả về trang HTML sổ tiêm phòng của bé.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-19: Thêm mũi tiêm phòng hợp lệ
- **Requirement ID:** FR-15
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`, có `csrf_token`.
- **Test Data:** `vaccine_name="Rabies"`, `vaccinated_on="2026-01-15"`, `due_on="2027-01-15"`, `note="Added via test"`
- **Test Steps:**
  1. Gửi `POST /pets/{{petId}}/vaccinations` với dữ liệu trên.
  2. Kiểm tra `GET /pets/{{petId}}/vaccinations`.
- **Expected Result:** HTTP `302 Found` redirect về `/pets/{{petId}}/vaccinations`; trang hiển thị mũi tiêm `"Rabies"`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-20: Thêm mũi tiêm phòng thiếu trường bắt buộc
- **Requirement ID:** FR-15
- **Loại test:** Validation Testing (Negative)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Test Data:** `vaccine_name=""`, `vaccinated_on=""`
- **Test Steps:**
  1. Gửi `POST /pets/{{petId}}/vaccinations` với `vaccine_name` và `vaccinated_on` rỗng.
- **Expected Result:** HTTP `200 OK` (không redirect), hiển thị thông báo lỗi `"Vui lòng nhập tên vắc-xin và ngày tiêm."`, không lưu DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-21: Kiểm tra quyền truy cập tiêm phòng với vai trò DOCTOR (đối chiếu SRS FR-15)
- **Requirement ID:** FR-15, FR-04
- **Loại test:** Authorization / SRS Discrepancy Test
- **Preconditions:** Đã đăng nhập `DOCTOR`.
- **Test Data:** `GET /pets/<pet_id>/vaccinations`
- **Test Steps:**
  1. Bác sĩ gửi `GET /pets/<pet_id>/vaccinations`.
- **Expected Result:** Theo code hiện tại (`@role_required("CUSTOMER")`), trả về `403 Forbidden`. (Ghi nhận khác biệt với SRS FR-15).
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

---

## Nhóm 5: Delete Pet

### TC-PET-22: Xóa thú cưng với CSRF token sai
- **Requirement ID:** FR-13, FR-05
- **Loại test:** Security Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`.
- **Test Data:** `csrf_token="invalid-token"`
- **Test Steps:**
  1. Gửi `POST /pets/{{petId}}/delete` với `csrf_token="invalid-token"`.
- **Expected Result:** HTTP `400 Bad Request`, thú cưng vẫn tồn tại trong DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-23: Xóa thú cưng không tồn tại hoặc của người khác
- **Requirement ID:** FR-13, NFR-02
- **Loại test:** Security / Negative Testing (IDOR)
- **Preconditions:** Đã đăng nhập `CUSTOMER`, có `csrf_token` hợp lệ.
- **Test Data:** `POST /pets/999999/delete` (hoặc pet của customer khác).
- **Test Steps:**
  1. Gửi `POST /pets/999999/delete` kèm `csrf_token` hợp lệ.
- **Expected Result:** HTTP `404 Not Found`.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

### TC-PET-24: Xóa thú cưng hợp lệ
- **Requirement ID:** FR-13
- **Loại test:** Positive Testing
- **Preconditions:** Đã đăng nhập `CUSTOMER`, sở hữu `{{petId}}`, có `csrf_token` hợp lệ.
- **Test Data:** `POST /pets/{{petId}}/delete`
- **Test Steps:**
  1. Gửi `POST /pets/{{petId}}/delete` kèm `csrf_token` hợp lệ.
  2. Kiểm tra `GET /pets` và bảng `pets`, `vaccinations`.
- **Expected Result:** HTTP `302 Found` redirect về `/pets`; thú cưng và các bản ghi `vaccinations` liên quan bị xóa khỏi DB.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —

---

## Nhóm 6: End-to-End (E2E)

### TC-E2E-01: Kịch bản E2E trọn vẹn Luồng 2 + Tương tác Đặt lịch
- **Requirement ID:** FR-10..FR-15, FR-20
- **Loại test:** End-to-End Testing
- **Preconditions:** Có tài khoản Customer thử nghiệm, có bác sĩ và lịch trực trong DB test.
- **Test Data:** Customer test, Pet `"E2E_Milu"`, Vaccine `"5-in-1"`, Lịch khám ngày mai.
- **Test Steps:**
  1. Đăng nhập khách hàng (`POST /login`).
  2. Xem danh sách thú cưng (`GET /pets`).
  3. Thêm thú cưng mới (`POST /pets/new`).
  4. Xem/Cập nhật thông tin thú cưng (`POST /pets/<id>/edit`).
  5. Thêm mũi tiêm phòng (`POST /pets/<id>/vaccinations`).
  6. Đặt lịch khám cho thú cưng vừa tạo (`POST /dat-lich`).
  7. Xác nhận lịch hẹn gắn đúng `pet_id` trong `/appointments`.
  8. Xóa thú cưng (`POST /pets/<id>/delete`) và dọn dẹp dữ liệu thử nghiệm.
- **Expected Result:** Toàn bộ chuỗi thao tác thành công, dữ liệu đồng nhất qua từng bước và được dọn dẹp sau test.
- **Actual Result:** —
- **Status:** NOT RUN
- **Evidence:** —
