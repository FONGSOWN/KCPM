# TÀI LIỆU PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG (SAD)

## Hệ thống Quản lý Trung tâm Thú y — **PetCare**

> **Tài liệu:** System Architecture & Design Document (SAD)  
> **Phiên bản:** 2.0 | **Ngày lập:** 31/12/2026 | **Đối tượng:** Sinh viên, giảng viên, hội đồng chấm đồ án  
> **Công nghệ:** Python 3.10+, Flask 3.x, SQLite 3, Jinja2, Vanilla JavaScript  
> **Tài liệu tham chiếu:** [SRS_PetCare.md](SRS_PetCare.md), [DATABASE_SCHEMA_PetCare.md](DATABASE_SCHEMA_PetCare.md), [schema.sql](schema.sql), [TESTING_AND_RESULTS_PetCare.md](TESTING_AND_RESULTS_PetCare.md)

---

## 1. Giới thiệu

### 1.1 Mục đích

Tài liệu đặc tả kiến trúc, thành phần, giao diện, dữ liệu, phân quyền, bảo mật và cơ chế kiểm chứng của hệ thống PetCare. Tài liệu được dùng làm cơ sở để:

- phát triển và bảo trì hệ thống;
- lập test case và thực hiện kiểm thử;
- truy vết yêu cầu SRS đến thiết kế và test case;
- đánh giá thiết kế về tính đúng đắn, an toàn và khả năng bảo trì.

### 1.2 Phạm vi

PetCare là ứng dụng web single-server phục vụ:

- khách vãng lai;
- khách hàng đã đăng ký;
- bác sĩ;
- thu ngân;
- quản trị viên.

Hệ thống hỗ trợ đặt lịch, quản lý thú cưng và tiêm phòng, lịch trực, khám bệnh, bệnh án, hóa đơn, thông báo và quản trị danh mục.

### 1.3 Giả định và ràng buộc

| Mã | Giả định/ràng buộc |
|---|---|
| A-01 | Hệ thống triển khai nội bộ hoặc LAN; SQLite là cơ sở dữ liệu duy nhất. |
| A-02 | Người dùng sử dụng trình duyệt hiện đại hỗ trợ JavaScript và hộp thoại in của trình duyệt. |
| A-03 | Thư mục `instance/` và thư mục upload được bảo vệ, có quyền ghi của tiến trình Flask. |
| C-01 | Cấu hình production phải đặt `PETCARE_SECRET_KEY`; mặc định sinh khóa ngẫu nhiên khi khởi động ứng dụng. |
| C-02 | SQLite không phù hợp làm backend chính cho tải ghi đồng thời rất cao. |
| C-03 | Chức năng quên mật khẩu chỉ là giao diện placeholder; chưa có email thật trong phạm vi đồ án. |
| C-04 | Hóa đơn PDF thực tế được tạo bằng chức năng in/lưu PDF của trình duyệt, không phải thư viện PDF server-side. |

### 1.4 Thuật ngữ

| Thuật ngữ | Ý nghĩa |
|---|---|
| RBAC | Kiểm soát truy cập theo vai trò. |
| CSRF | Cross-Site Request Forgery. |
| Slot | Một khung giờ khám cụ thể của bác sĩ trong một ngày. |
| Owner check | Kiểm tra dữ liệu phải thuộc chính người dùng đang đăng nhập. |
| SAD | System Architecture and Design Document. |
| SRS | Software Requirements Specification. |

---

## 2. Kiến trúc hệ thống

### 2.1 Kiến trúc logic

```mermaid
flowchart TD
    Browser["Trình duyệt\nHTML/Jinja2/CSS/Vanilla JS"]

    subgraph Flask["Flask Application"]
        Routes["Routes/Controllers"]
        Guards["Login & Role Guards\nRBAC"]
        CSRF["CSRF Middleware"]
        Validation["Input Validation"]
        Services["Business Logic\nBooking, Exam, Invoice, Admin"]
        Upload["File Upload Handler"]
    end

    subgraph Persistence["Persistence"]
        SQLite[("SQLite\ninstance/petcare.db")]
        Uploads[("Static Uploads\nstatic/uploads")]
    end

    Browser -->|HTTP/HTTPS| Routes
    Routes --> CSRF
    CSRF --> Guards
    Guards --> Validation
    Validation --> Services
    Services --> SQLite
    Services --> Upload
    Upload --> Uploads
    Services --> Browser
```

### 2.2 Kiến trúc vật lý

```mermaid
flowchart LR
    Client["Máy khách\nTrình duyệt"]
    Server["Máy chủ/LAN\nFlask Development Server hoặc WSGI"]
    DB[("SQLite\ninstance/petcare.db")]
    Files[("Thư mục upload\nstatic/uploads")]
    Backup[("Backup\ninstance/backups")]

    Client -->|HTTP/HTTPS| Server
    Server --> DB
    Server --> Files
    Server --> Backup
```

**Triển khai đề xuất:** dùng WSGI server phía sau reverse proxy và bật HTTPS khi triển khai LAN/Internet. Flask development server không được dùng làm server production.

### 2.3 Phân lớp và trách nhiệm

| Lớp | Thành phần | Trách nhiệm |
|---|---|---|
| Presentation | Templates Jinja2, CSS, JavaScript | Hiển thị, nhập liệu, gọi API slot, validate phía trình duyệt. |
| Controller | Flask routes trong `app.py` | Nhận request, kiểm tra CSRF, session, role, dữ liệu đầu vào. |
| Business logic | Hàm helper và route xử lý | Đặt lịch, trạng thái lịch hẹn, bệnh án, hóa đơn, thông báo. |
| Data access | `sqlite3`/SQL | Query và transaction; khóa ngoại; rollback khi lỗi. |
| Storage | `static/uploads` | Lưu ảnh thú cưng và file đính kèm, tạo tên ngẫu nhiên. |

### 2.4 Quyết định kiến trúc

| Quyết định | Lý do | Hệ quả/cân nhắc |
|---|---|---|
| Flask + Jinja2 | Nhỏ gọn, dễ triển khai cho đồ án. | Logic tập trung trong `app.py`; cần tái cấu trúc nếu quy mô tăng. |
| SQLite | Không cần máy chủ CSDL; phù hợp bản demo/LAN. | Chỉ phù hợp tải ghi thấp; cần backup và WAL nếu vận hành thực tế. |
| Session cookie | Đơn giản, tích hợp Flask. | Phải cấu hình `SECRET_KEY`, cookie flags và HTTPS đúng. |
| Partial unique index | Ngăn trùng slot chưa hủy. | SQLite transaction và xử lý `IntegrityError` vẫn bắt buộc. |
| File lưu trên filesystem | Dễ triển khai đồ án. | Cần backup, phân quyền thư mục và quét mã độc trong production. |

---

## 3. Phân tích Use Case

### 3.1 Sơ đồ Use Case

```mermaid
flowchart LR
    Guest(("Khách vãng lai"))
    Customer(("CUSTOMER"))
    Doctor(("DOCTOR"))
    Cashier(("CASHIER"))
    Admin(("ADMIN"))

    Guest --> UC_Public["Xem trang công khai"]
    Guest --> UC_Book["Đặt lịch không tài khoản"]
    Guest --> UC_Contact["Gửi liên hệ"]

    Customer --> UC_Auth["Đăng ký/Đăng nhập"]
    Customer --> UC_Pet["Quản lý thú cưng"]
    Customer --> UC_Vac["Quản lý/Xem tiêm phòng"]
    Customer --> UC_Book2["Đặt lịch"]
    Customer --> UC_Apt["Xem/Hủy/Đổi lịch"]
    Customer --> UC_Med["Xem bệnh án/Hóa đơn"]

    Doctor --> UC_Schedule["Xem ca khám"]
    Doctor --> UC_Exam["Lập bệnh án"]
    Doctor --> UC_Attach["Đính kèm kết quả"]
    Doctor --> UC_History["Xem lịch sử thú cưng"]

    Cashier --> UC_Approve["Duyệt lịch"]
    Cashier --> UC_Invoice["Lập/Xem/In hóa đơn"]

    Admin --> UC_User["Quản lý tài khoản"]
    Admin --> UC_Service["Quản lý dịch vụ"]
    Admin --> UC_Roster["Phân ca trực"]
    Admin --> UC_Report["Xem báo cáo"]
    Admin --> UC_Message["Quản lý liên hệ"]
```

### 3.2 Đặc tả Use Case chính

#### UC-01: Đăng nhập

- **Actor:** CUSTOMER, DOCTOR, CASHIER, ADMIN.
- **Tiền điều kiện:** Tài khoản tồn tại và `is_active = 1`.
- **Luồng chính:**
  1. Người dùng nhập username và mật khẩu.
  2. Hệ thống truy vấn tài khoản.
  3. Hệ thống kiểm tra password hash.
  4. Hệ thống xóa session cũ, lưu `user_id`, tạo CSRF token.
  5. Chuyển tới dashboard hoặc URL `next` hợp lệ.
- **Luồng thay thế:** Sai thông tin hoặc tài khoản bị khóa → thông báo chung, không tiết lộ tài khoản tồn tại hay không.
- **Ngoại lệ:** CSRF không hợp lệ → HTTP 400.
- **Hậu điều kiện:** Session xác thực được tạo.

#### UC-02: Quản lý thú cưng

- **Actor:** CUSTOMER.
- **Tiền điều kiện:** Đăng nhập với role CUSTOMER.
- **Luồng chính:** Thêm, xem, sửa, xóa hồ sơ thú cưng; kiểm tra owner bằng `customer_id`.
- **Luồng thay thế:** Pet không thuộc tài khoản → HTTP 404.
- **Ngoại lệ:** Upload sai định dạng → báo lỗi; dung lượng vượt 5 MB → HTTP 413.
- **Hậu điều kiện:** Thay đổi dữ liệu và/hoặc file ảnh được lưu.

#### UC-03: Đặt lịch khám

- **Actor:** Khách vãng lai hoặc CUSTOMER.
- **Tiền điều kiện:** Dịch vụ đang hoạt động; ngày hợp lệ; bác sĩ và slot còn khả dụng nếu chọn bác sĩ.
- **Luồng chính:**
  1. Chọn dịch vụ, ngày, bác sĩ và slot.
  2. Hệ thống lấy lịch trực và loại slot đã có lịch chưa hủy.
  3. Người dùng gửi form.
  4. Hệ thống validate dữ liệu và kiểm tra lại slot.
  5. Hệ thống insert appointment trong transaction.
  6. Nếu có bác sĩ, tạo notification.
  7. Commit và chuyển trang.
- **Luồng thay thế:** Không đăng nhập → nhập họ tên, số điện thoại, tên thú cưng; không lưu pet/customer.
- **Ngoại lệ:** Slot bị người khác chiếm → SQLite unique conflict, rollback, thông báo chọn giờ khác.
- **Hậu điều kiện:** Appointment ở trạng thái `Chờ duyệt`.

#### UC-04: Duyệt lịch

- **Actor:** CASHIER hoặc ADMIN.
- **Tiền điều kiện:** Lịch ở trạng thái `Chờ duyệt`.
- **Luồng chính:** Thu ngân chọn duyệt; hệ thống cập nhật `Đã xác nhận`.
- **Ngoại lệ:** Trạng thái không hợp lệ hoặc appointment không tồn tại → HTTP 404/400.
- **Hậu điều kiện:** Lịch được xác nhận.

#### UC-05: Khám và lập bệnh án

- **Actor:** DOCTOR.
- **Tiền điều kiện:** Lịch được phân công cho bác sĩ; trạng thái phù hợp.
- **Luồng chính:** Bác sĩ nhập sinh hiệu, triệu chứng, chẩn đoán, đơn thuốc, ngày tái khám và upload file tùy chọn.
- **Ngoại lệ:** File không đúng định dạng/dung lượng; owner/appointment không hợp lệ.
- **Hậu điều kiện:** Bệnh án được lưu; lịch chuyển `Đã hoàn thành` theo luồng hiện tại.

#### UC-06: Lập hóa đơn

- **Actor:** CASHIER hoặc ADMIN.
- **Tiền điều kiện:** Appointment hợp lệ; chưa có hóa đơn.
- **Luồng chính:** Nhập phí khám, thuốc, phụ thu và phương thức thanh toán; hệ thống tính tổng; lưu hóa đơn và các dòng invoice item.
- **Ngoại lệ:** Trùng hóa đơn hoặc dữ liệu âm/không hợp lệ → rollback.
- **Hậu điều kiện:** Hóa đơn có trạng thái thanh toán và có thể in.

### 3.3 Tiêu chí hoàn thành Use Case

| Use Case | Tiêu chí PASS |
|---|---|
| Đăng nhập | Đúng mật khẩu vào dashboard; sai/tài khoản khóa bị từ chối; session cũ bị xóa. |
| Quản lý thú cưng | Chỉ owner truy cập; CRUD đúng; upload hợp lệ/không hợp lệ theo quy tắc. |
| Đặt lịch | Không thể đặt slot đã bận; guest/customer đều đúng luồng; conflict được rollback. |
| Duyệt lịch | Chỉ CASHIER/ADMIN được duyệt; trạng thái chuyển đúng. |
| Khám bệnh | Chỉ DOCTOR được tạo bệnh án cho lịch được phân công; dữ liệu lưu đúng. |
| Hóa đơn | Chỉ CASHIER/ADMIN được tạo; tổng tiền bằng tổng các thành phần; không trùng hóa đơn. |

---

## 4. Biểu đồ tương tác và trạng thái

### 4.1 Sequence — Đặt lịch và kiểm tra slot

```mermaid
sequenceDiagram
    actor U as Người dùng
    participant UI as Browser/Jinja2
    participant API as Flask /api/slots
    participant DB as SQLite

    U->>UI: Chọn bác sĩ/ngày
    UI->>API: GET /api/slots?doctor_id=X&date=Y
    API->>DB: SELECT lịch trực
    API->>DB: SELECT appointment chưa hủy
    DB-->>API: Dữ liệu lịch trực và slot bận
    API-->>UI: JSON {slots:[...]}
    UI-->>U: Hiển thị slot trống

    U->>UI: Gửi form đặt lịch
    UI->>API: POST /dat-lich + CSRF
    API->>DB: BEGIN/INSERT
    alt Slot hợp lệ
        DB-->>API: INSERT thành công
        API->>DB: INSERT notification
        API->>DB: COMMIT
        API-->>UI: Redirect + thông báo thành công
    else Slot bị chiếm
        DB-->>API: UNIQUE constraint
        API->>DB: ROLLBACK
        API-->>UI: Thông báo chọn giờ khác
    end
```

### 4.2 Sequence — Tạo hóa đơn

```mermaid
sequenceDiagram
    actor C as Thu ngân
    participant UI as Browser
    participant App as Flask
    participant DB as SQLite

    C->>UI: Mở form tạo hóa đơn
    UI->>App: GET /cashier/invoices/new/{id}
    App->>DB: Kiểm tra appointment và hóa đơn hiện có
    App-->>UI: Form hóa đơn
    C->>UI: Nhập chi tiết và thanh toán
    UI->>App: POST + CSRF
    App->>App: Validate số tiền và phương thức
    App->>DB: BEGIN
    App->>DB: INSERT invoice
    App->>DB: INSERT invoice_items
    alt Thành công
        App->>DB: COMMIT
        App-->>UI: Redirect
    else Lỗi dữ liệu/ràng buộc
        App->>DB: ROLLBACK
        App-->>UI: 400/409 + thông báo
    end
```

### 4.3 Activity — Trạng thái lịch hẹn

```mermaid
stateDiagram-v2
    [*] --> ChoDuyet: Khách đặt lịch
    ChoDuyet --> DaXacNhan: Thu ngân duyệt
    ChoDuyet --> DaHuy: Khách hủy
    DaXacNhan --> DangKham: Bác sĩ bắt đầu
    DaXacNhan --> DaHuy: Hủy theo quy tắc
    DangKham --> DaHoanThanh: Lập bệnh án xong
    DaHoanThanh --> [*]
    DaHuy --> [*]
```

**Quy tắc trạng thái:** Lịch hẹn chỉ chuyển theo luồng hợp lệ. Hủy của khách có giới hạn thời gian; thay đổi trạng thái không được thực hiện bằng input tùy ý từ trình duyệt. Các trạng thái hợp lệ phải được kiểm tra tại server.

---

## 5. Thiết kế giao diện và giao diện lập trình

### 5.1 Giao diện người dùng

| Nhóm | Trang chính | Chức năng |
|---|---|---|
| Công khai | `/`, `/dich-vu`, `/bac-si`, `/lien-he`, `/chinh-sach` | Thông tin, dịch vụ, bác sĩ, liên hệ. |
| CUSTOMER | `/pets`, `/dat-lich`, `/my-appointments`, `/notifications` | Thú cưng, đặt lịch, lịch sử, thông báo. |
| DOCTOR | `/doctor`, `/doctor/schedules`, `/doctor/exams/<id>` | Ca khám, lịch trực, bệnh án. |
| CASHIER | `/cashier`, `/cashier/invoices/new/<id>` | Duyệt lịch, hóa đơn. |
| ADMIN | `/admin`, `/admin/staff`, `/admin/services`, `/admin/schedules` | Quản trị tài khoản, dịch vụ, ca trực. |

### 5.2 API nội bộ

| Endpoint | Method | Quyền | Request | Response |
|---|---|---|---|---|
| `/api/slots` | GET | Công khai | `doctor_id`, `date`, tùy chọn `exclude_id` | `200: {"slots":[...]}` |
| `/dat-lich` | POST | Guest/CUSTOMER | Form đặt lịch + CSRF | `302` hoặc `400/413/409` |
| `/pets/<id>/delete` | POST | CUSTOMER | CSRF | `302`; owner sai → `404` |
| `/cashier/appointments/<id>/approve` | POST | CASHIER/ADMIN | CSRF | `302` hoặc `403/404` |
| `/doctor/exams/<id>` | POST | DOCTOR | Form bệnh án/upload + CSRF | `302` hoặc `400/403/404/413` |

### 5.3 Quy tắc giao diện

- Mọi form POST phải có hidden field CSRF token.
- Form sử dụng server-side validation làm nguồn xác thực chính.
- JavaScript chỉ cải thiện UX; không thay thế kiểm tra server.
- Thông báo lỗi không lộ stack trace, password hash hoặc dữ liệu nhạy cảm.
- Các route có dữ liệu cá nhân phải kiểm tra role và ownership.

---

## 6. Thiết kế dữ liệu

### 6.1 Các thực thể chính

```mermaid
erDiagram
    USERS ||--o| CUSTOMERS : "hồ sơ"
    USERS ||--o{ DOCTOR_SCHEDULES : "lịch trực"
    USERS ||--o{ APPOINTMENTS : "bác sĩ"
    USERS ||--o{ MEDICAL_RECORDS : "bác sĩ khám"
    USERS ||--o{ NOTIFICATIONS : "nhận"

    CUSTOMERS ||--o{ PETS : "nuôi"
    CUSTOMERS ||--o{ APPOINTMENTS : "đặt"
    CUSTOMERS ||--o{ INVOICES : "thanh toán"

    PETS ||--o{ VACCINATIONS : "tiêm"
    PETS ||--o{ APPOINTMENTS : "khám"
    PETS ||--o{ MEDICAL_RECORDS : "bệnh án"

    SERVICES ||--o{ APPOINTMENTS : "dịch vụ"
    APPOINTMENTS ||--o| MEDICAL_RECORDS : "bệnh án"
    APPOINTMENTS ||--o| INVOICES : "hóa đơn"
    INVOICES ||--o{ INVOICE_ITEMS : "chi tiết"
```

### 6.2 Ràng buộc dữ liệu quan trọng

| Thực thể | Ràng buộc |
|---|---|
| `users` | username unique; role thuộc 4 giá trị; email unique; password hash không rỗng. |
| `customers` | Một user có tối đa một customer profile; FK cascade về users. |
| `pets` | FK customer cascade; thông tin bắt buộc name/species. |
| `vaccinations` | FK pet cascade; ngày tiêm bắt buộc. |
| `doctor_schedules` | Một bác sĩ chỉ có một lịch trực/ngày. |
| `appointments` | Partial unique index trên `(doctor_id, appointment_date, time_slot)` cho lịch chưa hủy. |
| `medical_records` | Một appointment có tối đa một medical record. |
| `invoices` | Một appointment có tối đa một invoice; phương thức chỉ Tiền mặt/Chuyển khoản. |
| `invoice_items` | amount không âm; FK invoice cascade. |

### 6.3 Transaction

- Đặt lịch: insert appointment + notification trong cùng transaction.
- Tạo hóa đơn: insert invoice + invoice_items trong cùng transaction.
- Khi phát sinh `sqlite3.IntegrityError` hoặc lỗi khác: rollback.
- Bật `PRAGMA foreign_keys = ON` cho mỗi connection.
- Backup schema/database trước migration theo NFR-06.

---

## 7. Thiết kế phân quyền

### 7.1 Ma trận RBAC

| Chức năng | Guest | CUSTOMER | DOCTOR | CASHIER | ADMIN |
|---|:---:|:---:|:---:|:---:|:---:|
| Trang công khai, dịch vụ, bác sĩ | Có | Có | Có | Có | Có |
| Đăng ký/đăng nhập | Có | Có | Có | Có | Có |
| Đặt lịch không tài khoản | Có | Có | Không | Không | Có thể qua admin |
| Quản lý thú cưng/tác vụ tiêm | Không | Có, chỉ owner | Không | Không | Không |
| Xem/hủy/đổi lịch của mình | Không | Có, chỉ owner | Không | Không | Có |
| Xem ca khám | Không | Không | Có, lịch được phân công | Không | Có |
| Lập bệnh án | Không | Không | Có | Không | Không |
| Duyệt lịch | Không | Không | Không | Có | Có |
| Lập/in hóa đơn | Không | Không | Không | Có | Có |
| Quản lý nhân sự/dịch vụ/ca trực | Không | Không | Không | Không | Có |
| Xem báo cáo | Không | Không | Không | Không | Có |
| Quản lý tin nhắn | Không | Không | Không | Không | Có |

### 7.2 Quy tắc enforcement

- Decorator `role_required(*roles)` kiểm tra đăng nhập trước, sau đó kiểm tra role.
- Chưa đăng nhập: redirect tới `/login?next=<path>`.
- Sai role: HTTP 403.
- Owner check phải thực hiện bằng truy vấn có `customer_id/user_id`; không dựa vào URL/UI.
- Route xem hóa đơn/bệnh án phải kiểm tra quyền xem và ownership theo nghiệp vụ.
- Không tin dữ liệu role, customer_id hoặc owner_id gửi từ form; lấy từ session/database.

---

## 8. Thiết kế bảo mật

### 8.1 Xác thực và session

- Mật khẩu băm bằng Werkzeug `generate_password_hash`/`check_password_hash` (PBKDF2-SHA256 theo triển khai Werkzeug hiện tại).
- Không lưu mật khẩu rõ.
- Khi đăng nhập thành công: `session.clear()`, lưu `user_id`, tạo CSRF token.
- Khi đăng xuất: xóa session.
- Production phải đặt `PETCARE_SECRET_KEY` dài và bí mật.

### 8.2 Cookie session

Tại thời điểm thiết kế hiện tại, ứng dụng chưa cấu hình rõ:

- `SESSION_COOKIE_SECURE`;
- `SESSION_COOKIE_HTTPONLY`;
- `SESSION_COOKIE_SAMESITE`;
- `PERMANENT_SESSION_LIFETIME`.

Thiết kế vận hành yêu cầu cấu hình:

| Thuộc tính | Giá trị đề xuất |
|---|---|
| `SESSION_COOKIE_SECURE` | `True` khi dùng HTTPS |
| `SESSION_COOKIE_HTTPONLY` | `True` |
| `SESSION_COOKIE_SAMESITE` | `Lax` hoặc `Strict` theo luồng |
| `PERMANENT_SESSION_LIFETIME` | Phù hợp chính sách, ví dụ 30 phút không hoạt động |

Chỉ kiểm tra PASS khi cấu hình được kiểm tra trên môi trường triển khai.

### 8.3 CSRF

- Mọi POST phải có CSRF token trong form.
- Token được sinh bằng `secrets.token_urlsafe(32)`.
- `before_request` dùng `secrets.compare_digest`.
- Thiếu/sai token: HTTP 400.

### 8.4 Upload

- Kiểm tra extension: PNG/JPG/JPEG/WEBP.
- Giới hạn toàn ứng dụng: 5 MB (`MAX_CONTENT_LENGTH`).
- Tên file sinh bằng `secrets.token_hex(12)`; `secure_filename` được dùng khi lưu.
- Lưu theo thư mục `pets`, `medical`, `doctors` tùy nghiệp vụ.
- Thiết kế production còn cần kiểm tra MIME/magic bytes, kích thước thực tế, tên file và quét mã độc.

### 8.5 Các nguy cơ và xử lý

| Nguy cơ | Kiểm soát thiết kế |
|---|---|
| SQL Injection | Tham số hóa SQL bằng `?`. |
| CSRF | Token/session + kiểm tra tất cả POST. |
| Broken access control | Decorator role + owner check server-side. |
| Session hijacking | Secret mạnh, HTTPS, Secure/HttpOnly/SameSite. |
| XSS | Jinja2 autoescape; không đưa dữ liệu không tin cậy vào HTML không escape. |
| Path traversal | Tên file được tạo ngẫu nhiên và secure. |
| DoS upload | Giới hạn 5 MB và whitelist extension. |
| Race condition đặt slot | Partial unique index + transaction + bắt `IntegrityError`. |

---

## 9. Xử lý lỗi, logging và tính nhất quán

### 9.1 Mã lỗi

| Mã | Khi nào |
|---|---|
| 400 | CSRF sai, dữ liệu form không hợp lệ hoặc trạng thái không hợp lệ. |
| 403 | Đã đăng nhập nhưng sai role. |
| 404 | Resource không tồn tại hoặc không thuộc quyền truy cập. |
| 413 | File vượt giới hạn 5 MB. |
| 409 | Slot trùng hoặc vi phạm unique constraint. |
| 500 | Lỗi hệ thống không mong muốn; không hiển thị stack trace cho người dùng. |

### 9.2 Quy tắc xử lý

- Bắt `sqlite3.IntegrityError` cho conflict dữ liệu và rollback.
- Bắt/ghi nhận lỗi upload; không để file dở dang làm resource orphan.
- Không hiển thị thông tin bí mật trong thông báo/lỗi.
- Ghi log request và lỗi có correlation/time/user_id khi có thể.
- Không log mật khẩu, CSRF token hoặc dữ liệu thanh toán nhạy cảm.
- Khi transaction thất bại, rollback toàn bộ thay đổi liên quan.

---

## 10. Yêu cầu phi chức năng và tiêu chí kiểm chứng

| Mã | Yêu cầu | Phương pháp đo | Tiêu chí PASS |
|---|---|---|---|
| NFR-01 | Bảo mật mật khẩu | Kiểm tra source/schema và đăng nhập | Không lưu plain-text; hash đúng; mật khẩu sai bị từ chối. |
| NFR-02 | RBAC | Test role mỗi endpoint | Sai role → 403; guest được redirect/không truy cập. |
| NFR-03 | CSRF | Gửi POST thiếu/sai token | HTTP 400; không thay đổi DB. |
| NFR-04 | Upload | Test extension/dung lượng/MIME | Chỉ chấp nhận loại cho phép; >5 MB bị từ chối; file được rename an toàn. |
| NFR-05 | Hiệu năng | Load test trên dữ liệu nhỏ (<1.000 bệnh án) | 95% request trang <2 giây trong môi trường test đã chuẩn hóa. |
| NFR-06 | Tính toàn vẹn slot | Hai request đặt cùng slot đồng thời | Chỉ 1 thành công; request còn lại rollback và thông báo conflict. |
| NFR-07 | Backup | Thực hiện backup/migration | File backup tồn tại trước migration; restore thành công. |
| NFR-08 | Tương thích | Chạy Python 3.10+, Flask 3.x trên Windows | Ứng dụng khởi động và các luồng smoke test PASS. |
| NFR-09 | Kiểm thử | Chạy pytest và E2E | Test suite PASS; DB test độc lập với production. |
| NFR-10 | Giao diện | Kiểm tra responsive và in hóa đơn | Trang dùng được ở mobile/desktop; hộp thoại in hiển thị hóa đơn. |

---

## 11. Kiến trúc triển khai và vận hành

### 11.1 Cấu hình môi trường

Các biến môi trường quan trọng:

- `PETCARE_SECRET_KEY`;
- `PETCARE_ADMIN_USER`;
- `PETCARE_ADMIN_PASSWORD`;
- `PETCARE_DOCTOR_PASSWORD`;
- `PETCARE_CASHIER_PASSWORD` nếu được dùng trong cấu hình triển khai;
- `PETCARE_DB_PATH` nếu cấu hình hỗ trợ thay đổi DB.

Không đặt mật khẩu mặc định vào source hoặc môi trường production.

### 11.2 Khởi động

1. Tạo virtual environment.
2. Cài `requirements.txt`.
3. Tạo thư mục `instance/` và `static/uploads/`.
4. Đặt biến môi trường bí mật.
5. Chạy migration/init.
6. Chạy health check/smoke test.

### 11.3 Backup và khôi phục

- Backup SQLite trước migration.
- Lưu backup ở `instance/backups/`.
- Kiểm tra backup bằng restore vào DB test.
- Bảo vệ quyền truy cập thư mục backup.
- Backup đồng thời thư mục upload nếu dữ liệu file là một phần hệ thống.

### 11.4 Giám sát

- Ghi log thời gian, route, status code, user_id (khi có), lỗi.
- Theo dõi dung lượng DB/upload.
- Theo dõi lỗi 400/403/404/500.
- Kiểm tra định kỳ khóa ngoại, integrity của SQLite và khả năng restore.

---

## 12. Truy vết yêu cầu và kiểm chứng

### 12.1 Ma trận truy vết

| Yêu cầu SRS | Thiết kế SAD | Test/kiểm chứng |
|---|---|---|
| FR-01 Đăng ký | UC-01, Security 8.1 | Test registration hợp lệ/sai/trùng username |
| FR-02/03 Đăng nhập/đăng xuất | UC-01, 8.1 | Session lifecycle test |
| FR-04/05 RBAC/CSRF | 7, 8.3 | Role matrix + POST thiếu/sai token |
| FR-10–14 Quản lý thú cưng/upload | UC-02, 8.4 | CRUD, owner, extension, size |
| FR-20–25 Đặt lịch | UC-03, 4.1 | Slot empty/busy, guest/customer, race condition |
| FR-30–36 Khám/lịch sử | UC-05, 4.3 | Role, appointment ownership, upload, record |
| FR-40–45 Thanh toán | UC-06, 4.2 | Invoice total, item, payment method, print |
| FR-50–55 Admin | 7, 5.1 | Staff/service/schedule/report/message test |
| NFR-01–10 | 10 | Security, performance, backup, compatibility, test suite |

### 12.2 Kế hoạch kiểm thử

| Loại | Phạm vi | Công cụ/ghi chú |
|---|---|---|
| Unit | Validation, helper, password, slot | pytest |
| Integration | Route + SQLite + session + transaction | pytest/TestClient |
| API | `/api/slots` và response JSON | pytest/Postman/Newman |
| Security | RBAC, CSRF, upload, SQLi/XSS cơ bản | Test cases chuyên biệt |
| Concurrency | Hai request đặt cùng slot | Thread/process test hoặc 2 client đồng thời |
| E2E | Luồng customer → cashier → doctor → invoice | Browser/Postman/pytest |
| UAT | Hội đồng/người dùng thử | Checklist và kịch bản demo |

### 12.3 Hạng mục bàn giao

- Mã nguồn ứng dụng;
- SRS và SAD;
- Database schema;
- Bộ test case và traceability;
- Kết quả pytest/Newman/E2E;
- Hướng dẫn cài đặt/vận hành;
- Bằng chứng backup/restore và security test.

---

## 13. Rủi ro và kỹ thuật giảm thiểu

| Rủi ro | Ảnh hưởng | Giảm thiểu |
|---|---|---|
| SQLite concurrent write | Conflict, timeout | Giữ transaction ngắn, busy timeout, kiểm tra unique, migration sang DB server nếu tải tăng. |
| Secret key thay đổi/tạo ngẫu nhiên | Session mất hiệu lực sau restart | Đặt `PETCARE_SECRET_KEY` ổn định trong production. |
| Upload mã độc | Hệ thống bị xâm nhập | Whitelist + magic bytes + quét mã độc + thư mục không thực thi. |
| Owner check thiếu | Dữ liệu cá nhân bị truy cập | Test negative theo từng route và owner. |
| Dữ liệu backup không đầy đủ | Mất dữ liệu/file | Backup DB và upload, thử restore định kỳ. |
| Logic tập trung `app.py` | Khó bảo trì | Tách module routes/services/repository khi mở rộng. |

---

## 14. Kết luận

Thiết kế PetCare đáp ứng phạm vi đồ án bằng kiến trúc Flask–SQLite đơn giản, phân lớp theo route/controller/business/data, RBAC/CSRF và ràng buộc dữ liệu. Để được xem là kiểm chứng được, mọi yêu cầu phi chức năng phải có bằng chứng đo lường, test case và kết quả PASS/FAIL; các cấu hình bảo mật cookie chưa rõ trong mã phải được cấu hình và kiểm tra trước production.
