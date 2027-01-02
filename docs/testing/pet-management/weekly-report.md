# BÁO CÁO TUẦN (WEEKLY REPORT) – LUỒNG 1: TÀI KHOẢN VÀ PHÂN QUYỀN

> **Dự án:** KCPM – PetCare (Hệ thống quản lý trung tâm thú y)
> 
> **Thành viên:** HUỲNH NGUYỄN ANH KIỆT
> 
> **Vai trò:** Software Verification & Testing – Luồng 1 : TÀI KHOẢN VÀ PHÂN QUYỀN
> 
> **Ngày báo cáo:** 1/1/2027
---


# BÁO CÁO TUẦN (WEEKLY REPORT) – LUỒNG 2: PET MANAGEMENT

> **Dự án:** KCPM – PetCare (Hệ thống quản lý trung tâm thú y)  
> **Thành viên:** Dương Như Phong Sơn  
> **Vai trò:** Software Verification & Testing – Luồng 2: Quản lý thú cưng (Pet Management)  
> **Ngày báo cáo:** 26/12/2026

---

## 1. Tiến độ theo từng tuần

### Tuần 1 (12/12/2026 – Thứ Bảy): Thành lập nhóm & định hướng dự án
- **Công việc thực hiện:**
  - Thành lập nhóm thực hiện dự án KCPM – PetCare.
  - Trao đổi, thảo luận về ý tưởng, mục tiêu, phạm vi dự án và cách phối hợp giữa các thành viên.
  - Khởi tạo repository GitHub `FONGSOWN/KCPM` (commit `c55328e`, `c232fb5`).
- **Kết quả đạt được:**
  - Thống nhất định hướng, mục tiêu chung và phạm vi dự án.

### Tuần 2 (19/12/2026 – Thứ Bảy): Nhóm nghỉ
- **Công việc thực hiện:**
  - Nhóm nghỉ, không triển khai công việc mới.
- **Kết quả đạt được:**
  - Không phát sinh sản phẩm mới trong tuần này.

### Tuần 3 (26/12/2026 – Thứ Bảy): Phân chia luồng & triển khai kiểm chứng Luồng 2
- **Công việc đã thực hiện:**
  - Nhóm biểu quyết phân chia dự án thành 5 luồng chức năng;
  - HUỲNH NGUYỄN ANH KIỆT nhận phụ trách **Software Verification & Testing cho Luồng 1 - Tài khoản và phân quyền** (không phụ trách phát triển toàn bộ backend).
  -  Dương Như Phong Sơn nhận phụ trách **Software Verification & Testing cho Luồng 2 – Quản lý thú cưng (Pet Management)** (không phụ trách phát triển toàn bộ backend).
  - Đọc hiểu [SRS_PetCare.md](../../SRS_PetCare.md), [SAD_PetCare.md](../../SAD_PetCare.md), [WBS_PetCare.md](../../WBS_PetCare.md) và đối chiếu mã nguồn [app.py](../../../app.py) cùng các template liên quan ([pets.html](../../../templates/pets.html), [pet_form.html](../../../templates/pet_form.html), [vaccinations.html](../../../templates/vaccinations.html)).
  - Rà soát SRS và ghi nhận các điểm lệch thực tế ([SRS-review.md](SRS-review.md)), lập Requirement Traceability Matrix ([traceability-matrix.md](traceability-matrix.md)).
  - Thiết kế 25 Test Case (`TC-PET-01`..`TC-PET-24` và `TC-E2E-01`) tại [pet-management/test-cases.md](test-cases.md) và hoàn thiện bộ Test Case kèm kết quả thực tế tại [test-cases/pet-management.md](../test-cases/pet-management.md).
  - Cấu hình môi trường kiểm thử tách biệt bí mật ([test-plan.md](test-plan.md), [PetCare-Local.postman_environment.json](../../../postman/environments/PetCare-Local.postman_environment.json)).
  - Tạo và hoàn thiện Postman Collection ([PetCare-Pet-Management.postman_collection.json](../../../postman/collections/PetCare-Pet-Management.postman_collection.json), 22 requests, 47 assertions) và chạy thực tế bằng **Newman + HTMLExtra Reporter** trên server Flask thử nghiệm.
  - Viết và thực thi bộ kiểm thử tự động [tests/pet_management/test_pet_management.py](../../../tests/pet_management/test_pet_management.py) và [tests/e2e/test_pet_management_e2e.py](../../../tests/e2e/test_pet_management_e2e.py).
  - Ghi nhận đánh giá Postman Extensions ([postman-extensions.md](postman-extensions.md)) và giới hạn công nghệ ([technology-limitations.md](technology-limitations.md)).
  - Cấu hình và chạy thực tế **Jenkins 2.580.3 LTS** (`http://localhost:8080`) với job **`KCPM-Pet-Management`** kết nối GitHub `main` ([jenkins/Jenkinsfile](../../../jenkins/Jenkinsfile), [jenkins/run_newman_ci.py](../../../jenkins/run_newman_ci.py)).
  - Thu thập ảnh chụp màn hình và log thực tế vào [docs/testing/evidence/pet-management/](../evidence/pet-management/) và [docs/testing/evidence/jenkins/](../evidence/jenkins/), lập [báo cáo đóng góp cá nhân](../son-contribution.md) và [báo cáo tổng kết](final-report.md).

---

## 2. Kết quả đạt được (tính đến 26/12/2026)
- **Tổng hợp 25 Test Case Luồng 2:** **23 PASS**, **2 FAIL** (`TC-PET-09`, `TC-E2E-01`), **0 NOT RUN**, **0 BLOCKED**.
- **Pytest Baseline hệ thống:** **31/31 PASSED**.
- **Pytest Luồng 2 (`test_pet_management.py`):** **17 PASSED, 1 FAILED** (`TC-PET-09` phát hiện `BUG-PET-01`: backend chấp nhận `weight = -5`).
- **Pytest E2E (`test_pet_management_e2e.py`):** **0 PASSED, 1 FAILED** (`TC-E2E-01` phát hiện `BUG-PET-02`: xóa thú cưng đã có lịch hẹn gây lỗi `500 sqlite3.IntegrityError: FOREIGN KEY constraint failed`).
- **Đối chiếu SRS:** Phát hiện `SRS-GAP-01` (SRS FR-15 cho phép bác sĩ ghi nhận tiêm chủng nhưng route `/pets/<id>/vaccinations` chỉ cho phép `CUSTOMER`).
- **Newman (Postman Collection):** **22/22 requests, 47/47 assertions PASSED** (cả local và trong Jenkins Build #2).
- **Jenkins Build #2 (`KCPM-Pet-Management`):** Chạy trọn vẹn 8 stages (`Checkout`, `Check Environment`, `Install Dependencies`, `Pytest Baseline` **31/31**, `Pytest Pet Management` **17/18**, `Pytest E2E` **0/1**, `Newman API Tests` **22/22**, `Post Actions`), kết quả **`UNSTABLE`** do 2 lỗi thực tế `BUG-PET-01` và `BUG-PET-02`.

---

## 3. Kế hoạch tiếp theo (sau 26/12/2026)
- Báo cáo 2 lỗi phát hiện (`BUG-PET-01`, `BUG-PET-02`) và điểm lệch SRS (`SRS-GAP-01`) cho thành viên phụ trách backend để sửa và re-test trên Jenkins nhằm đưa Pipeline sang trạng thái `SUCCESS`.
- Phối hợp với các thành viên Luồng 1, 3, 4, 5 tổng hợp báo cáo kiểm thử toàn hệ thống.

---

## 4. Khó khăn và hướng giải quyết
- **Khó khăn 1:** PetCare dùng HTML Form + Session Cookie + CSRF thay vì REST JSON API. → **Giải pháp:** Dùng collection-level script tự động trích xuất `csrf_token` và `petId` từ HTML response.
- **Khó khăn 2:** Jenkins service chạy dưới `LocalSystem` không có User PATH của Python và `Start-Process` chạy Flask nền bị lỗi ở Build #1. → **Giải pháp:** Thêm biến `PYTHON_BIN` dự phòng trong [jenkins/Jenkinsfile](../../../jenkins/Jenkinsfile) và viết [jenkins/run_newman_ci.py](../../../jenkins/run_newman_ci.py) chạy Flask server in-process bằng `werkzeug.serving.make_server`; Build #2 đã chạy Newman **22/22 PASSED**.
- **Khó khăn 3:** `.venv` cục bộ gặp lỗi gói `pluggy` thiếu module `_caller`. → **Giải pháp:** Sử dụng Python 3.13.7 hệ thống (`pip install -r requirements.txt`).
