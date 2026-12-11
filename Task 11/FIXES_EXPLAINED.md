# Security Fixes Explained (`FIXES_EXPLAINED.md`)

**Insecure Reference:** [`vulnerable_app/app.py`](vulnerable_app/app.py)  
**Fixed Reference:** [`secure_app/app.py`](secure_app/app.py)

---

## 1. Fix 1 – Preventing SQL Injection with Parameterized Queries

### Insecure Approach
```python
# vulnerable_app/app.py (UNSAFE)
query = (
    f"SELECT id, username FROM users "
    f"WHERE username = '{username}' AND password = '{password}'"
)
user = conn.execute(query).fetchone()
```

### Secure Approach
```python
# secure_app/app.py (SAFE)
row = conn.execute(
    "SELECT id, username, password_hash FROM users WHERE username = ?",
    (username,),
).fetchone()
```

### Why This Fix Works
With SQLite parameterized queries (`?` placeholders), the SQL command is compiled separately from the `(username,)` parameter tuple. Even if a user submits `"' OR '1'='1' --"`, SQLite treats the entire string as an ordinary literal value to match against `username`, never as executable SQL syntax. Authentication bypass via SQL injection becomes impossible on that query.

---

## 2. Fix 2 – Hashing Passwords with Werkzeug Instead of Plain Text

### Insecure Approach
```python
# vulnerable_app/app.py (UNSAFE)
query = f"INSERT INTO users (username, password) VALUES ('{username}', '{password}')"
```

### Secure Approach
```python
# secure_app/app.py (SAFE)
from werkzeug.security import check_password_hash, generate_password_hash

# During registration:
password_hash = generate_password_hash(password)
conn.execute(
    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
    (username, password_hash),
)

# During login:
if row is None or not check_password_hash(row["password_hash"], password):
    return jsonify({"error": "Invalid username or password."}), 401
```

### Why This Fix Works
- `generate_password_hash()` automatically adds a random cryptographic **salt** and runs a slow key-derivation function (`scrypt` or `pbkdf2`), producing a one-way salted hash stored in `password_hash`.
- Even if two users choose the same password, their stored hashes look completely different, and the original plain-text password is never written to SQLite.
- `check_password_hash()` verifies a login attempt against the stored salted hash safely without ever decrypting or storing plain text.

---

## 3. Fix 3 – Server-Side Input Validation & Safe Error Handling

### Insecure Approach
```python
# vulnerable_app/app.py (UNSAFE)
username = data.get("username", "")
password = data.get("password", "")
# Proceeds straight to SQLite with no checks; leaks str(exc) on error.
```

### Secure Approach
```python
# secure_app/app.py (SAFE)
USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{3,30}$")
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128


def validate_registration(username: object, password: object) -> str | None:
    if not isinstance(username, str) or not isinstance(password, str):
        return "Username and password must be text values."
    if not username:
        return "Username is required."
    if not USERNAME_PATTERN.fullmatch(username):
        return (
            "Username must be 3-30 characters using only letters, numbers, "
            "dots, underscores, or hyphens."
        )
    if not password:
        return "Password is required."
    if len(password) < MIN_PASSWORD_LENGTH:
        return f"Password must be at least {MIN_PASSWORD_LENGTH} characters long."
    if len(password) > MAX_PASSWORD_LENGTH:
        return f"Password must not exceed {MAX_PASSWORD_LENGTH} characters."
    return None
```

### Why This Fix Works
- **Server-side enforcement:** Anyone can bypass HTML/JavaScript frontend checks using `curl` or Python scripts, so validation must always run on the server.
- **Type, length, and format checks:** Rejects non-string JSON values, empty strings, short weak passwords (`< 8`), oversized inputs (`> 128` chars to protect hashing performance), and malformed usernames.
- **Safe, non-enumerating errors:** On `/login`, both an unknown username and a wrong password return the exact same HTTP `401` message (`"Invalid username or password."`), and raw `sqlite3.Error` internals are never sent back to clients.
- **Environment-safe configuration:** `TASK11_DB_PATH`, `FLASK_SECRET_KEY`, `FLASK_HOST`, and `FLASK_PORT` are read from environment variables instead of hardcoding secrets.

---

## 4. Why AI-Generated Code Needs Human Security Review

AI assistants accelerate coding, but they do not take responsibility for vulnerabilities. Reviewing AI output for **injection risks**, **data protection (hashing)**, **server-side validation**, **error leakage**, and **hardcoded secrets**—and backing those checks with negative `pytest` tests—is what turns a quick AI draft into safe software.
