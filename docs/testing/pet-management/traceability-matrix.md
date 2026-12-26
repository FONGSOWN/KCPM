# REQUIREMENT TRACEABILITY MATRIX (RTM) – LUỒNG 2: PET MANAGEMENT

> **Cập nhật lần cuối:** 2026-12-26 (Sau khi thực thi Pytest & Newman)

| SRS ID | Mô tả yêu cầu | Test Case ID | Tên Test Case | Phương thức / Công cụ | Test Result | Evidence |
|---|---|---|---|---|---|---|
| FR-11, FR-04 | Xem danh sách thú cưng khi chưa đăng nhập bị chặn | TC-PET-01 | Truy cập `/pets` khi chưa đăng nhập | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-11 | Xem danh sách thú cưng của khách hàng | TC-PET-02 | Xem danh sách `/pets` với tài khoản CUSTOMER | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-04, NFR-02 | Phân quyền RBAC cho role khác (ADMIN/DOCTOR/CASHIER) | TC-PET-03 | Role DOCTOR truy cập `/pets` bị từ chối 403 | Pytest | **PASS** | `pytest_pet_e2e_log.txt` |
| FR-10 | Hiển thị form thêm thú cưng & lấy CSRF token | TC-PET-04 | GET `/pets/new` trả về 200 và có `csrf_token` | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-10 | Thêm thú cưng hợp lệ (đầy đủ trường) | TC-PET-05 | POST `/pets/new` dữ liệu hợp lệ | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-10 | Thêm thú cưng chỉ với trường bắt buộc (`name`, `species`) | TC-PET-06 | POST `/pets/new` tối thiểu trường bắt buộc | Pytest | **PASS** | `pytest_pet_e2e_log.txt` |
| FR-10 | Validation thiếu trường bắt buộc (`name` hoặc `species`) | TC-PET-07 | POST `/pets/new` thiếu `name` và `species` | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-10 | Boundary Value: độ dài tối đa `name` (>100 ký tự) | TC-PET-08 | POST `/pets/new` với `name` 150 ký tự (cắt còn 100) | Pytest | **PASS** | `pytest_pet_e2e_log.txt` |
| FR-10 | Boundary Value: `weight` âm hoặc không hợp lệ | TC-PET-09 | POST `/pets/new` với `weight = -5` | Pytest | **FAIL** *(BUG-PET-01)* | `pytest_pet_e2e_log.txt` |
| FR-05, NFR-01 | Chống CSRF khi tạo thú cưng | TC-PET-10 | POST `/pets/new` với `csrf_token` sai/thiếu | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-14, NFR-03 | Upload ảnh thú cưng hợp lệ (PNG/JPG) | TC-PET-11 | POST `/pets/new` đính kèm file `.png` hợp lệ | Pytest | **PASS** | `pytest_pet_e2e_log.txt` |
| FR-14, NFR-03 | Từ chối upload file sai định dạng (`.exe`, `.txt`) | TC-PET-12 | POST `/pets/new` đính kèm file `.exe` | Pytest | **PASS** | `pytest_pet_e2e_log.txt` |
| FR-14, NFR-03 | Từ chối upload file vượt quá 5 MB | TC-PET-13 | POST `/pets/new` đính kèm file > 5 MB (413) | Pytest | **PASS** | `pytest_pet_e2e_log.txt` |
| FR-12 | Hiển thị form chỉnh sửa thú cưng | TC-PET-14 | GET `/pets/<id>/edit` trả về 200 | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-12 | Chỉnh sửa thú cưng hợp lệ | TC-PET-15 | POST `/pets/<id>/edit` cập nhật thông tin | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-12 | Chỉnh sửa thú cưng thiếu `name` | TC-PET-16 | POST `/pets/<id>/edit` với `name` rỗng | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-12, NFR-02 | Chỉnh sửa thú cưng không tồn tại hoặc của người khác (IDOR) | TC-PET-17 | GET `/pets/<other_id>/edit` và `/pets/999999/edit` | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-15 | Xem sổ tiêm phòng của thú cưng | TC-PET-18 | GET `/pets/<id>/vaccinations` trả về 200 | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-15 | Thêm mũi tiêm phòng hợp lệ | TC-PET-19 | POST `/pets/<id>/vaccinations` dữ liệu hợp lệ | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-15 | Thêm mũi tiêm thiếu trường bắt buộc | TC-PET-20 | POST `/pets/<id>/vaccinations` thiếu `vaccine_name` | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-15, FR-04 | Kiểm tra phân quyền tiêm phòng (DOCTOR vs CUSTOMER) | TC-PET-21 | Role DOCTOR truy cập `/pets/<id>/vaccinations` (403) | Pytest | **PASS** *(Ghi nhận lệch SRS)* | `pytest_pet_e2e_log.txt` |
| FR-13, FR-05 | Xóa thú cưng với CSRF token sai | TC-PET-22 | POST `/pets/<id>/delete` với `csrf_token` sai | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-13 | Xóa thú cưng không tồn tại / của người khác | TC-PET-23 | POST `/pets/999999/delete` hoặc pet của customer khác | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-13 | Xóa thú cưng hợp lệ (và cascade vaccinations) | TC-PET-24 | POST `/pets/<id>/delete` thành công | Pytest & Newman | **PASS** | `pytest_pet_e2e_log.txt`, `newman-report.html` |
| FR-10..15, FR-20 | Luồng End-to-End Customer Pet Management + Booking | TC-E2E-01 | Đăng nhập → Thêm → Sửa → Tiêm → Đặt lịch → Xóa pet | Pytest E2E | **FAIL** *(BUG-PET-02)* | `pytest_e2e_log.txt` |
