"""Secure educational Flask login backend (local practice example only).

Demonstrates SQLite parameterized queries, Werkzeug password hashing, and
server-side input validation. Intended for learning security concepts, not
as a complete production authentication system.
"""

import os
import re
import sqlite3
from flask import Flask, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{3,30}$")
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 128
MAX_LOGIN_USERNAME_LENGTH = 128


def validate_registration(username: object, password: object) -> str | None:
    """Validate registration fields and return an error message or None."""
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


def validate_login(username: object, password: object) -> str | None:
    """Validate login fields before querying the database."""
    if not isinstance(username, str) or not isinstance(password, str):
        return "Username and password must be text values."
    if not username.strip():
        return "Username is required."
    if len(username) > MAX_LOGIN_USERNAME_LENGTH:
        return "Invalid username or password."
    if not password:
        return "Password is required."
    if len(password) > MAX_PASSWORD_LENGTH:
        return "Invalid username or password."
    return None


def get_db_connection(database_path: str) -> sqlite3.Connection:
    """Open a SQLite connection with row access by column name."""
    conn = sqlite3.connect(database_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(database_path: str) -> None:
    """Create the users table if it does not already exist."""
    conn = get_db_connection(database_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def create_app(test_config: dict | None = None) -> Flask:
    """Application factory for the secure educational login backend."""
    app = Flask(__name__)

    default_db = os.environ.get(
        "TASK11_DB_PATH",
        os.path.join(os.path.dirname(__file__), "secure_users.db"),
    )
    app.config["DATABASE"] = default_db

    secret_key = os.environ.get("FLASK_SECRET_KEY")
    if secret_key:
        app.config["SECRET_KEY"] = secret_key

    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])

    @app.get("/")
    def index():
        return jsonify({"status": "ok", "message": "Secure educational login backend."}), 200

    @app.post("/register")
    def register():
        data = request.get_json(silent=True)
        if data is None:
            data = request.form
        if not isinstance(data, dict) and not hasattr(data, "get"):
            return jsonify({"error": "Invalid request payload."}), 400

        username = data.get("username")
        password = data.get("password")

        validation_error = validate_registration(username, password)
        if validation_error:
            return jsonify({"error": validation_error}), 400

        password_hash = generate_password_hash(password)
        conn = get_db_connection(app.config["DATABASE"])
        try:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
            conn.commit()
            return jsonify({"message": "User registered successfully."}), 201
        except sqlite3.IntegrityError:
            return jsonify({"error": "Username is already taken."}), 409
        except sqlite3.Error:
            return jsonify({"error": "Unable to complete registration right now."}), 500
        finally:
            conn.close()

    @app.post("/login")
    def login():
        data = request.get_json(silent=True)
        if data is None:
            data = request.form
        if not isinstance(data, dict) and not hasattr(data, "get"):
            return jsonify({"error": "Invalid request payload."}), 400

        username = data.get("username")
        password = data.get("password")

        validation_error = validate_login(username, password)
        if validation_error:
            return jsonify({"error": validation_error}), 400

        conn = get_db_connection(app.config["DATABASE"])
        try:
            row = conn.execute(
                "SELECT id, username, password_hash FROM users WHERE username = ?",
                (username,),
            ).fetchone()
        except sqlite3.Error:
            return jsonify({"error": "Unable to process login right now."}), 500
        finally:
            conn.close()

        # Always return the same generic error whether user is missing or password is wrong.
        if row is None or not check_password_hash(row["password_hash"], password):
            return jsonify({"error": "Invalid username or password."}), 401

        return jsonify({"message": "Login successful.", "username": row["username"]}), 200

    @app.errorhandler(404)
    def not_found(_err):
        return jsonify({"error": "Resource not found."}), 404

    @app.errorhandler(405)
    def method_not_allowed(_err):
        return jsonify({"error": "Method not allowed."}), 405

    @app.errorhandler(500)
    def internal_error(_err):
        return jsonify({"error": "An unexpected error occurred."}), 500

    return app


if __name__ == "__main__":
    app = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    app.run(host=host, port=port, debug=False)
