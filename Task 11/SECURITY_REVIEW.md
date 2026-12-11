# Security Review Report (`SECURITY_REVIEW.md`)

**Reviewed File:** [`vulnerable_app/app.py`](vulnerable_app/app.py) *(Intentionally Vulnerable Educational Example — DO NOT DEPLOY)*  
**Stack:** Python 3, Flask, SQLite

---

## 1. Review Objective

Examine an intentionally vulnerable AI-style Flask login backend to locate security weaknesses, document code-level evidence and impact, and explain why AI-generated code must always go through human security review before use.

---

## 2. Security Weaknesses Found

### Finding 1: SQL Injection (Critical)

- **Where it is possible:**
  - `/register` (`vulnerable_app/app.py`, lines 52–56):
    ```python
    query = (
        f"INSERT INTO users (username, password) "
        f"VALUES ('{username}', '{password}')"
    )
    conn.execute(query)
    ```
  - `/login` (`vulnerable_app/app.py`, lines 75–79):
    ```python
    query = (
        f"SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    user = conn.execute(query).fetchone()
    ```
- **Why it is vulnerable:** Untrusted `username` and `password` values from the HTTP request are interpolated directly into SQL strings using Python f-strings. Characters such as `'` break out of the SQL string literal and alter the query structure.
- **Demonstrated impact:** Submitting `username = "' OR '1'='1' --"` with any password turns the `/login` query into a tautology (`WHERE username = '' OR '1'='1' -- ...`), bypassing authentication and logging in without knowing a valid password (verified in `tests/test_app.py::test_vulnerable_app_demonstrates_sqli_and_plaintext`). In other contexts, SQL injection can also read, modify, or corrupt database records.

---

### Finding 2: Plain-Text Password Storage and Comparison (High / Critical)

- **Where it is possible:**
  - Database schema (`lines 30–34`): stores a raw `password TEXT NOT NULL` column.
  - `/register` (`lines 52–56`): inserts the raw `password` directly into SQLite without hashing.
  - `/login` (`lines 75–79`): compares `password = '{password}'` directly in SQL.
- **Why it is dangerous:** Anyone with read access to the database file (`vulnerable_users.db`), backups, logs, or SQL injection results immediately sees every user's exact password. Because many people reuse passwords across services, a single database leak can compromise accounts elsewhere.
- **Demonstrated impact:** Verified in `tests/test_app.py`: reading the SQLite `users` table directly reveals the exact string `"UnsafeDemoPass123"`.

---

### Finding 3: Missing Server-Side Input Validation (Medium / High)

- **Where it is possible:**
  - `/register` (`lines 43–45`) and `/login` (`lines 66–68`):
    ```python
    data = request.get_json(silent=True) or request.form
    username = data.get("username", "")
    password = data.get("password", "")
    ```
- **What is missing:**
  - No type check verifying `username` and `password` are strings (e.g., JSON could pass integers, lists, or `null`).
  - No check for empty strings (`""`) or whitespace-only usernames (`"   "`).
  - No minimum or maximum length limits (accepts 1-character passwords or multi-megabyte strings).
  - No allowed-character rules for usernames (accepts spaces, quotes, and SQL metacharacters).
- **Possible impact:** Empty accounts can be created, weak 1-character passwords are accepted, oversized payloads can waste CPU/storage, and malformed inputs reach the database layer unchecked.

---

### Finding 4: Unsafe Error Disclosure (Low / Medium)

- **Where it is possible:**
  - `/register` (`line 60`) and `/login` (`line 84`): `return jsonify({"error": str(exc)}), ...`
- **Why it is risky:** Returning raw `sqlite3.Error` text exposes internal database table/column details and SQL syntax hints to attackers.

---

## 3. Why AI-Generated Code Must Never Be Trusted Without Review

1. **AI optimizes for the "happy path":** Prompts like *"write a quick Flask login"* often produce minimal snippets that work for valid demo inputs while skipping security controls.
2. **Training data includes legacy insecure patterns:** AI models have seen millions of tutorial snippets using string concatenation (`f"SELECT ... '{user}'"`) and plain-text demo columns.
3. **No awareness of your threat model:** An AI tool does not automatically enforce your password policy, input rules, or safe error-handling requirements unless explicitly asked and verified.
4. **Functional tests alone miss security flaws:** A vulnerable app can still pass a *"valid login works"* check while failing basic security checks—which is why dedicated security reviews and negative tests (like SQL injection tests) are essential.
