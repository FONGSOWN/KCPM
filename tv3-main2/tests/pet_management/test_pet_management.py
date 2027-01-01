"""
tests/pet_management/test_pet_management.py
Bộ kiểm thử tự động toàn diện cho Luồng 2 – Pet Management.
Chạy: python -m pytest tests/pet_management/ -v
"""
import io
import re
import sqlite3

import pytest
from werkzeug.security import generate_password_hash

from app import create_app


@pytest.fixture()
def app_ctx(tmp_path):
    """Khởi tạo app với SQLite DB tạm cô lập hoàn toàn."""
    db_path = str(tmp_path / "pet_test.db")
    upload_dir = tmp_path / "uploads"
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret-pet-management",
        "DATABASE": db_path,
        "UPLOAD_FOLDER": str(upload_dir),
        "ADMIN_USERNAME": "admin_test",
        "ADMIN_PASSWORD": "AdminPass@123",
    })
    with app.app_context():
        with sqlite3.connect(db_path) as db:
            db.execute("PRAGMA foreign_keys = ON")
            pw = generate_password_hash("CustPass@123")
            # Customer A
            cur = db.execute(
                "INSERT INTO users(username, email, password_hash, full_name, role) VALUES (?,?,?,?,?)",
                ("cust_a", "custa@test.vn", pw, "Customer A", "CUSTOMER"),
            )
            cust_a_uid = cur.lastrowid
            cur = db.execute(
                "INSERT INTO customers(user_id, phone, address) VALUES (?,?,?)",
                (cust_a_uid, "0901111111", "Addr A"),
            )
            cust_a_id = cur.lastrowid

            # Customer B
            cur = db.execute(
                "INSERT INTO users(username, email, password_hash, full_name, role) VALUES (?,?,?,?,?)",
                ("cust_b", "custb@test.vn", pw, "Customer B", "CUSTOMER"),
            )
            cust_b_uid = cur.lastrowid
            cur = db.execute(
                "INSERT INTO customers(user_id, phone, address) VALUES (?,?,?)",
                (cust_b_uid, "0902222222", "Addr B"),
            )
            cust_b_id = cur.lastrowid

            # Pet thuộc Customer B để test IDOR
            cur = db.execute(
                "INSERT INTO pets(customer_id, name, species) VALUES (?,?,?)",
                (cust_b_id, "PetOfB", "Mèo"),
            )
            pet_b_id = cur.lastrowid

            # Doctor account để test RBAC
            db.execute(
                "INSERT INTO users(username, email, password_hash, full_name, role) VALUES (?,?,?,?,?)",
                ("doc_test", "doc@test.vn", pw, "BS Test", "DOCTOR"),
            )
            db.commit()
    return app, db_path, cust_a_id, pet_b_id


def get_csrf(resp):
    m = re.search(r'name="csrf_token"\s+value="([^"]+)"', resp.get_data(as_text=True))
    assert m, "Không tìm thấy csrf_token trong HTML"
    return m.group(1)


def login_as(client, username, password):
    page = client.get("/login")
    return client.post(
        "/login",
        data={"csrf_token": get_csrf(page), "username": username, "password": password},
        follow_redirects=False,
    )


def create_sample_pet(client, name="Buddy", species="Chó"):
    page = client.get("/pets/new")
    r = client.post(
        "/pets/new",
        data={
            "csrf_token": get_csrf(page),
            "name": name,
            "species": species,
            "breed": "Corgi",
            "birth_date": "2023-01-10",
            "gender": "Đực",
            "weight": "10.5",
            "medical_history": "Khỏe mạnh",
            "allergies": "Không",
        },
        follow_redirects=False,
    )
    assert r.status_code == 302
    list_page = client.get("/pets")
    m = re.search(r"/pets/(\d+)/edit", list_page.get_data(as_text=True))
    assert m
    return int(m.group(1))


# ── TC-PET-01..03: Authentication & RBAC ─────────────────────────────────

def test_tc_pet_01_anonymous_redirected(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    r = client.get("/pets", follow_redirects=False)
    assert r.status_code == 302
    assert "/login" in r.headers["Location"]


def test_tc_pet_02_customer_can_view_own_pets(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    r = client.get("/pets")
    assert r.status_code == 200
    assert "PetOfB" not in r.get_data(as_text=True)


def test_tc_pet_03_doctor_forbidden_on_pets(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "doc_test", "CustPass@123")
    assert client.get("/pets").status_code == 403
    assert client.get("/pets/new").status_code == 403


# ── TC-PET-04..13: Create Pet, Validation, BVA, CSRF, Upload ─────────────

def test_tc_pet_04_get_new_pet_form(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    r = client.get("/pets/new")
    assert r.status_code == 200
    assert get_csrf(r)


def test_tc_pet_05_create_pet_valid_full(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    pet_id = create_sample_pet(client, name="Buddy", species="Chó")
    assert pet_id > 0
    html = client.get("/pets").get_data(as_text=True)
    assert "Buddy" in html
    assert "Corgi" in html


def test_tc_pet_06_create_pet_minimal_required(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    r = client.post(
        "/pets/new",
        data={"csrf_token": get_csrf(page), "name": "Miu", "species": "Mèo"},
        follow_redirects=False,
    )
    assert r.status_code == 302
    assert "Miu" in client.get("/pets").get_data(as_text=True)


def test_tc_pet_07_create_pet_missing_required(app_ctx):
    app, db_path, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    r = client.post(
        "/pets/new",
        data={"csrf_token": get_csrf(page), "name": "", "species": ""},
        follow_redirects=False,
    )
    assert r.status_code == 200
    assert "Tên và loài thú cưng là bắt buộc." in r.get_data(as_text=True)


def test_tc_pet_08_bva_name_over_100_chars(app_ctx):
    app, db_path, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    long_name = "A" * 150
    r = client.post(
        "/pets/new",
        data={"csrf_token": get_csrf(page), "name": long_name, "species": "Chó"},
        follow_redirects=False,
    )
    assert r.status_code == 302
    with sqlite3.connect(db_path) as db:
        saved = db.execute("SELECT name FROM pets WHERE species='Chó' ORDER BY id DESC LIMIT 1").fetchone()[0]
    assert len(saved) == 100


def test_tc_pet_09_bva_negative_weight_observation(app_ctx):
    """Kiểm tra hành vi thực tế khi nhập weight = -5 (ghi nhận nếu backend chưa chặn)."""
    app, db_path, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    r = client.post(
        "/pets/new",
        data={"csrf_token": get_csrf(page), "name": "NegWeight", "species": "Chó", "weight": "-5"},
        follow_redirects=False,
    )
    # Nếu backend chưa validate weight > 0, r.status_code == 302 (bug thực tế được ghi nhận).
    assert r.status_code == 200, "BUG-PET-01: Backend chấp nhận cân nặng âm (-5) mà không báo lỗi validation!"


def test_tc_pet_10_create_pet_invalid_csrf(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    r = client.post(
        "/pets/new",
        data={"csrf_token": "invalid-token", "name": "Hacker", "species": "Mèo"},
        follow_redirects=False,
    )
    assert r.status_code == 400


def test_tc_pet_11_upload_valid_png(app_ctx):
    app, db_path, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    png_bytes = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
    r = client.post(
        "/pets/new",
        data={
            "csrf_token": get_csrf(page),
            "name": "PhotoPet",
            "species": "Mèo",
            "image": (io.BytesIO(png_bytes), "cat.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=False,
    )
    assert r.status_code == 302
    with sqlite3.connect(db_path) as db:
        img_path = db.execute("SELECT image_path FROM pets WHERE name='PhotoPet'").fetchone()[0]
    assert img_path and img_path.startswith("uploads/pets/") and img_path.endswith(".png")


def test_tc_pet_12_upload_invalid_extension_rejected(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    r = client.post(
        "/pets/new",
        data={
            "csrf_token": get_csrf(page),
            "name": "BadFile",
            "species": "Chó",
            "image": (io.BytesIO(b"MZ..."), "malware.exe"),
        },
        content_type="multipart/form-data",
        follow_redirects=False,
    )
    assert r.status_code == 200
    assert "Chỉ chấp nhận ảnh định dạng PNG, JPG, JPEG hoặc WEBP." in r.get_data(as_text=True)


def test_tc_pet_13_upload_over_5mb_rejected(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    page = client.get("/pets/new")
    big_data = b"0" * (5 * 1024 * 1024 + 1024)
    r = client.post(
        "/pets/new",
        data={
            "csrf_token": get_csrf(page),
            "name": "BigImg",
            "species": "Chó",
            "image": (io.BytesIO(big_data), "big.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=False,
    )
    assert r.status_code == 413


# ── TC-PET-14..17: Update Pet & IDOR ─────────────────────────────────────

def test_tc_pet_14_15_16_update_pet_flow(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    pet_id = create_sample_pet(client, name="BeforeEdit", species="Chó")

    # TC-PET-14: GET edit form
    edit_page = client.get(f"/pets/{pet_id}/edit")
    assert edit_page.status_code == 200
    token = get_csrf(edit_page)

    # TC-PET-15: POST valid update
    r_ok = client.post(
        f"/pets/{pet_id}/edit",
        data={"csrf_token": token, "name": "AfterEdit", "species": "Chó", "weight": "13.2"},
        follow_redirects=False,
    )
    assert r_ok.status_code == 302
    assert "AfterEdit" in client.get("/pets").get_data(as_text=True)

    # TC-PET-16: POST missing name
    edit_page2 = client.get(f"/pets/{pet_id}/edit")
    r_bad = client.post(
        f"/pets/{pet_id}/edit",
        data={"csrf_token": get_csrf(edit_page2), "name": "", "species": "Chó"},
        follow_redirects=False,
    )
    assert r_bad.status_code == 200


def test_tc_pet_17_idor_and_nonexistent_pet(app_ctx):
    app, _, _, pet_b_id = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    assert client.get(f"/pets/{pet_b_id}/edit").status_code == 404
    assert client.get("/pets/999999/edit").status_code == 404


# ── TC-PET-18..21: Vaccinations ──────────────────────────────────────────

def test_tc_pet_18_19_20_vaccinations_flow(app_ctx):
    app, *_ = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    pet_id = create_sample_pet(client, name="VaccPet", species="Chó")

    # TC-PET-18: GET vaccinations
    v_page = client.get(f"/pets/{pet_id}/vaccinations")
    assert v_page.status_code == 200
    token = get_csrf(v_page)

    # TC-PET-19: POST valid vaccination
    r_ok = client.post(
        f"/pets/{pet_id}/vaccinations",
        data={
            "csrf_token": token,
            "vaccine_name": "Rabies",
            "vaccinated_on": "2026-01-15",
            "due_on": "2027-01-15",
            "note": "Batch #1",
        },
        follow_redirects=False,
    )
    assert r_ok.status_code == 302
    assert "Rabies" in client.get(f"/pets/{pet_id}/vaccinations").get_data(as_text=True)

    # TC-PET-20: POST missing required fields
    v_page2 = client.get(f"/pets/{pet_id}/vaccinations")
    r_bad = client.post(
        f"/pets/{pet_id}/vaccinations",
        data={"csrf_token": get_csrf(v_page2), "vaccine_name": "", "vaccinated_on": ""},
        follow_redirects=False,
    )
    assert r_bad.status_code == 200


def test_tc_pet_21_doctor_cannot_access_vaccinations_route(app_ctx):
    app, _, _, pet_b_id = app_ctx
    client = app.test_client()
    login_as(client, "doc_test", "CustPass@123")
    r = client.get(f"/pets/{pet_b_id}/vaccinations")
    assert r.status_code == 403


# ── TC-PET-22..24: Delete Pet ────────────────────────────────────────────

def test_tc_pet_22_23_24_delete_pet_flow(app_ctx):
    app, db_path, _, pet_b_id = app_ctx
    client = app.test_client()
    login_as(client, "cust_a", "CustPass@123")
    pet_id = create_sample_pet(client, name="ToDelete", species="Mèo")

    # Add vaccination to verify cascade delete
    v_page = client.get(f"/pets/{pet_id}/vaccinations")
    client.post(
        f"/pets/{pet_id}/vaccinations",
        data={"csrf_token": get_csrf(v_page), "vaccine_name": "3-in-1", "vaccinated_on": "2026-01-01"},
    )

    # TC-PET-22: Invalid CSRF
    r_csrf = client.post(f"/pets/{pet_id}/delete", data={"csrf_token": "bad"})
    assert r_csrf.status_code == 400

    # TC-PET-23: Non-existent & IDOR
    list_page = client.get("/pets")
    token = get_csrf(list_page)
    assert client.post("/pets/999999/delete", data={"csrf_token": token}).status_code == 404
    assert client.post(f"/pets/{pet_b_id}/delete", data={"csrf_token": token}).status_code == 404

    # TC-PET-24: Valid delete + cascade check
    r_del = client.post(f"/pets/{pet_id}/delete", data={"csrf_token": token}, follow_redirects=False)
    assert r_del.status_code == 302
    assert "ToDelete" not in client.get("/pets").get_data(as_text=True)
    with sqlite3.connect(db_path) as db:
        assert db.execute("SELECT COUNT(*) FROM pets WHERE id=?", (pet_id,)).fetchone()[0] == 0
        assert db.execute("SELECT COUNT(*) FROM vaccinations WHERE pet_id=?", (pet_id,)).fetchone()[0] == 0
