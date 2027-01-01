# Kiểm thử Luồng 3: Đặt lịch khám (Appointment)

Người phụ trách: Thành viên 3 (theo weekly report của nhóm: Đoàn Đăng Khoa) · Commit được test: `e2240bc` · Ngày chạy: 31/12/2026
Môi trường: Linux, Python 3.12, Flask 3.1.3, Newman 6.2.1, database tạm. Chạy trên máy ảo của trợ lý AI (Claude), chưa chạy trên máy thành viên hay Jenkins của nhóm.

**Kết quả:** Pytest 37 case: **31 PASS, 6 FAIL, 0 BLOCKED**. Newman: 26 request, 42 assertion, 41 đạt, 1 không đạt. Test sẵn có của nhóm (`test_app.py`, `test_doctor_portal.py`): 31/31 PASS.

## 1. Rà soát SRS

| SRS ID | Yêu cầu / tiêu chí chấp nhận (suy từ mô tả) | Source | Đánh giá |
|---|---|---|---|
| FR-20 | Chọn ngày, giờ, dịch vụ, bác sĩ, thú cưng rồi lưu lịch | `POST /dat-lich` | Một phần: cho phép bỏ trống bác sĩ |
| FR-21 | Chỉ đặt được giờ bác sĩ còn trống | `GET /api/slots`, unique index `uq_doctor_slot` | Một phần: không kiểm tra giờ khi thiếu bác sĩ |
| FR-22 | Khách hủy, trạng thái thành Đã hủy | `POST /appointments/<id>/cancel` | Đạt; source thêm luật trước 4 giờ |
| FR-23 | Xem lịch sử kèm trạng thái | `GET /appointments` | Đạt với lịch khách tự đặt |
| FR-24 | Thông báo cho bác sĩ được phân công | `notify()` | Thiếu khi admin tạo lịch |
| FR-25 | Admin tạo/sửa lịch thay khách | `/admin/appointments/new`, `.../<id>/edit` | Lỗi: không gắn khách, thiếu kiểm tra dữ liệu |
| FR-04, NFR-02 | Đúng vai trò mới được thao tác | `role_required` | Đạt ở các case đã test |
| FR-05, NFR-01 | POST phải có CSRF token | `csrf_protect` | Đạt |
| NFR-04 | Phản hồi dưới 2 giây | | Chưa kiểm thử tải |
| NFR-09 | Có test pytest, database riêng | `tests/appointment` | Đạt |

**Lệch giữa SRS và source (báo nhóm):** khách tự dời lịch và luật 4 giờ có trong source nhưng SRS không nêu; khách chưa đăng nhập vẫn đặt được lịch trong khi FR-20 nói khách hàng; khách **sửa** lịch ngoài việc dời giờ/bác sĩ thì không có trong phạm vi.

## 2. Test case

### Positive

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu & bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|---|---|
| TC-APT-001 | FR-20 | Đặt lịch hợp lệ | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | POST /dat-lich: thú cưng, bác sĩ, dịch vụ, D, 09:00 | 302; lưu lịch Chờ duyệt | **PASS** |
| TC-APT-002 | FR-21 | Ẩn giờ đã đặt | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | GET /api/slots trước và sau khi đặt 09:00 | Sau khi đặt không còn 09:00 | **PASS** |
| TC-APT-003 | FR-23 | Xem lịch sử | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | GET /appointments | Thấy thú cưng của A | **PASS** |
| TC-APT-004 | FR-24 | Thông báo bác sĩ | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | Đặt lịch | Bác sĩ có 1 thông báo | **PASS** |
| TC-APT-005 | FR-22 | Hủy lịch | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | POST /appointments/{id}/cancel | Đã hủy; 09:00 trống lại | **PASS** |
| TC-APT-006 | Ngoài SRS | Khách dời lịch | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | POST .../reschedule sang 10:00 | Giờ đổi thành 10:00 | **PASS** |

### Negative

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu & bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|---|---|
| TC-APT-007 | FR-20 | Ngày quá khứ | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | Ngày hôm qua | Không lưu | **PASS** |
| TC-APT-008 | FR-20 | Ngày sai định dạng | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | appointment_date=abc | Không lưu | **PASS** |
| TC-APT-009 | FR-20 | Dịch vụ không tồn tại | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | service_id=999999 | Không lưu | **PASS** |
| TC-APT-010 | FR-20 | Bác sĩ không tồn tại | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | doctor_id=999999 | Không lưu | **PASS** |
| TC-APT-011 | FR-21 | Thiếu giờ | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | time_slot rỗng | Không lưu | **PASS** |
| TC-APT-012 | FR-21 | Giờ ngoài danh sách | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | Có bác sĩ, 12:00 | Không lưu | **PASS** |
| TC-APT-013 | FR-20 | Thiếu thú cưng | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | pet_id rỗng | Không lưu | **PASS** |
| TC-APT-014 | FR-20 | Thiếu bác sĩ (cần nhóm xác nhận) | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | doctor_id rỗng, 09:00 | Không lưu | **FAIL** |
| TC-APT-015 | FR-20, FR-21 | Không bác sĩ, giờ sai | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | doctor_id rỗng, 23:45 | Không lưu | **FAIL** |
| TC-APT-016 | FR-05, NFR-01 | Thiếu CSRF | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | POST /dat-lich không token | 400 | **PASS** |

### Boundary

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu & bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|---|---|
| TC-APT-017 | FR-21 | Khung đầu ngày | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | 08:00 | Lưu được | **PASS** |
| TC-APT-018 | FR-21 | Khung cuối ngày | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | 16:00 | Lưu được | **PASS** |
| TC-APT-019 | Ngoài SRS | Hủy đúng 4 giờ trước | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | Cố định đồng hồ 05:00, hủy lịch 09:00 | Đã hủy | **PASS** |
| TC-APT-020 | Ngoài SRS | Hủy còn 3 giờ 59 phút | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | Cố định đồng hồ 05:01, hủy lịch 09:00 | Giữ Chờ duyệt | **PASS** |

### Conflict

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu & bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|---|---|
| TC-APT-021 | FR-21 | Trùng bác sĩ, trùng giờ | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | Khách B đặt cùng bác sĩ 09:00 | Chỉ có 1 lịch | **PASS** |
| TC-APT-022 | FR-21 | Khác bác sĩ, cùng giờ | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | Khách B đặt bác sĩ khác | Có 2 lịch | **PASS** |
| TC-APT-023 | Đề xuất | Một thú cưng, 2 bác sĩ, cùng giờ | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | A đặt lại cùng thú cưng, bác sĩ khác | Chỉ có 1 lịch | **FAIL** |
| TC-APT-024 | FR-21 | Dời vào giờ bận | Đã có lịch của A: ngày D, 09:00, Chờ duyệt; B có lịch 10:00 | B dời sang 09:00 | B giữ 10:00 | **PASS** |
| TC-APT-025 | FR-21 | Ràng buộc ở database | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | INSERT trực tiếp bản ghi trùng | IntegrityError | **PASS** |
| TC-APT-037 | FR-21, FR-22 | Đặt lại giờ đã hủy | Lịch 09:00 của A đã hủy | B đặt 09:00 | Đặt được | **PASS** |

### Phân quyền

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu & bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|---|---|
| TC-APT-026 | FR-04 | Chưa đăng nhập mà hủy | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | POST cancel, không đăng nhập | Chuyển tới /login; lịch giữ nguyên | **PASS** |
| TC-APT-027 | FR-04, NFR-02 | B hủy lịch của A | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | B POST cancel | 403; lịch giữ nguyên | **PASS** |
| TC-APT-028 | FR-04, NFR-02 | B dời lịch của A | Đã có lịch của A: ngày D, 09:00, Chờ duyệt | B POST reschedule | 403; lịch giữ nguyên | **PASS** |
| TC-APT-029 | FR-04 | B đặt bằng thú cưng của A | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | B gửi pet_id của A | 404; không lưu | **PASS** |
| TC-APT-030 | FR-04, FR-25 | Khách vào form admin | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | A GET /admin/appointments/new | 403 | **PASS** |
| TC-APT-031 | FR-22 | Hủy lịch đã hoàn thành | Lịch ở trạng thái Đã hoàn thành | A POST cancel | Trạng thái giữ nguyên | **PASS** |

### Admin và E2E

| Test ID | SRS ID | Mục tiêu | Tiền điều kiện | Dữ liệu & bước | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|---|---|
| TC-APT-032 | FR-25, FR-23 | Admin tạo lịch thay khách | Admin đăng nhập | Tạo lịch với tên, SĐT, thú cưng của A | A thấy lịch trong lịch sử | **FAIL** |
| TC-APT-033 | FR-24, FR-25 | Thông báo khi admin tạo | Admin đăng nhập | Tạo lịch có bác sĩ | Bác sĩ có 1 thông báo | **FAIL** |
| TC-APT-034 | FR-25 | Admin nhập ngày sai | Admin đăng nhập | appointment_date=abc | Không lưu | **FAIL** |
| TC-APT-035 | FR-20, FR-40 | Đặt rồi duyệt | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | Đặt lịch, admin duyệt | Đã xác nhận | **PASS** |
| TC-APT-036 | FR-32, FR-41 | E2E đến hóa đơn | Khách A đã đăng nhập, có thú cưng; bác sĩ trực cả ngày D (hôm nay + 40) | Đặt, duyệt, bác sĩ khám, lập hóa đơn thuốc 50.000 | Đã hoàn thành; tổng = giá dịch vụ + 50.000 | **PASS** |

Code test: `tests/appointment/test_appointment.py` (số trong tên hàm khớp Test ID).

## 3. Bug report

| Bug ID | Test | Mức độ đề xuất | Tái hiện | Mong đợi / Thực tế |
|---|---|---|---|---|
| BUG-APT-01 | TC-APT-015 | Cao | Đăng nhập khách, gửi form đặt lịch không chọn bác sĩ, giờ 23:45 | Từ chối / vẫn lưu lịch 23:45 |
| BUG-APT-02 | TC-APT-032 | Cao | Admin tạo lịch với thông tin của khách A; A mở lịch sử | A thấy lịch / không thấy, vì không lưu `customer_id` |
| BUG-APT-03 | TC-APT-033 | Trung bình | Admin tạo lịch có bác sĩ | Bác sĩ nhận thông báo / không có |
| BUG-APT-04 | TC-APT-034 | Cao | Admin gửi ngày `abc` | Từ chối / lưu `abc` vào database |

**Cần nhóm xác nhận, chưa coi là lỗi chắc chắn:** TC-APT-014 (bác sĩ có bắt buộc không) và TC-APT-023 (một thú cưng được đặt 2 bác sĩ cùng giờ). Trạng thái bug: Mới. Bằng chứng: `docs/testing/evidence/appointment/`. Không sửa kết quả mong đợi để biến FAIL thành PASS.

## 4. Postman

File `postman/PetCare_Collection.json`, folder `Appointment`. App trả HTML, dùng session cookie và CSRF token (không phải JSON API, không dùng bearer token), nên assertion kiểm tra status và thông báo trên trang.

Folder tự đăng ký 2 khách test mới. TC-APT-002, 007, 001, 021, 027, 005, 015 có request tương ứng.

- **Postman:** chạy `python app.py`, import collection và `postman/PetCare_Appointment.postman_environment.json`, kiểm tra cổng trong `baseUrl`, đặt `testPassword` (ít nhất 8 ký tự), chạy cả folder.
- **Dòng lệnh:** `python tests/appointment/run_newman.py` (server và database tạm, cần Node.js).
- Chỉ chạy trên máy cục bộ, vì test tạo tài khoản và lịch thật trong database.

## 5. Lệnh chạy và Jenkins

```bash
pip install -r requirements.txt
python -m pytest tests/appointment -v
python tests/appointment/run_newman.py
```

Stage đề xuất cho người điều phối `jenkins/Jenkinsfile` (**chưa chạy trên Jenkins**):

```groovy
stage('Appointment Tests') {
    steps {
        catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
            powershell '''
                $py = if (Get-Command python -ErrorAction SilentlyContinue) { "python" } else { $env:PYTHON_BIN }
                & $py -m pytest tests/appointment --junitxml=docs/testing/evidence/jenkins/junit-appointment.xml -v
                $first = $LASTEXITCODE
                New-Item -ItemType Directory -Force -Path "docs/testing/evidence/appointment" | Out-Null
                & $py tests/appointment/run_newman.py
                if ($first -ne 0 -or $LASTEXITCODE -ne 0) { exit 1 }
            '''
        }
    }
}
```

## 6. E2E

| Bước | Luồng | Kết quả (TC-APT-036) |
|---|---|---|
| Đăng ký, đăng nhập, thêm thú cưng | 1, 2 | PASS |
| Đặt lịch, duyệt | 3 | PASS |
| Bác sĩ khám, lập bệnh án | 4 | PASS |
| Lập hóa đơn, kiểm tra tổng tiền | 5 | PASS |

Đây là E2E qua Flask test client, không phải trình duyệt. Cần các bạn luồng 1, 2, 4, 5 xác nhận phần của mình.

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

## 8. Weekly Report (thêm vào báo cáo chung của nhóm)

- **Tuần trước:** (tự điền đúng việc đã làm).
- **Tuần này:** rà soát FR-20 đến FR-25, 37 test case, folder Postman, chạy test, ghi 4 bug.
- **Kết quả:** đã chạy 37; PASS 31, FAIL 6, BLOCKED 0.
- **Khó khăn:** SRS thiếu quy tắc dời lịch, hủy trước 4 giờ, bác sĩ bắt buộc.
- **Tuần tới:** chuyển bug cho người sửa backend, chạy lại, tích hợp Jenkins.

| Task | Reporter | Assignee | Start | Due | Trạng thái |
|---|---|---|---|---|---|
| Rà soát SRS, test case, Postman | (điền) | TV3 | 31/12/2026 | 01/01/2027 | Chờ TV3 kiểm tra lại |
| Sửa BUG-APT-01 đến 04 | TV3 | (nhóm phân) | | | To Do |
| Stage Jenkins | (điền) | (người điều phối) | | | To Do |

Daily Meeting (nói khoảng 1 phút): "Hôm qua em rà soát và test luồng đặt lịch. Có 6 case fail, trong đó 4 lỗi đã ghi bug và 2 điểm cần nhóm chốt. Hôm nay em chạy lại trên máy mình và gửi stage Jenkins."

## 9. Câu hỏi vấn đáp

1. **Em làm gì?** Kiểm chứng luồng đặt lịch theo FR-20 đến FR-25, không viết lại chức năng.
2. **Đặt lịch chạy thế nào?** Form gửi `POST /dat-lich`; server kiểm tra ngày, dịch vụ, thú cưng, giờ trống, rồi lưu với trạng thái Chờ duyệt.
3. **Chống trùng lịch thế nào?** Hai lớp: kiểm tra giờ trống, và unique index theo bác sĩ, ngày, giờ, trừ lịch đã hủy.
4. **Sao cần lớp thứ hai?** Hai người có thể cùng thấy một giờ trống rồi gửi gần như cùng lúc.
5. **Lỗi nào đáng chú ý?** Không chọn bác sĩ thì đặt được 23:45, vì code chỉ kiểm tra giờ trống khi có bác sĩ.
6. **Trùng lịch sao không trả 409?** App là web HTML: chuyển hướng (302) và hiện thông báo lỗi. Vì vậy test phải kiểm tra nội dung trang hoặc database.
7. **CSRF token là gì?** Mã gắn với phiên, gửi kèm form POST để chặn trang khác giả mạo yêu cầu. Thiếu thì nhận 400.
8. **Test biên ở đâu?** Khung đầu 08:00, khung cuối 16:00, hủy đúng 4 giờ và thiếu 1 phút.
9. **Test hủy 4 giờ sao ổn định?** Em thay đồng hồ của app bằng giờ cố định (monkeypatch).
10. **Pytest khác Newman?** Pytest gọi app qua test client và kiểm tra database; Newman gửi HTTP thật tới server đang chạy.
11. **Verification khác Validation?** Verification: đúng đặc tả không. Validation: đúng nhu cầu người dùng không.
12. **Em có dùng AI không?** Trả lời trung thực theo quy định môn học: AI hỗ trợ soạn và chạy test, còn em đã chạy lại và hiểu những gì (chỉ nói sau khi đã làm thật).
