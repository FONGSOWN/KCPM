"""Kiểm thử luồng đặt lịch khám (TV3). Chạy: python -m pytest tests/appointment -v"""
import sqlite3
from datetime import date, datetime, timedelta

import pytest

import app as app_module
from app import create_app

DAY = (date.today() + timedelta(days=40)).isoformat()
PENDING, CONFIRMED, DONE, CANCELLED = "Chờ duyệt", "Đã xác nhận", "Đã hoàn thành", "Đã hủy"


class Env:
    def __init__(self, tmp_path):
        self.db = str(tmp_path / "t.db")
        self.app = create_app({"TESTING": True, "SECRET_KEY": "test", "DATABASE": self.db,
                               "ADMIN_USERNAME": "tester", "ADMIN_PASSWORD": "safe-pass-123",
                               "DOCTOR_DEFAULT_PASSWORD": "Doctor@123"})
        self.doctor, self.doctor2 = [r[0] for r in self.q("SELECT id FROM users WHERE role='DOCTOR' ORDER BY id LIMIT 2")]
        for doc in (self.doctor, self.doctor2):
            self.q("INSERT OR REPLACE INTO doctor_schedules(doctor_id,schedule_date,shift) VALUES (?,?,'Cả ngày')", doc, DAY)
        self.service = self.q("SELECT id FROM services LIMIT 1")[0][0]
        self.a, self.pet_a = self.customer("khach_a")
        self.b, self.pet_b = self.customer("khach_b")

    def q(self, sql, *args):
        con = sqlite3.connect(self.db)
        try:
            with con:
                return con.execute(sql, args).fetchall()
        finally:
            con.close()

    def post(self, client, url, **data):
        client.get("/dich-vu")
        with client.session_transaction() as s:
            token = s["csrf_token"]
        return client.post(url, data={"csrf_token": token, **data})

    def login(self, username, password):
        client = self.app.test_client()
        self.post(client, "/login", username=username, password=password)
        return client

    def customer(self, name):
        self.post(self.app.test_client(), "/register", full_name=name, username=name,
                  email=f"{name}@example.com", phone="0900000000", password="Test@12345")
        client = self.login(name, "Test@12345")
        self.post(client, "/pets/new", name=f"pet_{name}", species="Chó")
        return client, self.q("SELECT id FROM pets WHERE name=?", f"pet_{name}")[0][0]

    def book(self, client=None, pet=None, **over):
        data = dict(pet_id=pet or self.pet_a, doctor_id=self.doctor, service_id=self.service,
                    appointment_date=DAY, time_slot="09:00")
        data.update(over)
        return self.post(client or self.a, "/dat-lich", **data)

    def rows(self):
        return self.q("SELECT id,status,appointment_date,time_slot,doctor_id,customer_id FROM appointments ORDER BY id")

    def slots(self, day=DAY):
        return self.a.get(f"/api/slots?doctor_id={self.doctor}&date={day}").get_json()["slots"]


@pytest.fixture()
def env(tmp_path):
    return Env(tmp_path)


# ── Positive ──
def test_001_book_valid(env):
    r = env.book()
    assert r.status_code == 302 and r.headers["Location"].endswith("appointments")
    assert env.rows()[0][1:4] == (PENDING, DAY, "09:00")


def test_002_booked_slot_hidden(env):
    assert "09:00" in env.slots()
    env.book()
    assert "09:00" not in env.slots()


def test_003_history_shows_own(env):
    env.book()
    assert "pet_khach_a" in env.a.get("/appointments").get_data(as_text=True)


def test_004_doctor_notified(env):
    env.book()
    assert env.q("SELECT COUNT(*) FROM notifications WHERE user_id=?", env.doctor)[0][0] == 1


def test_005_cancel(env):
    env.book()
    env.post(env.a, f"/appointments/{env.rows()[0][0]}/cancel")
    assert env.rows()[0][1] == CANCELLED
    assert "09:00" in env.slots()


def test_006_reschedule(env):
    env.book()
    env.post(env.a, f"/appointments/{env.rows()[0][0]}/reschedule", appointment_date=DAY, time_slot="10:00")
    assert env.rows()[0][3] == "10:00"


# ── Negative ──
@pytest.mark.parametrize("over", [
    {"appointment_date": (date.today() - timedelta(days=1)).isoformat()},
    {"appointment_date": "abc"},
    {"service_id": 999999},
    {"doctor_id": 999999},
    {"time_slot": ""},
    {"time_slot": "12:00"},
    {"pet_id": ""},
], ids=["007_past_date", "008_bad_date", "009_bad_service", "010_bad_doctor",
        "011_no_slot", "012_slot_outside", "013_no_pet"])
def test_invalid_input_rejected(env, over):
    env.book(**over)
    assert env.rows() == []


def test_014_no_doctor(env):
    """FR-20: phải chọn bác sĩ."""
    env.book(doctor_id="", time_slot="09:00")
    assert env.rows() == []


def test_015_no_doctor_invalid_slot(env):
    """FR-20/FR-21: giờ ngoài khung khám không được lưu."""
    env.book(doctor_id="", time_slot="23:45")
    assert env.rows() == []


def test_016_missing_csrf(env):
    assert env.a.post("/dat-lich", data={}).status_code == 400


# ── Boundary ──
@pytest.mark.parametrize("slot", ["08:00", "16:00"], ids=["017_first", "018_last"])
def test_boundary_slot(env, slot):
    env.book(time_slot=slot)
    assert len(env.rows()) == 1


@pytest.mark.parametrize("minute,expected", [(0, CANCELLED), (1, PENDING)],
                         ids=["019_cancel_exactly_4h", "020_cancel_under_4h"])
def test_cancel_time_limit(env, monkeypatch, minute, expected):
    """Luật 4 giờ có trong source, chưa có trong SRS. Cố định đồng hồ lúc 06:00 / 06:01."""
    env.book()
    appt = env.rows()[0][0]

    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            d = date.fromisoformat(DAY)
            return cls(d.year, d.month, d.day, 5, minute)

    env.q("UPDATE appointments SET time_slot='09:00' WHERE id=?", appt)
    monkeypatch.setattr(app_module, "datetime", Clock)
    env.post(env.a, f"/appointments/{appt}/cancel")
    assert env.rows()[0][1] == expected


# ── Conflict ──
def test_021_same_doctor_same_slot(env):
    env.book()
    env.book(env.b, env.pet_b)
    assert len(env.rows()) == 1


def test_022_other_doctor_same_slot(env):
    env.book()
    env.book(env.b, env.pet_b, doctor_id=env.doctor2)
    assert len(env.rows()) == 2


def test_023_same_pet_two_doctors(env):
    """Một thú cưng không thể khám hai nơi cùng giờ (đề xuất, SRS chưa nêu rõ)."""
    env.book()
    env.book(doctor_id=env.doctor2)
    assert len(env.rows()) == 1


def test_024_reschedule_into_busy_slot(env):
    env.book()
    env.book(env.b, env.pet_b, time_slot="10:00")
    env.post(env.b, f"/appointments/{env.rows()[1][0]}/reschedule", appointment_date=DAY, time_slot="09:00")
    assert env.rows()[1][3] == "10:00"


def test_025_unique_index(env):
    env.book()
    with pytest.raises(sqlite3.IntegrityError):
        env.q("INSERT INTO appointments(full_name,phone,pet_name,appointment_date,service,doctor_id,time_slot) "
              "VALUES ('x','0900000000','x',?,'x',?,'09:00')", DAY, env.doctor)


# ── Phân quyền ──
def test_026_guest_cannot_cancel(env):
    env.book()
    r = env.post(env.app.test_client(), f"/appointments/{env.rows()[0][0]}/cancel")
    assert "/login" in r.headers["Location"] and env.rows()[0][1] == PENDING


@pytest.mark.parametrize("action", ["cancel", "reschedule"], ids=["027_cancel", "028_reschedule"])
def test_other_customer_forbidden(env, action):
    env.book()
    r = env.post(env.b, f"/appointments/{env.rows()[0][0]}/{action}", appointment_date=DAY, time_slot="10:00")
    assert r.status_code == 403 and env.rows()[0][1:4] == (PENDING, DAY, "09:00")


def test_029_other_customers_pet(env):
    assert env.book(env.b, env.pet_a).status_code == 404
    assert env.rows() == []


def test_030_customer_cannot_use_admin_form(env):
    assert env.a.get("/admin/appointments/new").status_code == 403


def test_031_cannot_cancel_completed(env):
    env.book()
    appt = env.rows()[0][0]
    env.q("UPDATE appointments SET status=? WHERE id=?", DONE, appt)
    env.post(env.a, f"/appointments/{appt}/cancel")
    assert env.rows()[0][1] == DONE


# ── Admin (FR-25, FR-24) và E2E ──
def admin_create(env, **over):
    admin = env.login("tester", "safe-pass-123")
    data = dict(full_name="khach_a", phone="0900000000", pet_name="pet_khach_a", appointment_date=DAY,
                service="Khám sức khỏe", doctor_id=env.doctor, time_slot="14:00", status=PENDING)
    data.update(over)
    env.post(admin, "/admin/appointments/new", **data)


def test_032_admin_create_visible_to_customer(env):
    admin_create(env)
    assert "pet_khach_a" in env.a.get("/appointments").get_data(as_text=True)


def test_033_admin_create_notifies_doctor(env):
    admin_create(env)
    assert env.q("SELECT COUNT(*) FROM notifications WHERE user_id=?", env.doctor)[0][0] == 1


def test_034_admin_invalid_date(env):
    admin_create(env, appointment_date="abc")
    assert env.rows() == []


def test_035_e2e_book_then_approve(env):
    env.book()
    admin = env.login("tester", "safe-pass-123")
    env.post(admin, f"/cashier/appointments/{env.rows()[0][0]}/approve")
    assert env.rows()[0][1] == CONFIRMED


def test_036_e2e_exam_and_invoice(env):
    """Đặt lịch -> duyệt -> bác sĩ khám -> lập hóa đơn."""
    env.book()
    appt = env.rows()[0][0]
    admin = env.login("tester", "safe-pass-123")
    env.post(admin, f"/cashier/appointments/{appt}/approve")
    username = env.q("SELECT username FROM users WHERE id=?", env.doctor)[0][0]
    doctor = env.login(username, "Doctor@123")
    env.post(doctor, f"/doctor/exams/{appt}", symptoms="ho", diagnosis="viêm họng")
    assert env.rows()[0][1] == DONE
    env.post(admin, f"/cashier/invoices/new/{appt}", medicine_fee="50000", payment_method="Tiền mặt")
    price = env.q("SELECT price FROM services WHERE id=?", env.service)[0][0]
    assert env.q("SELECT total_amount FROM invoices WHERE appointment_id=?", appt) == [(price + 50000,)]


def test_037_rebook_cancelled_slot(env):
    env.book()
    env.post(env.a, f"/appointments/{env.rows()[0][0]}/cancel")
    env.book(env.b, env.pet_b)
    assert [r[1] for r in env.rows()] == [CANCELLED, PENDING]
