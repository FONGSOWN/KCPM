# TEST PLAN & CẤU HÌNH MÔI TRƯỜNG KIỂM THỬ – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Phạm vi:** Luồng 2 – Quản lý thú cưng (Customer Pet Management & Vaccinations)  
> **Cập nhật:** 2026-12-26

---

## 1. Mục tiêu và Phạm vi kiểm thử

- **Mục tiêu:** Xác minh toàn bộ chức năng CRUD thú cưng, upload ảnh, sổ tiêm phòng, phân quyền RBAC, bảo vệ CSRF, và luồng End-to-End đặt lịch cho thú cưng hoạt động đúng theo [docs/SRS_PetCare.md](../../SRS_PetCare.md) và mã nguồn [app.py](../../../app.py).
- **Trong phạm vi (In-scope):**
  - Routes: `/pets`, `/pets/new`, `/pets/<id>/edit`, `/pets/<id>/delete`, `/pets/<id>/vaccinations`.
  - Tương tác: `/login` (Customer), `/dat-lich` (chọn thú cưng khi đặt lịch).
  - Phi chức năng: RBAC (`@role_required("CUSTOMER")`), IDOR (`pet_or_404`), CSRF (`csrf_protect()`), Upload file (`ALLOWED_EXTENSIONS`, `MAX_CONTENT_LENGTH = 5MB`).
- **Ngoài phạm vi (Out-of-scope):**
  - Quản lý nhân sự/dịch vụ (Admin), Lập bệnh án (Doctor), Thanh toán hóa đơn (Cashier).

---

## 2. Cấu hình môi trường kiểm thử (Công việc 3)

### 2.1 Tách biệt cấu hình dùng chung và cấu hình local

| Thành phần | File dùng chung (Commit lên Git) | File local / bí mật (KHÔNG commit) |
|---|---|---|
| Biến môi trường Flask | [.env.example](../../../.env.example) | `.env` (đã có trong `.gitignore`) |
| Cơ sở dữ liệu test | [seed_demo.py](../../../seed_demo.py) (tạo dữ liệu chuẩn) | `instance/petcare.db` hoặc DB tạm `tmp_path` trong `pytest` |
| Postman Environment | [postman/environments/PetCare-Local.postman_environment.json](../../../postman/environments/PetCare-Local.postman_environment.json) (để trống `username`, `password`) | Truyền qua Postman UI local hoặc tham số `--env-var` của Newman lúc chạy |

### 2.2 Thông số môi trường chuẩn

- **Base URL (Local):** `http://127.0.0.1:5000`
- **Database Test:**
  - Với **Pytest / E2E:** SQLite tạm (`tmp_path / "test.db"`), cô lập hoàn toàn với `instance/petcare.db`.
  - Với **Postman / Newman:** Flask dev server chạy với DB test riêng (ví dụ `instance/petcare_test.db` hoặc `instance/petcare.db` đã seed qua `seed_demo.py`).
- **Cơ chế Authentication:**
  - Flask Cookie Session (`session`), thiết lập sau khi `POST /login` thành công (302 redirect).
- **Cơ chế CSRF Token:**
  - Mọi `POST` yêu cầu field `csrf_token` trùng khớp `session["csrf_token"]`.
  - Postman Collection tự động trích xuất `csrf_token` từ HTML response thông qua collection-level `test` script.
- **Tài khoản test (Test Accounts):**
  - `CUSTOMER`: `demo_customer` (tạo bởi [seed_demo.py](../../../seed_demo.py) với `PETCARE_DEMO_PASSWORD` từ biến môi trường local, không lưu cứng trong Git).
  - `DOCTOR`: `demo_doctor` (dùng để kiểm thử RBAC 403).
  - `ADMIN`: cấu hình qua `PETCARE_ADMIN_USER` / `PETCARE_ADMIN_PASSWORD` trong `.env`.

---

## 3. Chiến lược và Tiêu chí kiểm thử

- **Công cụ sử dụng:**
  - `pytest`: Unit test, Validation, Boundary Value, Upload file, RBAC/IDOR, E2E test ([tests/pet_management/](../../../tests/pet_management/), [tests/e2e/](../../../tests/e2e/)).
  - **Postman + Newman + Newman HTML/HTMLExtra Reporter:** Kiểm thử HTTP request/response thực tế trên server Flask đang chạy.
- **Tiêu chí đạt (Pass Criteria):**
  - Toàn bộ Test Case Positive/Negative/Security chạy thực tế và ghi nhận kết quả trung thực.
  - Các khác biệt giữa SRS và source code được ghi nhận đầy đủ, không sửa source/SRS trái phép để ép PASS.
