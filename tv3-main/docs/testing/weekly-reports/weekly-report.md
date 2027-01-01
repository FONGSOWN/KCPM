# BÁO CÁO TIẾN ĐỘ CÔNG VIỆC THEO TUẦN

> **Dự án:** KCPM – PetCare (Hệ thống quản lý trung tâm thú y)  
> **Phần phụ trách:** Software Verification & Testing – Luồng 2: Quản lý thú cưng (Pet Management)  
> **Thành viên:** Dương Như Phong Sơn  
> **Ngày lập báo cáo:** 26/12/2026

---

## TUẦN 1 (12/12/2026 – Thứ Bảy) – THÀNH LẬP NHÓM VÀ ĐỊNH HƯỚNG DỰ ÁN

### Công việc thực hiện
- Thành lập nhóm thực hiện dự án KCPM – PetCare.
- Trao đổi, thảo luận về ý tưởng, mục tiêu và phạm vi của dự án.
- Tìm hiểu sơ bộ về bài toán hệ thống quản lý trung tâm thú y và thống nhất cách phối hợp giữa các thành viên.
- Khởi tạo repository GitHub `FONGSOWN/KCPM` (commit `c55328e`, `c232fb5`).

### Kết quả đạt được
- Hoàn thành việc thành lập nhóm.
- Các thành viên nắm được định hướng, mục tiêu chung và phạm vi thực hiện dự án.

---

## TUẦN 2 (19/12/2026 – Thứ Bảy) – NHÓM NGHỈ

### Công việc thực hiện
- Nhóm nghỉ, không triển khai công việc mới.

### Kết quả đạt được
- Chưa có sản phẩm hoặc kết quả công việc mới trong tuần này.

---

## TUẦN 3 (26/12/2026 – Thứ Bảy) – PHÂN CHIA LUỒNG CHỨC NĂNG VÀ KIỂM CHỨNG LUỒNG 2

### Công việc thực hiện
- Nhóm tiến hành phân chia dự án thành 5 luồng chức năng bằng hình thức biểu quyết; cá nhân nhận phụ trách **Software Verification & Testing cho Luồng 2 – Quản lý thú cưng (Pet Management)** (không phụ trách phát triển toàn bộ backend).
- Rà soát tài liệu đặc tả ([SRS_PetCare.md](../../SRS_PetCare.md), [SAD_PetCare.md](../../SAD_PetCare.md), [WBS_PetCare.md](../../WBS_PetCare.md)) và đối chiếu mã nguồn [app.py](../../../app.py) ([SRS-review.md](../pet-management/SRS-review.md)).
- Xây dựng kế hoạch kiểm thử ([test-plan.md](../pet-management/test-plan.md)), ma trận truy xuất ([traceability-matrix.md](../pet-management/traceability-matrix.md)) và 25 Test Case ([pet-management.md](../test-cases/pet-management.md)).
- Hoàn thiện Postman Collection ([PetCare-Pet-Management.postman_collection.json](../../../postman/collections/PetCare-Pet-Management.postman_collection.json)), viết bộ kiểm thử [test_pet_management.py](../../../tests/pet_management/test_pet_management.py) & [test_pet_management_e2e.py](../../../tests/e2e/test_pet_management_e2e.py).
- Thực thi kiểm thử bằng **Pytest**, **Newman** và **Jenkins Pipeline** (`KCPM-Pet-Management` Build #2), đồng thời thu thập minh chứng và lập [báo cáo đóng góp cá nhân](../son-contribution.md).

### Phân công thành viên (theo biểu quyết nhóm)

| Luồng | Thành viên phụ trách |
|---|---|
| Luồng 1 | Huỳnh Kiệt |
| Luồng 2 | Dương Như Phong Sơn |
| Luồng 3 | Đoàn Đăng Khoa |
| Luồng 4 | Lâm Trần |
| Luồng 5 | Bùi Quang Nhân |

### Kết quả đạt được
- **25 Test Case Luồng 2:** **23 PASS**, **2 FAIL** (`TC-PET-09`, `TC-E2E-01`).
- **Pytest Baseline:** **31/31 PASSED**; **Pytest Luồng 2:** **17 PASSED, 1 FAILED**; **Pytest E2E:** **0 PASSED, 1 FAILED**.
- **Newman:** **22/22 requests, 47/47 assertions PASSED**.
- **Jenkins Build #2:** Hoàn thành đủ 8 stages với trạng thái **`UNSTABLE`** do ghi nhận trung thực 2 lỗi ứng dụng (`BUG-PET-01`, `BUG-PET-02`) và 1 điểm lệch đặc tả (`SRS-GAP-01`).

---

## KẾ HOẠCH TIẾP THEO (SAU 26/12/2026)

- Chuyển báo cáo lỗi `BUG-PET-01`, `BUG-PET-02` và `SRS-GAP-01` cho thành viên phụ trách backend để khắc phục.
- Chạy lại kiểm thử và Jenkins Pipeline sau khi backend sửa lỗi để xác nhận chuyển sang `SUCCESS`.
- Phối hợp với các thành viên Luồng 1, 3, 4, 5 tổng hợp báo cáo kiểm thử toàn hệ thống.

---

## KẾT LUẬN

Trong 3 tuần đầu (12/12/2026 – 26/12/2026), nhóm đã hoàn thành thành lập nhóm, nghỉ tuần 2 (19/12/2026) và phân chia 5 luồng vào tuần 3 (26/12/2026). Dương Như Phong Sơn đã hoàn thành đầy đủ bộ tài liệu và thực thi kiểm thử thực tế cho **Luồng 2 – Quản lý thú cưng**, làm cơ sở phối hợp sửa lỗi và nghiệm thu trong giai đoạn tiếp theo.
