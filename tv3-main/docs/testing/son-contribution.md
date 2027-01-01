# BÁO CÁO ĐÓNG GÓP CÁ NHÂN (MY CONTRIBUTION) – LUỒNG 2: PET MANAGEMENT

---

## 1. Thông tin chung

- **Thành viên:** Dương Như Phong Sơn
- **Ngày báo cáo:** 26/12/2026
- **Tên dự án:** KCPM – PetCare (Hệ thống quản lý trung tâm thú y).
- **Repository:** `https://github.com/FONGSOWN/KCPM.git` (Branch: `main`).
- **Vai trò:** Software Verification & Testing (QA & Test Automation Engineer) – Phụ trách kiểm chứng phần mềm **Luồng 2 – Quản lý thú cưng (Pet Management)** (không phụ trách phát triển toàn bộ backend).
- **Phạm vi công việc:**
  - Các route thuộc Luồng 2 trong `app.py`: `/pets`, `/pets/new`, `/pets/<int:pet_id>/edit`, `/pets/<int:pet_id>/delete`, `/pets/<int:pet_id>/vaccinations`.
  - Tương tác xác thực & đặt lịch liên quan: `/login`, `/dat-lich`.
  - Không can thiệp vào luồng công việc và tài liệu của 4 thành viên còn lại (Luồng 1, 3, 4, 5).
- **Tiến độ theo tuần:**
  - **Tuần 1 (12/12/2026 – Thứ Bảy):** Thành lập nhóm, thảo luận ý tưởng, mục tiêu, phạm vi dự án và cách phối hợp.
  - **Tuần 2 (19/12/2026 – Thứ Bảy):** Nhóm nghỉ, không triển khai công việc mới.
  - **Tuần 3 (26/12/2026 – Thứ Bảy):** Nhóm biểu quyết chia 5 luồng; Sơn nhận phụ trách Luồng 2 – Pet Management, rà soát SRS, thiết kế 25 Test Case, lập RTM, chạy Postman/Newman, Pytest + E2E và Jenkins CI/CD.
- **Công cụ sử dụng:**
  - **Ngôn ngữ & Framework:** Python 3.13.7, Flask 3.1.3, SQLite 3.
  - **Kiểm thử tự động:** `pytest 8.4.2`, SQLite in-memory/temp DB.
  - **Kiểm thử HTTP / API:** Postman Collection v2.1, Newman, `newman-reporter-htmlextra` (Node.js v22.20.0).
  - **CI/CD:** Jenkins 2.580.3 LTS (Java 21.0.8), Pipeline `KCPM-Pet-Management`.
  - **Quản lý mã nguồn:** Git 2.51.0 & GitHub.

---

## 2. Công việc đã thực hiện

### Công việc 1 – Rà soát SRS
- Đọc và phân tích toàn bộ [docs/SRS_PetCare.md](../SRS_PetCare.md), [docs/SAD_PetCare.md](../SAD_PetCare.md), [docs/WBS_PetCare.md](../WBS_PetCare.md) cùng mã nguồn [app.py](../../app.py) và các template ([pets.html](../../templates/pets.html), [pet_form.html](../../templates/pet_form.html), [vaccinations.html](../../templates/vaccinations.html)).
- Xác định toàn bộ yêu cầu chức năng (`FR-10` đến `FR-15`, `FR-04`, `FR-05`, `FR-20`) và phi chức năng (`NFR-01` đến `NFR-04`) thuộc Luồng 2.
- Đối chiếu từng yêu cầu với code thực tế, ghi nhận 6 điểm khác biệt (đặc biệt là `SRS-GAP-01` về quyền ghi nhận tiêm phòng của Bác sĩ) trong [`SRS-review.md`](pet-management/SRS-review.md).

### Công việc 2 – Thiết kế Test Case
- Thiết kế **25 Test Case** (`TC-PET-01` đến `TC-PET-24` và `TC-E2E-01`) trong [`test-cases.md`](pet-management/test-cases.md) và hoàn thiện bản kèm kết quả thực tế tại [`pet-management.md`](test-cases/pet-management.md).
- Bao phủ đầy đủ các kỹ thuật: Positive Testing, Negative Testing, Boundary Value Analysis (`name > 100 ký tự`, `weight = -5`, file `> 5 MB`), Equivalence Partitioning, Validation Testing, Authentication, RBAC, IDOR và CSRF Security Testing.
- Mỗi Test Case ghi rõ: ID, Requirement ID, Tên, Preconditions, Test Data, Test Steps, Expected Result, Actual Result, Status và Evidence.

### Công việc 3 – Traceability Matrix (RTM)
- Xây dựng ma trận truy xuất nguồn gốc [`traceability-matrix.md`](pet-management/traceability-matrix.md) liên kết `SRS ID → Test Case ID → Test Result → Evidence`.
- Cập nhật trạng thái thực tế sau khi chạy Pytest, E2E, Newman và Jenkins.

### Công việc 4 – Postman
- Thiết lập môi trường kiểm thử tách biệt bí mật ([`test-plan.md`](pet-management/test-plan.md), [`PetCare-Local.postman_environment.json`](../../postman/environments/PetCare-Local.postman_environment.json)).
- Hoàn thiện Collection [`PetCare-Pet-Management.postman_collection.json`](../../postman/collections/PetCare-Pet-Management.postman_collection.json) (và bộ file YAML tương ứng) gồm 6 nhóm (`00 - Setup` đến `05 - Vaccinations`), **22 requests** và **47 JavaScript assertions**.
- Xử lý đặc thù server-rendered HTML của Flask: giữ session cookie tự động, trích xuất `csrf_token` và `petId`/`vaccPetId` động từ HTML response.

### Công việc 5 – Pytest và E2E
- Chạy bộ kiểm thử nền tảng có sẵn ([tests/test_app.py](../../tests/test_app.py), [tests/test_doctor_portal.py](../../tests/test_doctor_portal.py)): **31/31 PASSED**.
- Viết và thực thi bộ kiểm thử chuyên sâu cho Luồng 2 [`test_pet_management.py`](../../tests/pet_management/test_pet_management.py): **17 PASSED, 1 FAILED** (`TC-PET-09`).
- Viết và thực thi kịch bản End-to-End [`test_pet_management_e2e.py`](../../tests/e2e/test_pet_management_e2e.py): kiểm tra chuỗi Đăng nhập → Xem → Thêm → Sửa → Tiêm phòng → Đặt lịch → Xóa thú cưng; phát hiện lỗi `BUG-PET-02` ở bước xóa thú cưng đã có lịch hẹn.

### Công việc 6 – Newman
- Thực thi Postman Collection bằng **Newman + Newman HTMLExtra Reporter** trên server Flask thử nghiệm (`127.0.0.1:5055` với dữ liệu seed từ [seed_demo.py](../../seed_demo.py)).
- Kết quả: **22/22 requests, 47/47 assertions PASSED** trong 2.1s–2.5s; xuất báo cáo HTML, JSON và CLI log.

### Công việc 7 – Jenkins
- Kiểm tra dịch vụ Jenkins 2.580.3 LTS (`http://localhost:8080`), Java 21, Git, Python 3.13 và Node.js.
- Cập nhật [`jenkins/Jenkinsfile`](../../jenkins/Jenkinsfile) tương thích Windows PowerShell & dịch vụ `LocalSystem`; viết [`jenkins/run_newman_ci.py`](../../jenkins/run_newman_ci.py) để khởi chạy Flask test server in-process cho stage Newman.
- Tạo và cấu hình Pipeline Job **`KCPM-Pet-Management`** kết nối GitHub `https://github.com/FONGSOWN/KCPM.git` (nhánh `main`, script `jenkins/Jenkinsfile`).
- Chạy thực tế **Build #1** và **Build #2** trên Jenkins:
  - Build #2 hoàn thành tất cả các stage (Checkout, Check Environment, Install Dependencies, Pytest Baseline **31/31 PASSED**, Pytest Pet Management **17/18**, Pytest E2E **0/1**, Newman API Tests **22/22 requests, 47/47 assertions PASSED**, Post Actions archive JUnit XML & HTML report).
  - Trạng thái Build #2: **`UNSTABLE`** (phản ánh trung thực 2 lỗi thực tế `BUG-PET-01` và `BUG-PET-02` của ứng dụng).

---

## 3. Lỗi đã phát hiện

### 1) BUG-PET-01 – Hệ thống chấp nhận cân nặng thú cưng âm
- **Mô tả:** Hàm `pet_form()` trong `app.py` không kiểm tra giá trị `weight > 0` khi tạo mới hoặc chỉnh sửa thú cưng.
- **Điều kiện xảy ra:** Khách hàng đã đăng nhập gửi `POST /pets/new` với `weight = -5`.
- **Kết quả thực tế:** Server trả về `302 Found` redirect về `/pets` và lưu `weight = -5.0` vào bảng `pets`.
- **Kết quả mong đợi:** Server từ chối lưu (`200 OK` render lại form kèm thông báo lỗi validation cân nặng phải lớn hơn 0).
- **Mức độ ảnh hưởng:** Trung bình (sai lệch dữ liệu y tế thú cưng).
- **Test Case liên quan:** `TC-PET-09`.
- **Minh chứng:** [`09-bug-reports.png`](evidence/pet-management/09-bug-reports.png), [`pytest_pet_e2e_log.txt`](evidence/pet-management/pytest_pet_e2e_log.txt).

### 2) BUG-PET-02 – Xóa thú cưng đã có lịch hẹn gây lỗi 500 `sqlite3.IntegrityError`
- **Mô tả:** Khi thú cưng đã có bản ghi liên kết trong bảng `appointments`, thao tác xóa thú cưng gây lỗi khóa ngoại ở tầng SQLite.
- **Điều kiện xảy ra:** Khách hàng đặt lịch khám cho thú cưng `pet_id`, sau đó gửi `POST /pets/<pet_id>/delete` với `csrf_token` hợp lệ.
- **Kết quả thực tế:** Ứng dụng ném ngoại lệ `sqlite3.IntegrityError: FOREIGN KEY constraint failed` tại `app.py:700` (HTTP 500).
- **Kết quả mong đợi:** Hệ thống xử lý an toàn (cập nhật `appointments.pet_id = NULL` theo thiết kế giữ lịch sử, hoặc hiển thị thông báo không thể xóa khi đang có lịch hẹn).
- **Mức độ ảnh hưởng:** **Cao** (crash trang web với lỗi 500 khi người dùng xóa thú cưng từng đi khám).
- **Test Case liên quan:** `TC-E2E-01`.
- **Minh chứng:** [`08-e2e-results.png`](evidence/pet-management/08-e2e-results.png), [`pytest_e2e_log.txt`](evidence/pet-management/pytest_e2e_log.txt).

### 3) SRS-GAP-01 – Phân quyền ghi nhận tiêm phòng chưa khớp SRS FR-15
- **Mô tả:** SRS FR-15 quy định *"Khách hàng xem và bác sĩ ghi nhận lịch sử tiêm vắc-xin"*, nhưng `app.py` gắn `@role_required("CUSTOMER")` cho `/pets/<int:pet_id>/vaccinations`.
- **Điều kiện xảy ra:** Tài khoản `DOCTOR` truy cập `GET/POST /pets/<pet_id>/vaccinations`.
- **Kết quả thực tế:** Trả về `403 Forbidden`. Bác sĩ chỉ xem được lịch sử tiêm ở chế độ chỉ đọc tại `/doctor/pet-history/<pet_id>`.
- **Kết quả mong đợi:** Cần thống nhất giữa SRS và code: bổ sung quyền cho Bác sĩ hoặc cập nhật lại SRS FR-15.
- **Mức độ ảnh hưởng:** Trung bình (sai lệch yêu cầu đặc tả).
- **Test Case liên quan:** `TC-PET-21`.
- **Minh chứng:** [`01-srs-review.png`](evidence/pet-management/01-srs-review.png), [`SRS-review.md`](pet-management/SRS-review.md).

---

## 4. Kết quả cuối cùng (Số liệu thực tế)

- **Bộ 25 Test Case Luồng 2:** **23 PASS**, **2 FAIL** (`TC-PET-09`, `TC-E2E-01`), **0 NOT RUN**, **0 BLOCKED**.
- **Pytest Baseline (hệ thống):** **31/31 PASSED**.
- **Pytest Luồng 2 (`test_pet_management.py`):** **17 PASSED, 1 FAILED**.
- **Pytest E2E (`test_pet_management_e2e.py`):** **0 PASSED, 1 FAILED**.
- **Newman (Postman Collection):** **22/22 requests, 47/47 assertions PASSED**.
- **Jenkins Pipeline (`KCPM-Pet-Management` Build #2):** **UNSTABLE** (Checkout, Environment, Dependencies, Pytest Baseline và Newman đều **SUCCESS**; Pytest Pet Management và Pytest E2E báo **UNSTABLE** do `BUG-PET-01` và `BUG-PET-02`).

---

## 5. Đóng góp cá nhân

| STT | Công việc | Công cụ | Kết quả | Minh chứng |
|---|---|---|---|---|
| 1 | Rà soát SRS & đối chiếu source | Markdown, VS Code | Hoàn thành, ghi nhận 6 điểm lệch (`SRS-GAP-01`) | [`SRS-review.md`](pet-management/SRS-review.md), [`01-srs-review.png`](evidence/pet-management/01-srs-review.png) |
| 2 | Thiết kế 25 Test Case | Markdown | 25 Test Case đầy đủ kỹ thuật kiểm thử | [`pet-management.md`](test-cases/pet-management.md), [`test-cases.md`](pet-management/test-cases.md), [`02-test-cases.png`](evidence/pet-management/02-test-cases.png) |
| 3 | Lập Traceability Matrix (RTM) | Markdown | 100% yêu cầu Luồng 2 được ánh xạ và cập nhật | [`traceability-matrix.md`](pet-management/traceability-matrix.md), [`03-traceability-matrix.png`](evidence/pet-management/03-traceability-matrix.png) |
| 4 | Xây dựng Postman Collection & Env | Postman v2.1 | 22 requests, 47 assertions, tách biến mật khẩu | [`PetCare-Pet-Management.postman_collection.json`](../../postman/collections/PetCare-Pet-Management.postman_collection.json), [`04-postman-collection.png`](evidence/pet-management/04-postman-collection.png) |
| 5 | Viết & chạy Pytest + E2E | Pytest 8.4.2 | Baseline 31/31; Luồng 2: 17/18; E2E: 0/1 (phát hiện 2 bug) | [`test_pet_management.py`](../../tests/pet_management/test_pet_management.py), [`07-pytest-results.png`](evidence/pet-management/07-pytest-results.png), [`08-e2e-results.png`](evidence/pet-management/08-e2e-results.png) |
| 6 | Chạy Newman & xuất báo cáo | Newman, HTMLExtra | 22/22 requests, 47/47 assertions PASSED | [`newman-report.html`](evidence/pet-management/newman-report.html), [`10-newman-results.png`](evidence/pet-management/10-newman-results.png) |
| 7 | Thiết lập & chạy Jenkins CI | Jenkins 2.580.3 LTS | Build #2 chạy đủ 8 stages (`UNSTABLE` do 2 bug app) | [`Jenkinsfile`](../../jenkins/Jenkinsfile), [`jenkins-console-output.txt`](evidence/jenkins/jenkins-console-output.txt), [`jenkins-stage-view.png`](evidence/jenkins/jenkins-stage-view.png) |

---

## 6. Những nội dung chưa hoàn thành / Chờ phối hợp

- **Chờ sửa lỗi từ nhóm Backend:** `BUG-PET-01` (validate `weight > 0`), `BUG-PET-02` (xử lý khóa ngoại khi xóa thú cưng có lịch hẹn) và thống nhất `SRS-GAP-01` (quyền tiêm phòng FR-15). Sau khi backend sửa, cần chạy lại Jenkins Build để xác nhận Pipeline chuyển sang `SUCCESS`.
- **Kiểm thử giao diện trực quan trên nhiều trình duyệt (Cross-browser UI):** Mới kiểm thử chức năng qua HTTP/Pytest/Newman; chưa kiểm thử responsive trên thiết bị di động thật.
