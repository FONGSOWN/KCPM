# NGHIÊN CỨU GIỚI HẠN CÔNG NGHỆ (TECHNOLOGY LIMITATIONS)

> **Dự án:** PetCare – Luồng 2: Pet Management  
> **Mục tiêu:** Phân biệt rõ **hạn chế thực tế quan sát được trên dự án PetCare** và **nhận định lý thuyết chung**.

---

## 1. Hạn chế thực tế của dự án PetCare

1. **Server-rendered HTML Form thay vì REST JSON API:**
   - Tất cả route Luồng 2 (`/pets`, `/pets/new`, `/pets/<id>/edit`, `/pets/<id>/delete`, `/pets/<id>/vaccinations`) đều trả về HTML hoặc `302 Found` redirect.
   - Không có HTTP `PUT` / `DELETE` hay JSON response; việc kiểm chứng dữ liệu trong Postman phải parse HTML bằng regex (ví dụ tìm `/pets/(\d+)/edit` để lấy `petId`, kiểm tra chuỗi tên thú cưng xuất hiện trong HTML) thay vì `pm.response.json()`.
2. **Quản lý Session Cookie & CSRF Token chặt chẽ:**
   - `@app.before_request csrf_protect()` chặn mọi `POST` thiếu hoặc sai `csrf_token` bằng `400 Bad Request`.
   - Do đó không thể test riêng lẻ từng `POST` trong Postman mà bắt buộc phải chạy theo chuỗi (`GET` form → trích xuất `csrf_token` → `POST` kèm cookie `session`).
   - Khi chạy toàn bộ collection liên tục, cookie `session` được giữ lại giữa các request nên test "chưa đăng nhập" (`GET /pets` → `302`) phải đặt trước bước `POST /login` (trong `00 - Setup`).
3. **Thiếu route xem chi tiết riêng (`/pets/<id>`):**
   - Trong `app.py`, không có endpoint `GET /pets/<id>`. Thông tin chi tiết được hiển thị gộp trên card ở `/pets` và trang `/pets/<id>/edit`.
4. **Validation server-side chưa đầy đủ ở một số trường:**
   - `pet_form()` chỉ kiểm tra `name` và `species` không rỗng; chưa chặn `weight <= 0` (chấp nhận số âm như `-5`) và chưa kiểm tra `birth_date` ở tương lai.
   - `save_image()` chỉ kiểm tra phần mở rộng file (`.png`, `.jpg`, `.jpeg`, `.webp`), chưa kiểm tra magic bytes/MIME thực tế của file.
5. **Xóa thú cưng không xóa file ảnh trên ổ đĩa:**
   - `delete_pet()` xóa bản ghi trong bảng `pets` (cascade `vaccinations`, `medical_records`), nhưng file ảnh trong `static/uploads/pets/` vẫn còn trên disk.

---

## 2. Nhận định lý thuyết chung (Flask, Postman & Test Automation)

- **Hạn chế của Flask trong kiểm thử:** Khi chạy Flask ở chế độ `test_client()` (`pytest`), các lỗi cấu hình hoặc giới hạn kích thước request (`MAX_CONTENT_LENGTH`) hoạt động chuẩn, nhưng để chạy Postman/Newman thì cần khởi động HTTP server thật (`flask run` / `waitress`) và quản lý trạng thái SQLite giữa các lần chạy.
- **Hạn chế của HTML Form so với REST API:** Khó tách biệt dữ liệu và giao diện khi assert; nếu giao diện thay đổi cấu trúc HTML (đổi class, đổi vị trí input `csrf_token`), script kiểm thử có thể gãy dù logic backend không đổi.
- **Hạn chế của Postman / Newman:**
  - Không thực thi được JavaScript phía trình duyệt (ví dụ hàm `previewPetImage()` trong `pet_form.html` hay hộp thoại `data-confirm` khi bấm nút Xóa).
  - Việc truyền file upload (`multipart/form-data`) trong Collection JSON phụ thuộc đường dẫn file cục bộ, kém linh hoạt hơn khi chia sẻ giữa các máy khác nhau (Windows vs Linux).
- **Hạn chế của kiểm thử tự động:** Không phát hiện được lỗi thẩm mỹ CSS, bố cục responsive hoặc trải nghiệm người dùng (UX) — cần kết hợp kiểm thử thủ công trên trình duyệt.

---

## 3. Hướng khắc phục đã áp dụng & đề xuất

- **Đã áp dụng:**
  - Dùng collection-level script trong Postman để tự động cập nhật `csrfToken` từ mọi HTML response.
  - Sắp xếp thứ tự request trong collection (`00 - Setup` chạy test anonymous trước khi login; `02 - Create Pet` trích xuất `petId`; `04 - Delete Pet` dọn dẹp dữ liệu test; `05 - Vaccinations` dùng `vaccPetId`).
  - Kết hợp `pytest` (cho boundary, upload file `.exe` / `>5MB`, RBAC/IDOR, E2E) và **Newman** (cho kiểm thử HTTP thực tế).
- **Đề xuất cho nhóm phát triển:**
  - Bổ sung kiểm tra `weight > 0` và định dạng `birth_date <= today` trong `pet_form()`.
  - Đồng bộ quyền ghi nhận tiêm phòng (FR-15) giữa SRS và `app.py` (cho phép Doctor hoặc cập nhật lại SRS).
