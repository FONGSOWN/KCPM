# BÁO CÁO TỔNG KẾT KIỂM CHỨNG PHẦN MỀM – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Repository:** `https://github.com/FONGSOWN/KCPM` (Branch: `main`)  
> **Ngày hoàn thành:** 26/12/2026

---

## 1. Mục tiêu kiểm thử
Kiểm chứng toàn diện chức năng và phi chức năng của **Luồng 2 – Quản lý thú cưng (Pet Management)** trên ứng dụng Flask PetCare: xác thực, phân quyền RBAC/IDOR, bảo vệ CSRF, CRUD hồ sơ thú cưng, upload ảnh, sổ tiêm phòng, tương tác đặt lịch E2E và tự động hóa kiểm thử bằng Postman/Newman + Pytest + Jenkins.

## 2. Phạm vi kiểm thử
- **Routes thuộc Luồng 2:** `/pets`, `/pets/new`, `/pets/<id>/edit`, `/pets/<id>/delete`, `/pets/<id>/vaccinations`.
- **Routes liên quan:** `/login`, `/dat-lich`.
- **Yêu cầu SRS:** FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-04, FR-05, NFR-01, NFR-02, NFR-03, NFR-04.

## 3. Môi trường và công cụ
- **Hệ điều hành & Runtime:** Windows 11, Python 3.13.7, Flask 3.1.3, SQLite 3, Node.js v22.20.0.
- **Công cụ kiểm thử:** `pytest 8.4.2`, Postman Collection v2.1 + Newman + `newman-reporter-htmlextra`.
- **CI/CD:** Jenkinsfile (`jenkins/Jenkinsfile`) — chưa thực thi trực tiếp do máy hiện tại chưa cài Jenkins Server.

## 4. Phương pháp kiểm thử
- **Black-box:** Equivalence Partitioning (đầy đủ trường / tối thiểu trường), Boundary Value Analysis (`name > 100 ký tự`, `weight = -5`, file `> 5 MB`), Negative Testing.
- **Security & Access Control:** Authentication (anonymous redirect 302), RBAC (`DOCTOR` bị 403), IDOR (`pet_or_404` trả 404 với pet của customer khác), CSRF token sai (400), Upload file `.exe` bị chặn.
- **API / HTTP Testing:** Chạy Postman Collection qua Newman trên server Flask thực tế (`127.0.0.1:5055`).
- **End-to-End Testing:** Kịch bản liên hoàn Đăng nhập → Xem → Thêm → Sửa → Tiêm phòng → Đặt lịch → Xóa.

## 5. Danh sách Test Case & Kết quả thực tế (25 Test Cases)

| ID | Tên Test Case | Công cụ | Trạng thái | Kết quả thực tế |
|---|---|---|---|---|
| TC-PET-01 | Truy cập `/pets` khi chưa đăng nhập | Pytest & Newman | **PASS** | `302 Found` redirect về `/login` |
| TC-PET-02 | Xem danh sách `/pets` với CUSTOMER | Pytest & Newman | **PASS** | `200 OK`, chỉ hiện pet của customer đang đăng nhập |
| TC-PET-03 | Role DOCTOR truy cập `/pets` | Pytest | **PASS** | `403 Forbidden` |
| TC-PET-04 | GET `/pets/new` | Pytest & Newman | **PASS** | `200 OK`, có `csrf_token` |
| TC-PET-05 | POST `/pets/new` dữ liệu hợp lệ | Pytest & Newman | **PASS** | `302 Found` → `/pets`, lưu DB thành công |
| TC-PET-06 | POST `/pets/new` tối thiểu trường bắt buộc | Pytest | **PASS** | `302 Found` → `/pets` |
| TC-PET-07 | POST `/pets/new` thiếu `name`, `species` | Pytest & Newman | **PASS** | `200 OK`, không redirect, hiện thông báo lỗi |
| TC-PET-08 | BVA `name` 150 ký tự | Pytest | **PASS** | Cắt còn 100 ký tự, không lỗi 500 |
| TC-PET-09 | BVA `weight = -5` | Pytest | **FAIL** | **BUG-PET-01:** Server trả `302`, chấp nhận cân nặng âm |
| TC-PET-10 | POST `/pets/new` sai `csrf_token` | Pytest & Newman | **PASS** | `400 Bad Request` |
| TC-PET-11 | Upload ảnh `.png` hợp lệ | Pytest | **PASS** | `302 Found`, lưu vào `uploads/pets/*.png` |
| TC-PET-12 | Upload file `.exe` | Pytest | **PASS** | `200 OK`, từ chối với flash lỗi định dạng |
| TC-PET-13 | Upload file `> 5 MB` | Pytest | **PASS** | `413 Request Entity Too Large` |
| TC-PET-14 | GET `/pets/<id>/edit` | Pytest & Newman | **PASS** | `200 OK`, có `csrf_token` |
| TC-PET-15 | POST `/pets/<id>/edit` hợp lệ | Pytest & Newman | **PASS** | `302 Found`, cập nhật dữ liệu thành công |
| TC-PET-16 | POST `/pets/<id>/edit` thiếu `name` | Pytest & Newman | **PASS** | `200 OK`, không ghi đè DB |
| TC-PET-17 | IDOR / Pet không tồn tại (`/edit`) | Pytest & Newman | **PASS** | `404 Not Found` |
| TC-PET-18 | GET `/pets/<id>/vaccinations` | Pytest & Newman | **PASS** | `200 OK`, có `csrf_token` |
| TC-PET-19 | POST `/pets/<id>/vaccinations` hợp lệ | Pytest & Newman | **PASS** | `302 Found`, lưu mũi tiêm `"Rabies"` |
| TC-PET-20 | POST `/pets/<id>/vaccinations` thiếu trường | Pytest & Newman | **PASS** | `200 OK`, không redirect |
| TC-PET-21 | Role DOCTOR truy cập `/vaccinations` | Pytest | **PASS** | `403 Forbidden` (Ghi nhận lệch SRS FR-15) |
| TC-PET-22 | POST `/pets/<id>/delete` sai `csrf_token` | Pytest & Newman | **PASS** | `400 Bad Request` |
| TC-PET-23 | POST `/pets/999999/delete` & IDOR | Pytest & Newman | **PASS** | `404 Not Found` |
| TC-PET-24 | POST `/pets/<id>/delete` hợp lệ | Pytest & Newman | **PASS** | `302 Found`, xóa pet & cascade `vaccinations` |
| TC-E2E-01 | E2E Lifecycle + Đặt lịch + Xóa pet | Pytest E2E | **FAIL** | **BUG-PET-02:** Bước 1–7 PASS; Bước 8 xóa pet đã đặt lịch bị `500 IntegrityError` |

## 6. Thống kê PASS / FAIL / NOT RUN / BLOCKED

- **Tổng số Test Case thiết kế (Luồng 2):** 25
  - **PASS:** 23 (92%)
  - **FAIL:** 2 (8% — `TC-PET-09`, `TC-E2E-01`)
  - **NOT RUN:** 0
  - **BLOCKED:** 0 (ở mức Test Case); riêng **Jenkins Pipeline** ở trạng thái **BLOCKED / NOT RUN** do chưa cài đặt Jenkins trên máy.
- **Baseline Pytest hệ thống (31 tests cũ):** 31/31 PASSED.
- **Newman (Postman Collection):** 22/22 requests, 47/47 assertions PASSED.

## 7. Các lỗi đã phát hiện
1. **`BUG-PET-01` (Trung bình):** Không validate `weight > 0` khi tạo/sửa thú cưng (`app.py:pet_form`).
2. **`BUG-PET-02` (Cao):** Xóa thú cưng đã có lịch hẹn trong `appointments` gây lỗi `500 sqlite3.IntegrityError: FOREIGN KEY constraint failed` (`app.py:700`).
3. **`SRS-GAP-01` (Trung bình):** SRS FR-15 cho phép bác sĩ ghi nhận tiêm phòng, nhưng `app.py:705` chỉ cho phép `CUSTOMER`.

## 8. Minh chứng và đường dẫn tương ứng
- [`docs/testing/evidence/pet-management/newman-report.html`](../evidence/pet-management/newman-report.html)
- [`docs/testing/evidence/pet-management/newman-report.json`](../evidence/pet-management/newman-report.json)
- [`docs/testing/evidence/pet-management/newman_cli_log.txt`](../evidence/pet-management/newman_cli_log.txt)
- [`docs/testing/evidence/pet-management/pytest_pet_e2e_log.txt`](../evidence/pet-management/pytest_pet_e2e_log.txt)
- [`docs/testing/evidence/pet-management/pytest_e2e_log.txt`](../evidence/pet-management/pytest_e2e_log.txt)

## 9. Kết quả Postman / Newman
- Đã hoàn thiện Collection YAML + export JSON v2.1 (`PetCare-Pet-Management.postman_collection.json`) và Environment (`PetCare-Local.postman_environment.json`).
- Chạy thành công **22/22 requests**, **47/47 assertions PASSED** trong 2.1 giây trên Flask server `127.0.0.1:5055`.

## 10. Kết quả E2E
- Thực thi `tests/e2e/test_pet_management_e2e.py`: Các bước 1–7 (Đăng nhập → Xem → Thêm → Sửa → Tiêm phòng → Đặt lịch gắn `pet_id`) hoạt động chính xác; bước 8 (Xóa thú cưng đã có lịch hẹn) phát hiện lỗi `BUG-PET-02` (`500 IntegrityError`).

## 11. Kết quả Jenkins
- **Trạng thái:** `NOT RUN / BLOCKED` (máy Windows hiện tại chưa cài đặt dịch vụ Jenkins).
- Đã hoàn thiện `jenkins/Jenkinsfile` và `jenkins/README.md` để sẵn sàng chạy ngay khi cài Jenkins.

## 12. Hạn chế công nghệ
Xem chi tiết tại [`technology-limitations.md`](technology-limitations.md) và [`postman-extensions.md`](postman-extensions.md).

## 13. Kết luận và hướng phát triển
Luồng 2 (Pet Management) đã được kiểm chứng đầy đủ bằng cả Pytest và Postman/Newman. Các chức năng CRUD cơ bản, CSRF, RBAC và IDOR hoạt động tốt; tuy nhiên cần khắc phục `BUG-PET-02` (ràng buộc khóa ngoại khi xóa pet có lịch hẹn), `BUG-PET-01` (validate cân nặng âm) và thống nhất phân quyền tiêm phòng FR-15 trước khi nghiệm thu cuối cùng.

---

## Checklist tự kiểm tra yêu cầu giảng viên (Mục 17F)

- [x] Rà soát SRS & lập RTM (`SRS-review.md`, `traceability-matrix.md`)
- [x] Thiết kế đầy đủ Test Case (Positive, Negative, BVA, EP, Upload, RBAC, IDOR, CSRF, E2E)
- [x] Thiết lập Config tách biệt bí mật (`.env` không commit, `PetCare-Local.postman_environment.json`)
- [x] Hoàn thiện Postman Collection (YAML + JSON v2.1) & chạy thực tế bằng Newman + HTMLExtra
- [x] Đánh giá Postman Extensions & Giới hạn công nghệ
- [x] Thiết kế & thực thi E2E test (`tests/e2e/test_pet_management_e2e.py`)
- [x] Tạo `jenkins/Jenkinsfile` & hướng dẫn cài đặt Windows (`jenkins/README.md`) — ghi nhận trung thực chưa chạy trên Jenkins Server
- [x] Tạo Weekly Report, Work Log, Test Report, Final Report & lưu đầy đủ bằng chứng thực thi
