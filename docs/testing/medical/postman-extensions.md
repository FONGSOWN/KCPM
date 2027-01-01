# ĐÁNH GIÁ TIỆN ÍCH MỞ RỘNG POSTMAN (POSTMAN EXTENSIONS)

> **Dự án:** PetCare – Luồng 4: Khám bệnh và bệnh án  
> **Cập nhật:** 2027-01-01

---

## 1. Danh sách tiện ích đánh giá

| Tiện ích | Chức năng chính | Cách cài đặt | Ưu điểm | Nhược điểm | Khả năng áp dụng cho Luồng 4 |
|---|---|---|---|---|---|
| **Newman** | Chạy Postman Collection v2.1 JSON bằng dòng lệnh hoặc trong CI/CD | `npm install -g newman` hoặc `npx newman` (cần Node.js) | Nhẹ, dùng được trong Jenkins, truyền mật khẩu bằng `--env-var` để không lưu vào file | Không có giao diện; cần cài Node.js | **Phù hợp (chưa áp dụng)** – Dự kiến dùng khi đưa Luồng 4 vào Jenkins. |
| **Newman HTMLExtra Reporter** | Xuất kết quả Newman thành báo cáo HTML | `npm install -g newman-reporter-htmlextra` | Dễ đọc, thuận tiện làm minh chứng | Phụ thuộc Newman; trang Flask trả HTML nên phần response trong báo cáo dài | **Phù hợp (chưa áp dụng)** – Dự kiến dùng cùng Newman. |
| **Postman CLI (`postman`)** | CLI chính thức của Postman, đồng bộ với Postman Cloud | Tải từ trang Postman | Được Postman hỗ trợ trực tiếp | Phải cài riêng; tích hợp cloud cần API Key | **Chưa cần** – Collection của Luồng 4 là file JSON, Newman đáp ứng được. |
| **Swagger / OpenAPI Generator** | Sinh collection từ đặc tả OpenAPI | Không áp dụng | Sinh request tự động cho REST JSON API | Luồng 4 gửi form HTML (`urlencoded`/`multipart`), dự án không có file OpenAPI | **Không áp dụng** |

---

## 2. Kết luận lựa chọn

Tuần này Luồng 4 chạy `postman/collections/PetCare_Medical.postman_collection.json` bằng **Collection Runner của Postman Desktop**: 9 request, 8 PASS, 1 FAIL (`TC-MED-006`). Chưa cài tiện ích mở rộng nào. **Newman** và **Newman HTMLExtra Reporter** là lựa chọn dự kiến cho giai đoạn tích hợp Jenkins.
