# BÁO CÁO KẾT QUẢ KIỂM THỬ (TEST REPORT) – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Thành viên:** Dương Như Phong Sơn (**Software Verification & Testing** – Luồng 2: Pet Management)  
> **Ngày cập nhật:** 26/12/2026 (Sau khi chạy Jenkins Build #2)  
> **Môi trường:** Windows 11, Python 3.13.7, Flask 3.1.3, SQLite, Node v22.20.0, Newman + HTMLExtra Reporter, Jenkins 2.580.3 LTS  
> **Bộ Test Case chi tiết:** [docs/testing/test-cases/pet-management.md](../test-cases/pet-management.md)

---

## 1. Tóm tắt kết quả thực thi

| Bộ kiểm thử | Tổng số | PASSED | FAILED | NOT RUN / BLOCKED | Ghi chú |
|---|---:|---:|---:|---:|---|
| **Pytest Baseline** (`tests/test_app.py`, `tests/test_doctor_portal.py`) | 31 | 31 | 0 | 0 | Đạt 100% cả local & Jenkins |
| **Pytest Luồng 2** (`tests/pet_management/test_pet_management.py`) | 18 | 17 | 1 | 0 | Fail tại `TC-PET-09` (`BUG-PET-01`) |
| **Pytest E2E** (`tests/e2e/test_pet_management_e2e.py`) | 1 | 0 | 1 | 0 | Fail ở bước 8 `TC-E2E-01` (`BUG-PET-02`) |
| **Newman (Postman Collection)** | 22 requests (47 assertions) | 22 (47/47) | 0 | 0 | Đạt 100% cả local & Jenkins Build #2 |
| **Jenkins Pipeline** (`KCPM-Pet-Management` Build #2) | 8 stages | 6 SUCCESS | 2 UNSTABLE | 0 | `Finished: UNSTABLE` do `BUG-PET-01` & `BUG-PET-02` |

---

## 2. Danh sách lỗi phát hiện (Defect Log)

| Mã lỗi | Test Case liên quan | Mức độ | Mô tả lỗi thực tế | Bằng chứng |
|---|---|---|---|---|
| **BUG-PET-01** | `TC-PET-09` | Trung bình | `POST /pets/new` (và `/pets/<id>/edit`) không kiểm tra giá trị `weight > 0`, chấp nhận cân nặng âm (`weight = -5`) và lưu thành công (`302 Found`). | [`pytest_pet_e2e_log.txt`](../evidence/pet-management/pytest_pet_e2e_log.txt), [`07-pytest-results.png`](../evidence/pet-management/07-pytest-results.png) |
| **BUG-PET-02** | `TC-E2E-01` | **Cao** | Khi thú cưng đã có lịch hẹn trong bảng `appointments`, thao tác `POST /pets/<id>/delete` gây lỗi **HTTP 500 `sqlite3.IntegrityError: FOREIGN KEY constraint failed`** tại `app.py:700`. | [`pytest_e2e_log.txt`](../evidence/pet-management/pytest_e2e_log.txt), [`08-e2e-results.png`](../evidence/pet-management/08-e2e-results.png) |
| **SRS-GAP-01** | `TC-PET-21` | Trung bình | SRS FR-15 ghi "Khách hàng xem và bác sĩ ghi nhận lịch sử tiêm vắc-xin", nhưng `/pets/<id>/vaccinations` chỉ cho phép `CUSTOMER` (`DOCTOR` nhận `403 Forbidden`). | [`SRS-review.md`](SRS-review.md), [`01-srs-review.png`](../evidence/pet-management/01-srs-review.png) |

---

## 3. Minh chứng thực thi lưu trữ

### 3.1 Minh chứng Luồng 2 ([docs/testing/evidence/pet-management/](../evidence/pet-management/))
- Logs & Reports: [newman-report.html](../evidence/pet-management/newman-report.html), [newman-report.json](../evidence/pet-management/newman-report.json), [newman_cli_log.txt](../evidence/pet-management/newman_cli_log.txt), [pytest_pet_e2e_log.txt](../evidence/pet-management/pytest_pet_e2e_log.txt), [pytest_e2e_log.txt](../evidence/pet-management/pytest_e2e_log.txt).
- Ảnh chụp thực tế: [01-srs-review.png](../evidence/pet-management/01-srs-review.png), [02-test-cases.png](../evidence/pet-management/02-test-cases.png), [03-traceability-matrix.png](../evidence/pet-management/03-traceability-matrix.png), [04-postman-collection.png](../evidence/pet-management/04-postman-collection.png), [05-postman-environment.png](../evidence/pet-management/05-postman-environment.png), [06-postman-execution.png](../evidence/pet-management/06-postman-execution.png), [07-pytest-results.png](../evidence/pet-management/07-pytest-results.png), [08-e2e-results.png](../evidence/pet-management/08-e2e-results.png), [09-bug-reports.png](../evidence/pet-management/09-bug-reports.png), [10-newman-results.png](../evidence/pet-management/10-newman-results.png).

### 3.2 Minh chứng Jenkins ([docs/testing/evidence/jenkins/](../evidence/jenkins/))
- Logs & JUnit XML: [jenkins-console-output.txt](../evidence/jenkins/jenkins-console-output.txt), [junit-baseline.xml](../evidence/jenkins/junit-baseline.xml), [junit-pet-management.xml](../evidence/jenkins/junit-pet-management.xml), [junit-e2e.xml](../evidence/jenkins/junit-e2e.xml), [junit-newman.xml](../evidence/jenkins/junit-newman.xml), [newman-ci-report.html](../evidence/jenkins/newman-ci-report.html).
- Ảnh chụp thực tế: [jenkins-dashboard.png](../evidence/jenkins/jenkins-dashboard.png), [jenkins-build-history.png](../evidence/jenkins/jenkins-build-history.png), [jenkins-stage-view.png](../evidence/jenkins/jenkins-stage-view.png), [jenkins-build-result.png](../evidence/jenkins/jenkins-build-result.png), [jenkins-console-output.png](../evidence/jenkins/jenkins-console-output.png), [newman-result.png](../evidence/jenkins/newman-result.png).
