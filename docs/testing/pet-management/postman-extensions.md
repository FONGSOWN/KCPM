# ĐÁNH GIÁ TIỆN ÍCH MỞ RỘNG POSTMAN (POSTMAN EXTENSIONS)

> **Dự án:** PetCare – Luồng 2: Pet Management  
> **Cập nhật:** 2026-12-26

---

## 1. Danh sách tiện ích đánh giá

| Tiện ích | Chức năng chính | Cách cài đặt | Ưu điểm | Nhược điểm | Khả năng áp dụng cho PetCare |
|---|---|---|---|---|---|
| **Newman** | CLI runner chạy Postman Collection v2.1 JSON từ terminal hoặc CI/CD | `npm install -g newman` hoặc chạy qua `npx newman` | Nhẹ, chạy được trên Windows/Linux/Jenkins, hỗ trợ `--env-var` để không lưu mật khẩu vào file | Chỉ nhận JSON v2.1 (cần export từ Postman YAML nếu dùng VS Code extension); không có giao diện GUI trực quan như Postman Desktop | **Rất phù hợp (Đã áp dụng)** – Chạy tự động toàn bộ 22 request Luồng 2 và tích hợp vào `Jenkinsfile`. |
| **Newman HTML / HTMLExtra Reporter** | Xuất kết quả chạy Newman thành báo cáo HTML trực quan (`newman-reporter-htmlextra` / `newman-reporter-html`) | `npm install -g newman-reporter-htmlextra` (hoặc `npx -p newman -p newman-reporter-htmlextra newman run ...`) | Báo cáo đẹp, hiển thị rõ từng request, status code, thời gian phản hồi, assertion PASS/FAIL, dễ lưu làm minh chứng | Với app trả về HTML (như Flask), phần Response Body trong report sẽ hiển thị mã HTML dài | **Rất phù hợp (Đã áp dụng)** – Dùng xuất báo cáo minh chứng vào `docs/testing/evidence/pet-management/`. |
| **Postman CLI (`postman`)** | CLI chính thức của Postman, hỗ trợ chạy trực tiếp thư mục YAML (`.postman/`) và đồng bộ Postman Cloud | Tải installer Windows từ Postman hoặc `winget install Postman.PostmanCLI` | Hỗ trợ trực tiếp cấu trúc YAML của dự án (`postman/collections/PetCare - Pet Management Testing/`) | Yêu cầu cài đặt riêng trên máy/agent CI và cần Postman API Key nếu tích hợp cloud | **Phù hợp cho local dev** nếu thành viên dùng Postman VS Code extension; trong CI ưu tiên Newman vì phổ biến với Node.js có sẵn. |
| **Swagger / OpenAPI Generator** | Sinh collection từ spec OpenAPI | Không cần cài | Tự động hóa sinh request cho REST JSON API | PetCare Luồng 2 dùng Flask HTML Form (`urlencoded`/`multipart`), không có OpenAPI JSON | **Không áp dụng** – Không phù hợp kiến trúc server-rendered của dự án. |

---

## 2. Kết luận lựa chọn

Dự án sử dụng **Newman** kết hợp **Newman HTMLExtra Reporter** (chạy qua `npx` với Node.js v22 có sẵn trên máy) để thực thi file export `postman/collections/PetCare-Pet-Management.postman_collection.json` cùng `postman/environments/PetCare-Local.postman_environment.json`. Không cài thêm các tiện ích không cần thiết.
