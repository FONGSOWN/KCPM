# NHẬT KÝ THỰC HIỆN CÔNG VIỆC (WORK LOG) – LUỒNG 2: PET MANAGEMENT

> **Ngày thực hiện:** 2026-12-26  
> **Người thực hiện:** QA / Test Automation Engineer (Luồng 2)

| Thời gian | Công việc đã làm | File tạo / chỉnh sửa | Lệnh đã chạy | Kết quả thực tế & Xử lý |
|---|---|---|---|---|
| 21:02 | Kiểm tra git status, cấu trúc repo, đọc SRS, SAD, WBS, `app.py`, templates và Postman YAML hiện có | — | `git status; git log -n 5 --oneline` | Repo trên nhánh `main` (commit `1c43880`). Đọc đủ `app.py` và các tài liệu. |
| 21:03 | Chạy kiểm thử nền tảng `pytest` | — | `d:\KCPM\.venv\Scripts\python.exe -m pytest tests/ -v` → lỗi `pluggy._caller`; chuyển sang `python -m pytest tests/ -v` | Hệ thống Python 3.13.7 chạy thành công: **31/31 PASSED**. |
| 21:04 | Rà soát SRS, lập RTM và thiết kế 25 Test Case (trạng thái `NOT RUN`) | `docs/testing/pet-management/SRS-review.md`, `traceability-matrix.md`, `test-cases.md` | — | Xác định 5 điểm khác biệt giữa SRS và `app.py` (nổi bật: FR-15 Doctor bị 403 trên `/pets/<id>/vaccinations`). |
| 21:05 | Thiết lập cấu hình test, hoàn thiện Postman YAML, export Collection JSON v2.1 & Environment JSON | `docs/testing/pet-management/test-plan.md`, `postman/collections/PetCare-Pet-Management.postman_collection.json`, `postman/environments/PetCare-Local.postman_environment.json`, các file YAML trong `postman/collections/PetCare - Pet Management Testing/` | — | Tách biệt bí mật: để trống `username`/`password` trong JSON, truyền lúc chạy qua `--env-var`. |
| 21:06 | Viết và chạy bộ kiểm thử Pytest Luồng 2 & E2E | `tests/pet_management/test_pet_management.py`, `tests/e2e/test_pet_management_e2e.py` | `python -m pytest tests/pet_management/ tests/e2e/ -v` | `test_pet_management.py`: **17 PASSED, 1 FAILED** (`BUG-PET-01`: `weight = -5` trả về 302). `test_pet_management_e2e.py`: lỗi setup `UNIQUE constraint` ở `doctor_schedules` → sửa fixture dùng `ON CONFLICT DO UPDATE` → chạy lại phát hiện **`BUG-PET-02`** (`500 IntegrityError` khi xóa pet đã có lịch hẹn). |
| 21:08 | Viết tài liệu Postman Extensions, Technology Limitations và Jenkinsfile | `docs/testing/pet-management/postman-extensions.md`, `technology-limitations.md`, `jenkins/Jenkinsfile` | — | Hoàn tất tài liệu phân tích. |
| 21:09 | Chạy Newman + HTMLExtra Reporter trên server Flask thực tế (`127.0.0.1:5055`) | `docs/testing/evidence/pet-management/newman-report.html`, `newman-report.json`, `newman_cli_log.txt` | `python .../run_newman_test.py` (chạy `npx -p newman -p newman-reporter-htmlextra newman run ...`) | Lần 1 gặp lỗi biến môi trường `petId=""` che khuất collection variable → xóa `petId`/`vaccPetId` khỏi file environment → chạy lại: **22/22 requests, 47/47 assertions PASSED** trong 2.1s. |
| 21:10 | Kiểm tra trạng thái Jenkins trên máy | `jenkins/README.md` | `Get-Service *jenkins*` | Không có dịch vụ Jenkins trên Windows → ghi nhận `NOT RUN / BLOCKED` và lập hướng dẫn cài đặt. |
