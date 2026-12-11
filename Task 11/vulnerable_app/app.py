"""INTENTIONALLY VULNERABLE FLASK LOGIN BACKEND — EDUCATIONAL USE ONLY.

WARNING:
This file demonstrates three critical security weaknesses commonly found in
unreviewed AI-generated starter code:
1. SQL injection via unsafe string concatenation.
2. Plain-text password storage and comparison.
3. Missing server-side input validation.

DO NOT deploy this code or use it with real accounts or passwords.
"""

import os
import sqlite3
from flask import Flask, jsonify, request


def create_vulnerable_app(database_path: str | None = None) -> Flask:
    """Create the intentionally vulnerable educational Flask app."""
    app = Flask(__name__)
    db_path = database_path or os.path.join(
        os.path.dirname(__file__), "vulnerable_users.db"
    )
    app.config["DATABASE"] = db_path

    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()

    @app.post("/register")
    def register():
        data = request.get_json(silent=True) or request.form
        username = data.get("username", "")
        password = data.get("password", "")

        # VULNERABLE: Missing input validation (accepts empty/malformed values).
        # VULNERABLE: Stores password in plain text.
        # VULNERABLE: Unsafe SQL string concatenation allows SQL injection.
        conn = sqlite3.connect(app.config["DATABASE"])
        try:
            query = (
                f"INSERT INTO users (username, password) "
                f"VALUES ('{username}', '{password}')"
            )
            conn.execute(query)
            conn.commit()
            return jsonify({"message": "User registered (vulnerable mode)."}), 201
        except sqlite3.Error as exc:
            return jsonify({"error": str(exc)}), 400
        finally:
            conn.close()

    @app.post("/login")
    def login():
        data = request.get_json(silent=True) or request.form
        username = data.get("username", "")
        password = data.get("password", "")

        # VULNERABLE: Unsafe SQL string concatenation allows authentication bypass
        # (e.g., username = "' OR '1'='1' --").
        # VULNERABLE: Compares plain-text passwords directly in SQL.
        conn = sqlite3.connect(app.config["DATABASE"])
        try:
            query = (
                f"SELECT id, username FROM users "
                f"WHERE username = '{username}' AND password = '{password}'"
            )
            user = conn.execute(query).fetchone()
            if user:
                return jsonify({"message": f"Welcome, {user[1]}!"}), 200
            return jsonify({"error": "Invalid credentials."}), 401
        except sqlite3.Error as exc:
            return jsonify({"error": str(exc)}), 500
        finally:
            conn.close()

    return app


if __name__ == "__main__":
    # Educational local demonstration only; do not expose publicly.
    app = create_vulnerable_app()
    app.run(host="127.0.0.1", port=5001, debug=False)
