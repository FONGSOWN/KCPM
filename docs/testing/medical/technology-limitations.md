# GIỚI HẠN CÔNG NGHỆ – LUỒNG 4: KHÁM BỆNH VÀ BỆNH ÁN

> Dự án: KCPM – PetCare · Thành viên: Lâm

- Ứng dụng trả về HTML và redirect, không phải JSON, nên Postman chủ yếu kiểm tra status code và nội dung HTML.
- Mọi POST cần CSRF token, phải lấy từ trang trước khi gửi.
- Ô bắt buộc trên form do trình duyệt chặn; gửi thẳng request thì server không chặn chẩn đoán rỗng (TC-MED-006 FAIL).
- Postman cần web đang chạy; test làm thay đổi trạng thái ca khám nên chạy lại cần ca mới.
- Jenkins: chưa chạy cho Luồng 4.