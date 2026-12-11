"""Pytest suite for Task 11 secure_app and vulnerable_app comparison."""

import importlib.util
import sqlite3
from pathlib import Path
import pytest

TASK11_DIR = Path(__file__).resolve().parent.parent
SECURE_APP_PATH = TASK11_DIR / "secure_app" / "app.py"
VULN_APP_PATH = TASK11_DIR / "vulnerable_app" / "app.py"


def load_module(path: Path, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture()
def secure_client(tmp_path):
    db_file = tmp_path / "test_secure.db"
    mod = load_module(SECURE_APP_PATH, "secure_app_mod")
    app = mod.create_app({"TESTING": True, "DATABASE": str(db_file)})
    return app.test_client(), db_file


@pytest.fixture()
def vulnerable_client(tmp_path):
    db_file = tmp_path / "test_vulnerable.db"
    mod = load_module(VULN_APP_PATH, "vulnerable_app_mod")
    app = mod.create_vulnerable_app(str(db_file))
    app.config["TESTING"] = True
    return app.test_client(), db_file


# ---------------------------------------------------------------------------
# Secure app tests (all required Task 4 cases)
# ---------------------------------------------------------------------------


def test_valid_user_registration(secure_client):
    client, _ = secure_client
    res = client.post(
        "/register",
        json={"username": "student_01", "password": "PracticePass!99"},
    )
    assert res.status_code == 201
    assert res.get_json()["message"] == "User registered successfully."


def test_valid_login(secure_client):
    client, _ = secure_client
    client.post(
        "/register",
        json={"username": "student_01", "password": "PracticePass!99"},
    )
    res = client.post(
        "/login",
        json={"username": "student_01", "password": "PracticePass!99"},
    )
    assert res.status_code == 200
    assert res.get_json()["username"] == "student_01"


def test_incorrect_password_rejected(secure_client):
    client, _ = secure_client
    client.post(
        "/register",
        json={"username": "student_01", "password": "PracticePass!99"},
    )
    res = client.post(
        "/login",
        json={"username": "student_01", "password": "WrongPassword!1"},
    )
    assert res.status_code == 401
    assert res.get_json()["error"] == "Invalid username or password."


def test_unknown_username_returns_generic_error(secure_client):
    client, _ = secure_client
    res = client.post(
        "/login",
        json={"username": "nonexistent_user", "password": "SomePassword!1"},
    )
    assert res.status_code == 401
    assert res.get_json()["error"] == "Invalid username or password."


def test_empty_username_rejected(secure_client):
    client, _ = secure_client
    reg_res = client.post(
        "/register",
        json={"username": "", "password": "PracticePass!99"},
    )
    login_res = client.post(
        "/login",
        json={"username": "", "password": "PracticePass!99"},
    )
    assert reg_res.status_code == 400
    assert login_res.status_code == 400


def test_empty_password_rejected(secure_client):
    client, _ = secure_client
    reg_res = client.post(
        "/register",
        json={"username": "student_01", "password": ""},
    )
    login_res = client.post(
        "/login",
        json={"username": "student_01", "password": ""},
    )
    assert reg_res.status_code == 400
    assert login_res.status_code == 400


def test_invalid_username_format_rejected(secure_client):
    client, _ = secure_client
    for bad_name in ("ab", "bad user", "user' OR 1=1", "a" * 31):
        res = client.post(
            "/register",
            json={"username": bad_name, "password": "PracticePass!99"},
        )
        assert res.status_code == 400


def test_password_below_minimum_length_rejected(secure_client):
    client, _ = secure_client
    res = client.post(
        "/register",
        json={"username": "student_01", "password": "short7"},
    )
    assert res.status_code == 400
    assert "at least 8 characters" in res.get_json()["error"]


def test_oversized_password_rejected(secure_client):
    client, _ = secure_client
    res = client.post(
        "/register",
        json={"username": "student_01", "password": "x" * 129},
    )
    assert res.status_code == 400


def test_sql_injection_cannot_bypass_secure_login(secure_client):
    client, _ = secure_client
    client.post(
        "/register",
        json={"username": "student_01", "password": "PracticePass!99"},
    )
    res = client.post(
        "/login",
        json={"username": "' OR '1'='1' --", "password": "anything"},
    )
    assert res.status_code == 401
    assert res.get_json()["error"] == "Invalid username or password."


def test_passwords_not_stored_in_plain_text(secure_client):
    client, db_file = secure_client
    raw_password = "PracticePass!99"
    client.post(
        "/register",
        json={"username": "student_01", "password": raw_password},
    )
    conn = sqlite3.connect(db_file)
    try:
        row = conn.execute(
            "SELECT username, password_hash FROM users WHERE username = ?",
            ("student_01",),
        ).fetchone()
    finally:
        conn.close()

    assert row is not None
    assert row[0] == "student_01"
    assert row[1] != raw_password
    assert raw_password not in row[1]
    assert row[1].startswith(("scrypt:", "pbkdf2:"))


def test_duplicate_username_rejected_safely(secure_client):
    client, _ = secure_client
    client.post(
        "/register",
        json={"username": "student_01", "password": "PracticePass!99"},
    )
    dup = client.post(
        "/register",
        json={"username": "student_01", "password": "OtherPass!999"},
    )
    assert dup.status_code == 409


# ---------------------------------------------------------------------------
# Educational demonstration: vulnerable_app actually fails security checks
# ---------------------------------------------------------------------------


def test_vulnerable_app_demonstrates_sqli_and_plaintext(vulnerable_client):
    client, db_file = vulnerable_client
    raw_password = "UnsafeDemoPass123"
    reg = client.post(
        "/register",
        json={"username": "demo_user", "password": raw_password},
    )
    assert reg.status_code == 201

    # Demonstrates weakness 2: plain-text password stored directly in DB
    conn = sqlite3.connect(db_file)
    try:
        row = conn.execute("SELECT password FROM users WHERE username = 'demo_user'").fetchone()
    finally:
        conn.close()
    assert row[0] == raw_password

    # Demonstrates weakness 1: SQL injection bypasses login without knowing password
    sqli = client.post(
        "/login",
        json={"username": "' OR '1'='1' --", "password": "wrong"},
    )
    assert sqli.status_code == 200
    assert "Welcome" in sqli.get_json()["message"]
