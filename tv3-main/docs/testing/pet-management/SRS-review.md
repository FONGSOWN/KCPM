# RÀ SOÁT YÊU CẦU SRS – LUỒNG 2: QUẢN LÝ THÚ CƯNG (PET MANAGEMENT)

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Phạm vi:** Luồng 2 – Quản lý thú cưng (Customer Pet Management & Vaccinations)  
> **Tài liệu tham chiếu:** [docs/SRS_PetCare.md](../../SRS_PetCare.md), [docs/SAD_PetCare.md](../../SAD_PetCare.md), [app.py](../../../app.py), [templates/pets.html](../../../templates/pets.html), [templates/pet_form.html](../../../templates/pet_form.html), [templates/vaccinations.html](../../../templates/vaccinations.html)

---

## 1. Danh sách yêu cầu thuộc phạm vi Luồng 2

### 1.1 Yêu cầu chức năng (Functional Requirements)

| SRS ID | Tên yêu cầu | Mô tả trong SRS | Route / Hàm thực tế trong `app.py` |
|---|---|---|---|
| **FR-10** | Thêm thú cưng | Khách hàng thêm thú cưng: tên, loài, giống, ngày sinh, giới tính, cân nặng, ảnh | `GET/POST /pets/new` → `pet_form()` |
| **FR-11** | Xem danh sách thú cưng | Hiển thị tất cả thú cưng của khách hàng đang đăng nhập | `GET /pets` → `pets()` |
| **FR-12** | Chỉnh sửa thú cưng | Cập nhật thông tin, tiền sử bệnh, dị ứng | `GET/POST /pets/<int:pet_id>/edit` → `pet_form(pet_id)` |
| **FR-13** | Xóa thú cưng | Khách hàng xóa thú cưng khỏi hồ sơ (cascade xóa lịch sử liên quan) | `POST /pets/<int:pet_id>/delete` → `delete_pet(pet_id)` |
| **FR-14** | Upload ảnh thú cưng | Chấp nhận PNG/JPG/JPEG/WEBP, tối đa 5 MB | `save_image("image", "pets")` trong `pet_form()` |
| **FR-15** | Quản lý tiêm phòng | Khách hàng xem và bác sĩ ghi nhận lịch sử tiêm vắc-xin | `GET/POST /pets/<int:pet_id>/vaccinations` → `vaccinations(pet_id)` |
| **FR-04** | Phân quyền RBAC | Mỗi route chỉ cho phép vai trò được ủy quyền; trả về HTTP 403 nếu vi phạm | `@role_required("CUSTOMER")` & `pet_or_404()` |
| **FR-05** | Bảo vệ CSRF | Mọi form POST phải kèm CSRF token hợp lệ trong session | `@app.before_request csrf_protect()` |
| **FR-20** *(liên quan)* | Đặt lịch hẹn với thú cưng | Khách hàng chọn thú cưng của mình khi đặt lịch khám | `GET/POST /dat-lich` → `book_appointment()` |

### 1.2 Yêu cầu phi chức năng (Non-Functional Requirements)

| SRS ID | Hạng mục | Mô tả trong SRS | Cơ chế thực tế |
|---|---|---|---|
| **NFR-01** | Bảo mật | CSRF token trên mọi form POST; mật khẩu băm PBKDF2-SHA256 | `csrf_protect()`, `secrets.compare_digest` |
| **NFR-02** | Phân quyền | RBAC nghiêm ngặt kiểm tra role trước khi xử lý; cô lập dữ liệu theo `customer_id` | `role_required("CUSTOMER")`, `pet_or_404()` |
| **NFR-03** | Upload file | Chỉ chấp nhận PNG/JPG/JPEG/WEBP; tối đa 5 MB; tên file sanitize | `ALLOWED_EXTENSIONS`, `MAX_CONTENT_LENGTH = 5*1024*1024`, `secure_filename` |
| **NFR-04** | Hiệu năng | Phản hồi trang < 2 giây | SQLite local query |

---

## 2. Đối chiếu SRS và Source Code – Các điểm khác biệt (Gaps / Discrepancies)

| STT | Hạng mục | Yêu cầu SRS | Thực tế trong Source (`app.py`) | Mức độ | Đề xuất xử lý |
|---|---|---|---|---|---|
| 1 | **Quyền ghi nhận tiêm phòng (FR-15)** | "Khách hàng xem và **bác sĩ ghi nhận** lịch sử tiêm vắc-xin" | Route `/pets/<id>/vaccinations` gắn `@role_required("CUSTOMER")`. Khách hàng tự thêm & xem; Bác sĩ gọi route này bị **403 Forbidden** và chỉ xem read-only tại `/doctor/pet-history/<id>`. | Cao | Thống nhất lại với nhóm/giảng viên: giữ nguyên cho Customer tự quản lý sổ tiêm hay bổ sung quyền cho Doctor tại `/doctor/pet-history/<id>` hoặc `/pets/<id>/vaccinations`. |
| 2 | **Trang xem chi tiết thú cưng riêng** | Cần xem danh sách và xem chi tiết thú cưng | Không có route `/pets/<id>` riêng. Toàn bộ thông tin chi tiết hiển thị trên card tại `/pets` và form `/pets/<id>/edit`. | Thấp | Kiểm thử xem chi tiết qua card trên `/pets` và form `/pets/<id>/edit`; ghi nhận đúng thực tế route. |
| 3 | **Xóa cascade khi xóa thú cưng (FR-13)** | "cascade xóa lịch sử liên quan" | Bảng `vaccinations` và `medical_records` có `ON DELETE CASCADE`, nhưng bảng `appointments` dùng `ON DELETE SET NULL` (giữ lại lịch hẹn với `pet_id = NULL`). File ảnh trong `static/uploads/pets/` không bị xóa khỏi ổ đĩa. | Trung bình | Ghi nhận hành vi thực tế; không tự sửa schema nếu nhóm giữ lịch sử hóa đơn/lịch hẹn để thống kê doanh thu. |
| 4 | **Validation `weight` và `birth_date` (FR-10, FR-12)** | Cần validate dữ liệu đầu vào | Backend chỉ kiểm tra `name` và `species` không rỗng; không kiểm tra `weight <= 0` hoặc ký tự không phải số, không kiểm tra `birth_date` ở tương lai. | Trung bình | Ghi nhận bug/cải tiến trong Test Report để dev bổ sung server-side validation. |
| 5 | **Kiểm tra nội dung file ảnh (FR-14, NFR-03)** | Chỉ chấp nhận ảnh hợp lệ PNG/JPG/JPEG/WEBP | `save_image()` chỉ kiểm tra phần mở rộng tên file (`rsplit(".", 1)`), chưa kiểm tra magic bytes/header ảnh. | Thấp | Ghi nhận vào mục hạn chế bảo mật (Security Testing). |
| 6 | **Kiểu giao tiếp (HTML Form vs REST JSON)** | Ứng dụng web Flask | Trả về HTML (`200 OK`) và Redirect (`302 Found`), không trả JSON API cho Luồng 2. | Thông tin | Postman collection phải gửi `application/x-www-form-urlencoded` / `multipart/form-data`, kèm session cookie và `csrf_token`. |
