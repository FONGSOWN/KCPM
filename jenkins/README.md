# HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY JENKINS TRÊN WINDOWS – PETCARE

> **Trạng thái thực tế:** Jenkins chưa được cài đặt trên máy hiện tại (`Get-Service *jenkins*` không tìm thấy dịch vụ), nên pipeline chưa được thực thi trực tiếp trên Jenkins Server. File [`jenkins/Jenkinsfile`](Jenkinsfile) đã được cấu hình đầy đủ để sẵn sàng chạy khi cài Jenkins.

---

## 1. Yêu cầu tiên quyết trên Windows

1. **Java JDK 17 hoặc 21** (Jenkins LTS yêu cầu Java 17+).
2. **Python 3.10+** (đã có `Python 3.13.7` trên máy) và `pip`.
3. **Node.js + npm** (đã có `Node v22.20.0`, `npm 10.9.3` trên máy) để chạy `npx newman`.
4. **Git** đã cài và nằm trong `PATH`.

---

## 2. Các bước cài đặt Jenkins trên Windows

1. Tải **Jenkins Windows Installer (`.msi`)** bản LTS từ trang chủ: `https://www.jenkins.io/download/`.
2. Chạy file `.msi`, chọn thư mục cài đặt và chỉ định đường dẫn **JDK 17/21**.
3. Mở trình duyệt truy cập `http://localhost:8080`, nhập mật khẩu khởi tạo từ `C:\ProgramData\Jenkins\.jenkins\secrets\initialAdminPassword`.
4. Chọn **Install suggested plugins** (bao gồm Git, Pipeline, JUnit).
5. Tạo tài khoản Admin Jenkins.

---

## 3. Cấu hình Pipeline cho dự án KCPM

1. Tại Jenkins Dashboard, chọn **New Item** → đặt tên `PetCare-Pet-Management-CI` → chọn **Pipeline** → **OK**.
2. Trong mục **Pipeline**:
   - **Definition:** `Pipeline script from SCM`
   - **SCM:** `Git`
   - **Repository URL:** `https://github.com/FONGSOWN/KCPM.git`
   - **Branch Specifier:** `*/main`
   - **Script Path:** `jenkins/Jenkinsfile`
3. Nhấn **Save** và chọn **Build Now**.

---

## 4. Các giai đoạn (Stages) trong `jenkins/Jenkinsfile`

1. **Checkout:** Lấy mã nguồn mới nhất từ nhánh `main`.
2. **Setup Python Environment:** Kiểm tra Python và cài dependencies từ `requirements.txt`.
3. **Run Pytest:** Chạy toàn bộ `tests/` (bao gồm `tests/pet_management/` và `tests/e2e/`), xuất JUnit XML (`pytest-results.xml`).
4. **Start Flask Test Server & Run Newman:** Tạo DB test qua `seed_demo.py`, bật Flask ở cổng `5055`, chạy `newman` với `PetCare-Pet-Management.postman_collection.json` và xuất báo cáo `newman-report.html`.
5. **Post Actions:** Thu thập kết quả JUnit và lưu trữ artifact trong `docs/testing/evidence/pet-management/`.
