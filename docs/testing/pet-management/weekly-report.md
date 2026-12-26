# BÁO CÁO TUẦN (WEEKLY REPORT) – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Phạm vi phụ trách:** Luồng 2 – Quản lý thú cưng (Pet Management)  
> **Ngày báo cáo:** 26/12/2026

---

## 1. Tuần trước đã thực hiện gì?
- Khởi tạo nhánh `main`, đọc hiểu `SRS_PetCare.md`, `SAD_PetCare.md`, `WBS_PetCare.md` và mã nguồn `app.py`.
- Tạo khung Postman Collection ban đầu (`postman/collections/PetCare - Pet Management Testing/`, commit `1c43880`).

## 2. Tuần này thực hiện gì?
- Rà soát chi tiết SRS đối chiếu với mã nguồn thực tế (`SRS-review.md`), lập Requirement Traceability Matrix (`traceability-matrix.md`).
- Thiết kế đầy đủ 25 Test Case (`TC-PET-01`..`TC-PET-24` và `TC-E2E-01`) bao gồm Positive, Negative, BVA, EP, Upload, RBAC, IDOR, CSRF và E2E.
- Cấu hình môi trường kiểm thử tách biệt bí mật (`test-plan.md`, `PetCare-Local.postman_environment.json`).
- Hoàn thiện Postman Collection (`PetCare-Pet-Management.postman_collection.json`, 22 requests, 47 assertions) và chạy thực tế bằng **Newman + HTMLExtra Reporter** trên server Flask thử nghiệm.
- Viết và thực thi bộ kiểm thử tự động `tests/pet_management/test_pet_management.py` và `tests/e2e/test_pet_management_e2e.py`.
- Nghiên cứu Postman Extensions (`postman-extensions.md`), giới hạn công nghệ (`technology-limitations.md`), thiết lập `jenkins/Jenkinsfile` và hướng dẫn Jenkins trên Windows (`jenkins/README.md`).

## 3. Kết quả đạt được là gì?
- **Baseline Pytest hiện có:** 31/31 PASSED.
- **Pytest Luồng 2 (`test_pet_management.py`):** 17/18 PASSED, 1 FAILED (`TC-PET-09` phát hiện `BUG-PET-01`: backend chấp nhận `weight = -5`).
- **Pytest E2E (`test_pet_management_e2e.py`):** 0/1 PASSED, 1 FAILED (`TC-E2E-01` phát hiện `BUG-PET-02`: xóa thú cưng đã có lịch hẹn gây lỗi `500 sqlite3.IntegrityError: FOREIGN KEY constraint failed`).
- **Newman (Postman Collection):** 22/22 requests, 47/47 assertions PASSED (xuất `newman-report.html`, `newman-report.json`, `newman_cli_log.txt`).
- **Jenkins:** Đã tạo `jenkins/Jenkinsfile` và `jenkins/README.md` (chưa chạy thực tế do máy hiện tại chưa cài Jenkins).

## 4. Thành viên đã làm gì?
- Phụ trách toàn bộ phần kiểm thử Luồng 2 (Pet Management): tài liệu phân tích SRS/RTM/Test Case, bộ test Pytest + E2E, Postman Collection + Newman, nghiên cứu công nghệ, cấu hình Jenkins và tổng hợp minh chứng. Không chỉnh sửa code hay tài liệu luồng của các thành viên khác.

## 5. Công việc tuần tới?
- Báo cáo 2 lỗi phát hiện (`BUG-PET-01`, `BUG-PET-02`) và các điểm lệch SRS (FR-15 quyền Doctor tiêm phòng) cho thành viên phụ trách backend để sửa và re-test.
- Cài đặt Jenkins trên Windows theo `jenkins/README.md` và chạy thử pipeline thực tế.
- Phối hợp với các thành viên Luồng 1, 3, 4, 5 tổng hợp báo cáo kiểm thử toàn hệ thống.

## 6. Khó khăn và hướng giải quyết?
- **Khó khăn 1:** PetCare dùng HTML Form + Session Cookie + CSRF thay vì REST JSON API, khiến Postman không assert JSON được. → **Giải pháp:** Dùng collection-level script tự động trích xuất `csrf_token` và `petId` từ HTML response.
- **Khó khăn 2:** Biến môi trường rỗng (`petId: ""`) ghi đè Collection Variable trong Newman. → **Giải pháp:** Chỉ giữ `petId` và `vaccPetId` ở cấp Collection Variable.
- **Khó khăn 3:** `.venv` có lỗi cài đặt gói `pluggy` thiếu module `_caller`, và Jenkins chưa cài trên máy. → **Giải pháp:** Chạy `pytest` bằng Python 3.13 hệ thống và ghi nhận trung thực trạng thái Jenkins là `NOT RUN / BLOCKED`.
