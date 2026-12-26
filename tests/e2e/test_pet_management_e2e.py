"""
tests/e2e/test_pet_management_e2e.py
Kiểm thử End-to-End (TC-E2E-01) cho Luồng 2 – Quản lý thú cưng và tương tác đặt lịch.
Chạy: python -m pytest tests/e2e/ -v
"""
import re
import sqlite3
from datetime import date, timedelta

import pytest
from werkzeug.security import generate_password_hash

from app import create_app


@pytest.fixture()
def e2e_env(tmp_path):
    db_path = str(tmp_path / "e2e_pet.db")
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "e2e-secret-key",
        "DATABASE": db_path,
        "UPLOAD_FOLDER": str(tmp_path / "uploads"),
    })
    with app.app_context():
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys = ON")
            pw = generate_password_hash("E2EPass@123")
            cur = db.execute(
                "INSERT INTO users(username, email, password_hash, full_name, role) VALUES (?,?,?,?,?)",
                ("e2e_customer", "e2e@petcare.vn", pw, "Khách E2E", "CUSTOMER"),
            )
            uid = cur.lastrowid
            db.execute(
                "INSERT INTO customers(user_id, phone, address) VALUES (?,?,?)",
                (uid, "0909888777", "TP.HCM"),
            )
            # Tạo lịch trực cho bác sĩ đầu tiên vào ngày mai
            doc_id = db.execute("SELECT id FROM users WHERE role='DOCTOR' LIMIT 1").fetchone()[0]
            svc_id = db.execute("SELECT id FROM services WHERE is_active=1 LIMIT 1").fetchone()[0]
            tomorrow = (date.today() + timedelta(days=1)).isoformat()
            db.execute(
                """
                INSERT INTO doctor_schedules(doctor_id, schedule_date, shift) VALUES (?,?,?)
                ON CONFLICT(doctor_id, schedule_date) DO UPDATE SET shift='Cả ngày'
                """,
                (doc_id, tomorrow, "Cả ngày"),
            )
            db.commit()
    return app, db_path, doc_id, svc_id, tomorrow


def get_csrf(resp):
    m = re.search(r'name="csrf_token"\s+value="([^"]+)"', resp.get_data(as_text=True))
    assert m
    return m.group(1)


def test_tc_e2e_01_full_pet_lifecycle_and_booking(e2e_env):
    app, db_path, doc_id, svc_id, tomorrow = e2e_env
    client = app.test_client()

    # 1. Đăng nhập khách hàng
    login_page = client.get("/login")
    r_login = client.post(
        "/login",
        data={"csrf_token": get_csrf(login_page), "username": "e2e_customer", "password": "E2EPass@123"},
        follow_redirects=False,
    )
    assert r_login.status_code == 302

    # 2. Xem danh sách thú cưng ban đầu (trống)
    r_list = client.get("/pets")
    assert r_list.status_code == 200

    # 3. Thêm thú cưng mới
    new_page = client.get("/pets/new")
    r_create = client.post(
        "/pets/new",
        data={
            "csrf_token": get_csrf(new_page),
            "name": "E2E_Milu",
            "species": "Chó",
            "breed": "Poodle",
            "gender": "Đực",
            "weight": "5.5",
        },
        follow_redirects=False,
    )
    assert r_create.status_code == 302

    list_after_create = client.get("/pets")
    html = list_after_create.get_data(as_text=True)
    assert "E2E_Milu" in html
    pet_id = int(re.search(r"/pets/(\d+)/edit", html).group(1))

    # 4. Chỉnh sửa thông tin thú cưng
    edit_page = client.get(f"/pets/{pet_id}/edit")
    r_edit = client.post(
        f"/pets/{pet_id}/edit",
        data={
            "csrf_token": get_csrf(edit_page),
            "name": "E2E_Milu_Updated",
            "species": "Chó",
            "breed": "Toy Poodle",
            "weight": "6.0",
        },
        follow_redirects=False,
    )
    assert r_edit.status_code == 302
    assert "E2E_Milu_Updated" in client.get("/pets").get_data(as_text=True)

    # 5. Thêm mũi tiêm phòng
    vacc_page = client.get(f"/pets/{pet_id}/vaccinations")
    r_vacc = client.post(
        f"/pets/{pet_id}/vaccinations",
        data={
            "csrf_token": get_csrf(vacc_page),
            "vaccine_name": "5-in-1",
            "vaccinated_on": date.today().isoformat(),
        },
        follow_redirects=False,
    )
    assert r_vacc.status_code == 302
    assert "5-in-1" in client.get(f"/pets/{pet_id}/vaccinations").get_data(as_text=True)

    # 6. Đặt lịch khám gắn với thú cưng vừa tạo
    book_page = client.get("/dat-lich")
    r_book = client.post(
        "/dat-lich",
        data={
            "csrf_token": get_csrf(book_page),
            "pet_id": str(pet_id),
            "doctor_id": str(doc_id),
            "service_id": str(svc_id),
            "appointment_date": tomorrow,
            "time_slot": "09:00",
            "note": "E2E booking",
        },
        follow_redirects=False,
    )
    assert r_book.status_code == 302

    # 7. Kiểm tra lịch hẹn đã lưu đúng pet_id
    with sqlite3.connect(db_path) as db:
        appt = db.execute("SELECT pet_id, pet_name FROM appointments ORDER BY id DESC LIMIT 1").fetchone()
    assert appt is not None
    assert appt[0] == pet_id
    assert appt[1] == "E2E_Milu_Updated"

    # 8. Xóa thú cưng & kiểm tra dọn dẹp dữ liệu
    pets_page = client.get("/pets")
    r_del = client.post(
        f"/pets/{pet_id}/delete",
        data={"csrf_token": get_csrf(pets_page)},
        follow_redirects=False,
    )
    assert r_del.status_code == 302
    assert "E2E_Milu_Updated" not in client.get("/pets").get_data(as_text=True)
