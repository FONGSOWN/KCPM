# BÁO CÁO TUẦN (WEEKLY REPORT) – LUỒNG 2: PET MANAGEMENT

> **Dự án:** PetCare – Hệ thống quản lý trung tâm thú y  
> **Phạm vi phụ trách:** Luồng 2 – Quản lý thú cưng (Pet Management)  
> **Ngày báo cáo:** 26/12/2026

---

## 1. Tuần trước đã thực hiện gì?
- Khởi tạo nhánh `main`, đọc hiểu [SRS_PetCare.md](../../SRS_PetCare.md), [SAD_PetCare.md](../../SAD_PetCare.md), [WBS_PetCare.md](../../WBS_PetCare.md) và mã nguồn [app.py](../../../app.py).
- Tạo khung Postman Collection ban đầu ([postman/collections/PetCare - Pet Management Testing/](<../../../postman/collections/PetCare - Pet Management Testing/>), commit `1c43880`).

## 2. Tuần này thực hiện gì?
- Rà soát chi tiết SRS đối chiếu với mã nguồn thực tế ([SRS-review.md](SRS-review.md)), lập Requirement Traceability Matrix ([traceability-matrix.md](traceability-matrix.md)).
- Thiết kế đầy đủ 25 Test Case (`TC-PET-01`..`TC-PET-24` và `TC-E2E-01`) bao gồm Positive, Negative, BVA, EP, Upload, RBAC, IDOR, CSRF và E2E.
- Cấu hình môi trường kiểm thử tách biệt bí mật ([test-plan.md](test-plan.md), [PetCare-Local.postman_environment.json](../../../postman/environments/PetCare-Local.postman_environment.json)).
- Hoàn thiện Postman Collection ([PetCare-Pet-Management.postman_collection.json](../../../postman/collections/PetCare-Pet-Management.postman_collection.json), 22 requests, 47 assertions) và chạy thực tế bằng **Newman + HTMLExtra Reporter** trên server Flask thử nghiệm.
- Viết và thực thi bộ kiểm thử tự động [tests/pet_management/test_pet_management.py](../../../tests/pet_management/test_pet_management.py) và [tests/e2e/test_pet_management_e2e.py](../../../tests/e2e/test_pet_management_e2e.py).
- Nghiên cứu Postman Extensions ([postman-extensions.md](postman-extensions.md)), giới hạn công nghệ ([technology-limitations.md](technology-limitations.md)).
- Cấu hình và chạy thực tế **Jenkins 2.580.3 LTS** (`http://localhost:8080`) với job **`KCPM-Pet-Management`** kết nối GitHub `main` ([jenkins/Jenkinsfile](../../../jenkins/Jenkinsfile), [jenkins/run_newman_ci.py](../../../jenkins/run_newman_ci.py)).
- Thu thập đầy đủ ảnh chụp màn hình và log thực tế vào [docs/testing/evidence/pet-management/](../evidence/pet-management/) và [docs/testing/evidence/jenkins/](../evidence/jenkins/), lập [báo cáo đóng góp cá nhân](../son-contribution.md).

## 3. Kết quả đạt được là gì?
- **Baseline Pytest hệ thống:** 31/31 PASSED.
- **Pytest Luồng 2 (`test_pet_management.py`):** 17 PASSED, 1 FAILED (`TC-PET-09` phát hiện `BUG-PET-01`: backend chấp nhận `weight = -5`).
- **Pytest E2E (`test_pet_management_e2e.py`):** 0 PASSED, 1 FAILED (`TC-E2E-01` phát hiện `BUG-PET-02`: xóa thú cưng đã có lịch hẹn gây lỗi `500 sqlite3.IntegrityError: FOREIGN KEY constraint failed`).
- **Newman (Postman Collection):** 22/22 requests, 47/47 assertions PASSED (cả local và trong Jenkins Build #2).
- **Jenkins Build #2 (`KCPM-Pet-Management`):** Chạy trọn vẹn 8 stages (`Checkout`, `Check Environment`, `Install Dependencies`, `Pytest Baseline` **31/31**, `Pytest Pet Management` **17/18**, `Pytest E2E` **0/1**, `Newman API Tests` **22/22**, `Post Actions`), kết quả **`UNSTABLE`** do 2 lỗi thực tế `BUG-PET-01` và `BUG-PET-02`.

## 4. Thành viên đã làm gì?
- Phụ trách toàn bộ phần kiểm thử Luồng 2 (Pet Management): tài liệu phân tích SRS/RTM/Test Case, bộ test Pytest + E2E, Postman Collection + Newman, Jenkins CI/CD thực tế, bộ ảnh minh chứng và báo cáo cá nhân `son-contribution.md
`. Không chỉnh sửa code hay tài liệu luồng của các thành viên khác.

## 5. Công việc tuần tới?
- Báo cáo 2 lỗi phát hiện (`BUG-PET-01`, `BUG-PET-02`) và điểm lệch SRS (`SRS-GAP-01`) cho thành viên phụ trách backend để sửa và re-test trên Jenkins để Pipeline chuyển sang `SUCCESS`.
- Phối hợp với các thành viên Luồng 1, 3, 4, 5 tổng hợp báo cáo kiểm thử toàn hệ thống.

## 6. Khó khăn và hướng giải quyết?
- **Khó khăn 1:** PetCare dùng HTML Form + Session Cookie + CSRF thay vì REST JSON API. → **Giải pháp:** Dùng collection-level script tự động trích xuất `csrf_token` và `petId` từ HTML response.
- **Khó khăn 2:** Jenkins service chạy dưới `LocalSystem` không có User PATH của Python và `Start-Process` chạy Flask nền bị lỗi ở Build #1. → **Giải pháp:** Thêm biến `PYTHON_BIN` dự phòng trong `Jenkinsfile` và viết `jenkins/run_newman_ci.py` chạy Flask server in-process bằng `werkzeug.serving.make_server`; Build #2 đã chạy Newman **22/22 PASSED**.
- **Khó khăn 3:** `.venv` có lỗi gói `pluggy` thiếu module `_caller`. → **Giải pháp:** Sử dụng Python 3.13.7 hệ thống (`pip install -r requirements.txt`).
