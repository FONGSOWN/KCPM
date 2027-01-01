# BÁO CÁO TỔNG KẾT KIỂM CHỨNG PHẦN MỀM – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Thành viên:** Dương Như Phong Sơn (**Software Verification & Testing** – Luồng 2: Pet Management)  
> **Repository:** `https://github.com/FONGSOWN/KCPM` (Branch: `main`)  
> **Ngày hoàn thành:** 26/12/2026  
> **Tài liệu liên quan:** [son-contribution.md](../son-contribution.md) | [weekly-report.md](weekly-report.md) | [work-log.md](work-log.md) | [SRS-review.md](SRS-review.md) | [test-plan.md](test-plan.md) | [traceability-matrix.md](traceability-matrix.md) | [test-report.md](test-report.md)

---

## 1. Mục tiêu kiểm thử
Kiểm chứng toàn diện chức năng và phi chức năng của **Luồng 2 – Quản lý thú cưng (Pet Management)** trên ứng dụng Flask PetCare: xác thực, phân quyền RBAC/IDOR, bảo vệ CSRF, CRUD hồ sơ thú cưng, upload ảnh, sổ tiêm phòng, tương tác đặt lịch E2E và tự động hóa kiểm thử bằng Postman/Newman + Pytest + Jenkins.

## 2. Phạm vi kiểm thử
- **Routes thuộc Luồng 2:** `/pets`, `/pets/new`, `/pets/<id>/edit`, `/pets/<id>/delete`, `/pets/<id>/vaccinations`.
- **Routes liên quan:** `/login`, `/dat-lich`.
- **Yêu cầu SRS:** FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-04, FR-05, NFR-01, NFR-02, NFR-03, NFR-04.

## 3. Công cụ sử dụng
- **Runtime & Backend:** Windows 11, Python 3.13.7, Flask 3.1.3, SQLite 3, Node.js v22.20.0.
- **Automated Testing:** `pytest 8.4.2`, Postman Collection v2.1 + Newman + `newman-reporter-htmlextra`.
- **CI/CD:** Jenkins `2.580.3 LTS` (`http://localhost:8080`), Java `21.0.8`, Pipeline Job `KCPM-Pet-Management` ([jenkins/Jenkinsfile](../../../jenkins/Jenkinsfile), [jenkins/run_newman_ci.py](../../../jenkins/run_newman_ci.py)).

## 4. Các loại kiểm thử đã thực hiện
- **Black-box Testing:** Equivalence Partitioning (đầy đủ trường / tối thiểu trường), Boundary Value Analysis (`name > 100 ký tự`, `weight = -5`, file `> 5 MB`), Negative Testing.
- **Security & Access Control:** Authentication (anonymous redirect 302), RBAC (`DOCTOR` bị 403), IDOR (`pet_or_404` trả 404 với pet của customer khác), CSRF token sai (400), Upload file `.exe` bị chặn.
- **API / HTTP Testing:** Chạy Postman Collection qua Newman trên server Flask thực tế (`127.0.0.1:5055`).
- **End-to-End Testing:** Kịch bản liên hoàn Đăng nhập → Xem → Thêm → Sửa → Tiêm phòng → Đặt lịch → Xóa.

## 5. Kết quả thực thi (25 Test Cases & Các bộ kiểm thử)

### 5.1 Thống kê tổng hợp
- **Bộ 25 Test Case Luồng 2:** **23 PASS (92%)**, **2 FAIL (8% — `TC-PET-09`, `TC-E2E-01`)**, **0 NOT RUN**, **0 BLOCKED**.
- **Pytest Baseline (31 tests nền tảng):** **31/31 PASSED**.
- **Pytest Luồng 2 ([test_pet_management.py](../../../tests/pet_management/test_pet_management.py)):** **17 PASSED, 1 FAILED** (`TC-PET-09`).
- **Pytest E2E ([test_pet_management_e2e.py](../../../tests/e2e/test_pet_management_e2e.py)):** **0 PASSED, 1 FAILED** (`TC-E2E-01`).
- **Newman (Postman Collection):** **22/22 requests, 47/47 assertions PASSED** (cả local và trên Jenkins Build #2).

### 5.2 Chi tiết 25 Test Case
> **Bộ Test Case đầy đủ (kèm mục tiêu, tiền điều kiện, dữ liệu, các bước & kết quả thực tế):** [docs/testing/test-cases/pet-management.md](../test-cases/pet-management.md)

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

## 6. Các lỗi đã phát hiện
1. **`BUG-PET-01` (Trung bình):** Không validate `weight > 0` khi tạo/sửa thú cưng (`app.py:pet_form`).
2. **`BUG-PET-02` (Cao):** Xóa thú cưng đã có lịch hẹn trong `appointments` gây lỗi `500 sqlite3.IntegrityError: FOREIGN KEY constraint failed` (`app.py:700`).
3. **`SRS-GAP-01` (Trung bình):** SRS FR-15 cho phép bác sĩ ghi nhận tiêm phòng, nhưng `app.py:705` chỉ cho phép `CUSTOMER`.

## 7. Minh chứng thực tế
- **Luồng 2 ([docs/testing/evidence/pet-management/](../evidence/pet-management/)):**
  - Logs & Reports: [newman-report.html](../evidence/pet-management/newman-report.html), [newman-report.json](../evidence/pet-management/newman-report.json), [newman_cli_log.txt](../evidence/pet-management/newman_cli_log.txt), [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [pytest_e2e_log.txt](../evidence/pet-management/pytest_e2e_log.txt).
  - Ảnh chụp: [01-srs-review.png](../evidence/pet-management/01-srs-review.png), [02-test-cases.png](../evidence/pet-management/02-test-cases.png), [03-traceability-matrix.png](../evidence/pet-management/03-traceability-matrix.png), [04-postman-collection.png](../evidence/pet-management/04-postman-collection.png), [05-postman-environment.png](../evidence/pet-management/05-postman-environment.png), [06-postman-execution.png](../evidence/pet-management/06-postman-execution.png), [07-pytest-results.png](../evidence/pet-management/07-pytest-results.png), [08-e2e-results.png](../evidence/pet-management/08-e2e-results.png), [09-bug-reports.png](../evidence/pet-management/09-bug-reports.png), [10-newman-results.png](../evidence/pet-management/10-newman-results.png).
- **Jenkins ([docs/testing/evidence/jenkins/](../evidence/jenkins/)):**
  - Logs & JUnit XML: [jenkins-console-output.txt](../evidence/jenkins/jenkins-console-output.txt), [junit-baseline.xml](../evidence/jenkins/junit-baseline.xml), [junit-pet-management.xml](../evidence/jenkins/junit-pet-management.xml), [junit-e2e.xml](../evidence/jenkins/junit-e2e.xml), [junit-newman.xml](../evidence/jenkins/junit-newman.xml), [newman-ci-report.html](../evidence/jenkins/newman-ci-report.html).
  - Ảnh chụp: [jenkins-dashboard.png](../evidence/jenkins/jenkins-dashboard.png), [jenkins-build-history.png](../evidence/jenkins/jenkins-build-history.png), [jenkins-stage-view.png](../evidence/jenkins/jenkins-stage-view.png), [jenkins-build-result.png](../evidence/jenkins/jenkins-build-result.png), [jenkins-console-output.png](../evidence/jenkins/jenkins-console-output.png), [newman-result.png](../evidence/jenkins/newman-result.png).

## 8. Kết quả Jenkins Pipeline (`KCPM-Pet-Management`)
- **Build #2:** `Finished: UNSTABLE` (Duration: ~2m24s, commit `1abd490`).
  - `Declarative: Checkout SCM`: **SUCCESS**
  - `Check Environment`: **SUCCESS**
  - `Install Dependencies`: **SUCCESS**
  - `Pytest Baseline`: **SUCCESS** (31/31 PASSED)
  - `Pytest Pet Management`: **UNSTABLE** (17 PASSED, 1 FAILED — `BUG-PET-01`)
  - `Pytest E2E`: **UNSTABLE** (0 PASSED, 1 FAILED — `BUG-PET-02`)
  - `Newman API Tests`: **SUCCESS** (22/22 requests, 47/47 assertions PASSED)
  - `Declarative: Post Actions`: **SUCCESS** (JUnit & artifacts archived)

## 9. Hạn chế công nghệ
Xem chi tiết tại [`technology-limitations.md`](technology-limitations.md) và [`postman-extensions.md`](postman-extensions.md).

## 10. Kết luận
Toàn bộ phần kiểm chứng phần mềm **Luồng 2 – Quản lý thú cưng (Pet Management)** đã được thực hiện đầy đủ từ rà soát SRS, thiết kế 25 Test Case, lập RTM, kiểm thử Postman/Newman, tự động hóa Pytest & E2E, đến tích hợp và chạy thực tế trên Jenkins CI/CD kèm bộ ảnh minh chứng xác thực. Hai lỗi `BUG-PET-01`, `BUG-PET-02` và điểm lệch `SRS-GAP-01` đã được ghi nhận trung thực để nhóm Backend xử lý trước khi nghiệm thu.
