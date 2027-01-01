# Giới hạn công nghệ: Luồng 3

## 7. Giới hạn công nghệ

- Pytest với test client không chạy JavaScript, nên chưa kiểm tra các nút chọn giờ trên giao diện.
- Newman kiểm tra HTML theo câu thông báo; đổi câu chữ thì test hỏng.
- Chưa test đặt đồng thời thật, hiệu năng, múi giờ trên server triển khai, và bản web trên Render.
- Jenkins hiện chưa chạy `tests/appointment`.

### Công cụ và tiện ích Postman

| Công cụ | Mục đích, cách cài | Ưu điểm | Hạn chế / vấn đề | Đề xuất |
|---|---|---|---|---|
| Newman 6.2.1 | Chạy collection bằng dòng lệnh; `npm install -g newman@6.2.1` | Gắn được vào Jenkins | Cần Node.js | Chọn; đã chạy thử |
| newman-reporter-htmlextra | Báo cáo HTML; `npm install -g newman-reporter-htmlextra` | Dễ xem, đính kèm làm bằng chứng | Gói cộng đồng; báo cáo có thể chứa dữ liệu nhạy cảm | Tùy chọn; chưa thử |
| Postman cho VS Code | Cài từ Marketplace (nhà phát hành Postman) | Test ngay trong editor | Cần đăng nhập Postman | Chưa cần; chưa thử |
| Postman Interceptor | Extension trình duyệt bắt request, cookie | Tiện lấy request từ giao diện | Cần quyền truy cập rộng | Không chọn; chưa thử |

