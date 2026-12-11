# Task 11 – Security Review of AI Code

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 11 – Security Review of AI Code  
**Technologies:** Python 3, Flask, SQLite, Werkzeug, pytest

> **Educational Example Only — Not Production-Ready:**  
> This project is a local learning exercise demonstrating common security flaws in unreviewed AI-generated code and how to fix them. It is **not** a complete production authentication system (for example, it does not implement HTTPS/TLS, rate limiting, CSRF protection, session cookies, or account lockout). Never deploy `vulnerable_app/app.py`, and do not use real accounts, passwords, or personal data.

---

## 1. Task Objective

1. Inspect an intentionally vulnerable Flask + SQLite login backend (`vulnerable_app/app.py`) containing SQL injection, plain-text password storage, and missing server-side validation.
2. Document the security issues, code evidence, and risks in [`SECURITY_REVIEW.md`](SECURITY_REVIEW.md).
3. Build a corrected backend (`secure_app/app.py`) using SQLite parameterized queries, Werkzeug password hashing, server-side input validation, safe error messages, and environment-based configuration, explained in [`FIXES_EXPLAINED.md`](FIXES_EXPLAINED.md).
4. Write and run automated `pytest` tests (`tests/test_app.py`) verifying both secure behavior and that the vulnerable version demonstrates the flaws.

---

## 2. Project Structure

```text
Task 11/
├── README.md                  # Task overview, setup, and usage guide (this file)
├── SECURITY_REVIEW.md         # Detailed findings, code evidence, and risk analysis
├── FIXES_EXPLAINED.md         # Before-and-after code fixes and security rationale
├── requirements.txt           # Flask, Werkzeug, and pytest dependencies
├── vulnerable_app/
│   └── app.py                 # INTENTIONALLY VULNERABLE example (DO NOT DEPLOY)
├── secure_app/
│   └── app.py                 # Corrected educational Flask + SQLite backend
├── tests/
│   └── test_app.py            # Automated pytest security and functional tests
└── screenshots/
    └── task11_test_output.png # VS Code terminal proof of pytest execution
```

---

## 3. Requirements

- **Python 3.10+** (verified on Python `3.13.1`)
- Dependencies in [`requirements.txt`](requirements.txt): `flask>=3.0`, `werkzeug>=3.0`, `pytest>=8.0`

---

## 4. Installation & Virtual Environment Setup

Navigate into the `Task 11` folder first:

```powershell
cd "Task 11"
```

### Windows (PowerShell / Command Prompt)

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## 5. How to Run the Secure App

With `.venv` activated inside `Task 11`:

```powershell
python secure_app/app.py
```

By default, the server listens locally on `http://127.0.0.1:5000` (configurable via `FLASK_HOST`, `FLASK_PORT`, and `TASK11_DB_PATH` environment variables; no secrets are hardcoded).

Available endpoints:
- `GET /` — health/status message
- `POST /register` — JSON `{"username": "...", "password": "..."}`
- `POST /login` — JSON `{"username": "...", "password": "..."}`

*(Do **not** deploy `vulnerable_app/app.py` or expose either educational demo to the public internet.)*

---

## 6. How to Run Tests

With `.venv` activated inside `Task 11`:

```powershell
python -m pytest -v
```

---

## Test Execution Output

![Task 11 Test Output](screenshots/task11_test_output.png)

This screenshot provides visual evidence of the Task 11 test execution inside the activated virtual environment (`E:\ai\Task 11\.venv`). Running `python -m pytest -v` collected 13 tests from `tests/test_app.py`, and all 13 passed (`13 passed in 2.06s`) with zero errors or failures.

---

## 7. Security Features Implemented in `secure_app/app.py`

- **Parameterized SQLite Queries (`?`):** Prevents SQL injection on both `/register` and `/login` so payloads like `' OR '1'='1' --` are treated strictly as literal data.
- **Salted Password Hashing (`werkzeug.security`):** Stores one-way hashes via `generate_password_hash()` in `password_hash` and verifies logins with `check_password_hash()`; plain-text passwords are never saved.
- **Server-Side Input Validation:** Checks types, required non-empty fields, username format (`^[A-Za-z0-9_.-]{3,30}$` on registration), and password length (`8–128` characters on registration; bounded lengths on login).
- **Safe Error Handling & Environment Config:** Returns generic `"Invalid username or password."` (`401`) without leaking whether a username exists, hides raw SQLite errors (`500`), and reads optional config from environment variables without hardcoded secrets.

---

## 8. What I Learned

- **AI-generated starter code often skips security:** Working demo code can hide severe vulnerabilities like SQL injection (`f"SELECT ... '{username}'"`) and plain-text password storage.
- **Parameterized queries stop SQL injection at the root:** Separating SQL structure from bound data prevents attacker input from altering query logic.
- **Passwords must always be salted and hashed:** `generate_password_hash` and `check_password_hash` protect stored credentials even if a database file is read.
- **Validation must happen on the server + tests prove behavior:** Automated `pytest` tests for empty inputs, short/oversized inputs, SQL injection payloads, and raw database inspection give concrete evidence instead of assumptions.

---

## 9. Related Documentation

- Vulnerability analysis: [`SECURITY_REVIEW.md`](SECURITY_REVIEW.md)
- Detailed fixes & before/after examples: [`FIXES_EXPLAINED.md`](FIXES_EXPLAINED.md)
