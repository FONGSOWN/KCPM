# BÁO CÁO KẾT QUẢ KIỂM THỬ (TEST REPORT) – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Ngày thực thi:** 2026-12-26  
> **Môi trường:** Windows 11, Python 3.13.7, Flask 3.1.3, SQLite, Node v22.20.0, Newman + HTMLExtra Reporter

---

## 1. Tóm tắt kết quả thực thi

| Bộ kiểm thử | Tổng số | PASSED | FAILED | NOT RUN / BLOCKED | Ghi chú |
|---|---:|---:|---:|---:|---|
| **Pytest Baseline** (`tests/test_app.py`, `tests/test_doctor_portal.py`) | 31 | 31 | 0 | 0 | Bộ test nền tảng có sẵn |
| **Pytest Luồng 2** (`tests/pet_management/test_pet_management.py`) | 18 | 17 | 1 | 0 | Fail tại `TC-PET-09` (`BUG-PET-01`) |
| **Pytest E2E** (`tests/e2e/test_pet_management_e2e.py`) | 1 | 0 | 1 | 0 | Fail ở bước 8 `TC-E2E-01` (`BUG-PET-02`) |
| **Newman (Postman Collection)** | 22 requests (47 assertions) | 22 (47/47) | 0 | 0 | Chạy trên Flask server thật `127.0.0.1:5055` |
| **Jenkins Pipeline** (`jenkins/Jenkinsfile`) | 1 | 0 | 0 | 1 (BLOCKED) | Jenkins chưa cài trên máy hiện tại |

---

## 2. Danh sách lỗi phát hiện (Defect Log)

| Mã lỗi | Test Case liên quan | Mức độ | Mô tả lỗi thực tế | Bằng chứng |
|---|---|---|---|---|
| **BUG-PET-01** | `TC-PET-09` | Trung bình | `POST /pets/new` (và `/pets/<id>/edit`) không kiểm tra giá trị `weight > 0`, chấp nhận cân nặng âm (`weight = -5`) và lưu thành công (`302 Found`). | `docs/testing/evidence/pet-management/pytest_pet_e2e_log.txt` |
| **BUG-PET-02** | `TC-E2E-01` | **Cao** | Khi thú cưng đã có lịch hẹn trong bảng `appointments`, thao tác `POST /pets/<id>/delete` gây lỗi **HTTP 500 `sqlite3.IntegrityError: FOREIGN KEY constraint failed`** tại `app.py:700` do khóa ngoại `appointments.pet_id` không có `ON DELETE SET NULL` hoặc `ON DELETE CASCADE` hiệu lực. | `docs/testing/evidence/pet-management/pytest_e2e_log.txt` |
| **SRS-GAP-01** | `TC-PET-21` | Trung bình | SRS FR-15 ghi "Khách hàng xem và bác sĩ ghi nhận lịch sử tiêm vắc-xin", nhưng `/pets/<id>/vaccinations` chỉ cho phép `CUSTOMER` (`DOCTOR` nhận `403 Forbidden`). | `docs/testing/pet-management/SRS-review.md` |

---

## 3. Minh chứng thực thi lưu trữ

- `docs/testing/evidence/pet-management/pytest_pet_e2e_log.txt` — Log chạy `pytest tests/pet_management/ tests/e2e/ -v`
- `docs/testing/evidence/pet-management/pytest_e2e_log.txt` & `pytest_e2e_log.txt` — Chi tiết lỗi `BUG-PET-01` và `BUG-PET-02`
- `docs/testing/evidence/pet-management/newman_cli_log.txt` — Log CLI chạy Newman (22/22 requests, 47/47 assertions PASSED)
- `docs/testing/evidence/pet-management/newman-report.html` — Báo cáo HTML chi tiết từng request/response/assertion của Newman
- `docs/testing/evidence/pet-management/newman-report.json` — Dữ liệu JSON kết quả chạy Newman
