# BÁO CÁO RÀ SOÁT LIÊN KẾT MARKDOWN

> **Thời điểm rà soát:** 27/12/2026  
> **Phạm vi:** Toàn bộ Markdown thuộc mã nguồn và tài liệu dự án đang có trong `D:\KCPM`; loại trừ thư mục phụ thuộc/máy cục bộ `.git`, `.venv`, `.pytest_cache` và `__pycache__`.

## Kết quả tổng hợp

| Hạng mục | Kết quả |
|---|---:|
| Tổng số file Markdown đã kiểm tra | 28 |
| Liên kết nội bộ hợp lệ sau rà soát | 251 |
| Liên kết đã chuẩn hóa/bổ sung trong lượt này | 126 |
| Liên kết nội bộ hỏng còn lại | 0 |
| File/đường dẫn được tham chiếu nhưng không tìm thấy | 0 |

## Phạm vi chuẩn hóa

- Chuyển các tham chiếu tài liệu, mã nguồn, Postman, Jenkins, log, XML/JSON/HTML và ảnh minh chứng đã xác minh sang Markdown hyperlink với đường dẫn tương đối.
- Kết nối `final-report.md` với [son-contribution.md](son-contribution.md), báo cáo tuần, nhật ký công việc, Test Plan, Test Case, RTM, Test Report và các minh chứng tương ứng.
- RTM tại [pet-management/traceability-matrix.md](pet-management/traceability-matrix.md) liên kết từng Test Case Luồng 2 với log Pytest/Newman hoặc log E2E phù hợp; trạng thái PASS/FAIL/UNSTABLE được giữ nguyên.

## Broken Links

Không phát hiện liên kết nội bộ hỏng trong 28 file Markdown đã kiểm tra.

## Kiểm tra cuối

- Đã kiểm tra đích của mọi Markdown hyperlink nội bộ theo vị trí của file chứa liên kết.
- Đã kiểm tra liên kết tới thư mục, ảnh PNG, báo cáo HTML/JSON, log TXT, JUnit XML, mã kiểm thử, Postman Collection/Environment và Jenkinsfile.
- Không tạo file minh chứng giả, không đổi tên/xóa file và không thay đổi số liệu kiểm thử.
