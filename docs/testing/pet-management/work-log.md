# NHẬT KÝ THỰC HIỆN CÔNG VIỆC (WORK LOG) – LUỒNG 2: PET MANAGEMENT

> **Ngày thực hiện:** 2026-12-26  
> **Người thực hiện:** QA / Test Automation Engineer (Luồng 2)

| Thời gian | Công việc đã làm | File tạo / chỉnh sửa | Lệnh / Thao tác đã chạy | Kết quả thực tế & Xử lý |
|---|---|---|---|---|
| 21:02 | Kiểm tra git status, đọc SRS, SAD, WBS, `app.py`, templates và Postman YAML hiện có | — | `git status; git log -n 5 --oneline` | Repo trên nhánh `main` (commit `1c43880`). |
| 21:03 | Chạy kiểm thử nền tảng `pytest` | — | `python -m pytest tests/ -v` | Python 3.13.7 hệ thống chạy thành công: **31/31 PASSED**. |
| 21:04 | Rà soát SRS, lập RTM và thiết kế 25 Test Case | `SRS-review.md`, `traceability-matrix.md`, `test-cases.md` | — | Xác định 6 điểm khác biệt giữa SRS và `app.py` (nổi bật `SRS-GAP-01`). |
| 21:05 | Thiết lập cấu hình test, hoàn thiện Postman YAML, export JSON v2.1 & Environment JSON | `test-plan.md`, `PetCare-Pet-Management.postman_collection.json`, `PetCare-Local.postman_environment.json` | — | Tách biệt bí mật: để trống `username`/`password` trong JSON. |
| 21:06 | Viết và chạy bộ kiểm thử Pytest Luồng 2 & E2E | `tests/pet_management/test_pet_management.py`, `tests/e2e/test_pet_management_e2e.py` | `python -m pytest tests/pet_management/ tests/e2e/ -v` | `test_pet_management.py`: **17 PASSED, 1 FAILED** (`BUG-PET-01`). `test_pet_management_e2e.py`: phát hiện **`BUG-PET-02`** (`500 IntegrityError` khi xóa pet có lịch hẹn). |
| 21:08 | Viết tài liệu Postman Extensions, Technology Limitations và Jenkinsfile | `postman-extensions.md`, `technology-limitations.md`, `jenkins/Jenkinsfile` | — | Hoàn tất và commit lên `main`. |
| 21:09 | Chạy Newman + HTMLExtra Reporter trên Flask test server local (`127.0.0.1:5055`) | `evidence/pet-management/newman-report.html`, `newman-report.json`, `newman_cli_log.txt` | `npx -p newman -p newman-reporter-htmlextra newman run ...` | **22/22 requests, 47/47 assertions PASSED** trong 2.1s. |
| 21:30–21:40 | Cập nhật `Jenkinsfile` cho Windows `LocalSystem`, tạo job `KCPM-Pet-Management` trên Jenkins `http://localhost:8080` và chạy Build #1 | `jenkins/Jenkinsfile` | Jenkins UI (`Build Now` #1) | Build #1 hoàn tất (`UNSTABLE`): Pytest Baseline 31/31 PASSED, Luồng 2 17/18, E2E 0/1, nhưng stage Newman lỗi khởi chạy Flask nền dưới `LocalSystem`. |
| 21:40–21:43 | Viết `jenkins/run_newman_ci.py` chạy Flask in-process và chạy Jenkins Build #2 | `jenkins/run_newman_ci.py`, `jenkins/Jenkinsfile` | Commit `1abd490` → Jenkins `Build Now` #2 | Build #2 hoàn tất (`UNSTABLE`, 2m24s): **Newman API Tests PASSED 22/22 requests (47/47 assertions)**; Pytest Baseline **31/31 PASSED**; Luồng 2 **17/18** (`BUG-PET-01`); E2E **0/1** (`BUG-PET-02`). |
| 21:48–21:55 | Thu thập Console Output, JUnit XML, chụp 16 ảnh minh chứng thực tế qua Chrome và hoàn thiện báo cáo | `docs/testing/evidence/jenkins/*`, `docs/testing/evidence/pet-management/*.png`, `docs/testing/my-contribution.md`, `final-report.md`, `test-report.md`, `weekly-report.md`, `jenkins/README.md` | Chrome DevTools + PowerShell | Lưu đầy đủ 16 ảnh PNG hợp lệ, Console Output sạch, JUnit XML và cập nhật toàn bộ báo cáo. |
