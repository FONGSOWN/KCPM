# HƯỚNG DẪN VÀ KẾT QUẢ JENKINS CI/CD TRÊN WINDOWS – PETCARE

> **Trạng thái thực tế:** **ĐÃ CÀI ĐẶT VÀ CHẠY THỰC TẾ** trên Jenkins `2.580.3 LTS` (`http://localhost:8080`, Java `21.0.8`), Job `KCPM-Pet-Management` (Build #1 & Build #2).

---

## 1. Môi trường thực tế trên Windows

- **Jenkins:** `2.580.3 LTS` (chạy dưới dịch vụ Windows `LocalSystem`).
- **Java:** OpenJDK `21.0.8`.
- **Python:** `3.13.7` (`C:\Users\LOQ\AppData\Local\Programs\Python\Python313\python.exe` — được khai báo dự phòng qua `PYTHON_BIN` trong `Jenkinsfile` vì dịch vụ `LocalSystem` không nạp User PATH).
- **Node.js / npm:** `v22.20.0` / `10.9.3` (dùng chạy `npx newman` + `newman-reporter-htmlextra`).
- **Git:** `2.51.0.windows.1`.

---

## 2. Cấu hình Pipeline Job `KCPM-Pet-Management`

- **Definition:** `Pipeline script from SCM`
- **SCM:** `Git`
- **Repository URL:** `https://github.com/FONGSOWN/KCPM.git`
- **Branch Specifier:** `*/main`
- **Script Path:** [jenkins/Jenkinsfile](Jenkinsfile)

---

## 3. Các giai đoạn (Stages) & Kết quả chạy thực tế (Build #2)

| Stage | Kết quả Build #2 | Ghi chú thực tế |
|---|---|---|
| **Declarative: Checkout SCM** | `SUCCESS` | Checkout commit `1abd490` từ `origin/main` |
| **Check Environment** | `SUCCESS` | Xác nhận Python 3.13.7, pip, Git, Java 21, Node, npx |
| **Install Dependencies** | `SUCCESS` | Cài đặt `requirements.txt` |
| **Pytest Baseline** | `SUCCESS` | **31/31 PASSED** ([junit-baseline.xml](../docs/testing/evidence/jenkins/junit-baseline.xml)) |
| **Pytest Pet Management** | `UNSTABLE` | **17 PASSED, 1 FAILED** (`TC-PET-09` / `BUG-PET-01`) |
| **Pytest E2E** | `UNSTABLE` | **0 PASSED, 1 FAILED** (`TC-E2E-01` / `BUG-PET-02`) |
| **Newman API Tests** | `SUCCESS` | Chạy qua [jenkins/run_newman_ci.py](run_newman_ci.py): **22/22 requests, 47/47 assertions PASSED** |
| **Declarative: Post Actions** | `SUCCESS` | Lưu JUnit XML & archive artifacts vào [docs/testing/evidence/jenkins/](../docs/testing/evidence/jenkins/) |

- **Kết luận Build #2:** `Finished: UNSTABLE` (Duration: `144,920 ms` / ~2 phút 24 giây). Pipeline chạy trọn vẹn tất cả các stage; trạng thái `UNSTABLE` phản ánh trung thực 2 lỗi ứng dụng `BUG-PET-01` và `BUG-PET-02`.
