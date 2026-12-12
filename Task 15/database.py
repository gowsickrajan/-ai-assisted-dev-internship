"""Phase 2: SQLite database setup, schema migration, and idempotent seeding."""

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "college.db"
SCHEMA_SQL_PATH = BASE_DIR / "create_database.sql"
SAMPLE_DATA_SQL_PATH = BASE_DIR / "sample_data.sql"


def get_connection(db_path: Path | str = DB_PATH) -> sqlite3.Connection:
    """Open a SQLite connection with foreign keys enabled and dict-like rows."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def _split_sql_statements(sql_text: str) -> list[str]:
    """Split SQL text into executable statements while ignoring blank lines/comments."""
    cleaned_lines = [
        line for line in sql_text.splitlines()
        if not line.strip().startswith("--")
    ]
    cleaned_sql = "\n".join(cleaned_lines)
    return [stmt.strip() for stmt in cleaned_sql.split(";") if stmt.strip()]


def _execute_sql_file(conn: sqlite3.Connection, sql_path: Path) -> None:
    """Execute every SQL statement from a file inside the active connection."""
    sql_text = sql_path.read_text(encoding="utf-8")
    for statement in _split_sql_statements(sql_text):
        conn.execute(statement)


def _migrate_phase1_students_if_needed(conn: sqlite3.Connection) -> None:
    """Preserve Phase 1 students rows when upgrading college.db to 4 normalized tables."""
    cols = [row["name"] for row in conn.execute("PRAGMA table_info(students);").fetchall()]
    if not cols or "department_id" in cols or "department" not in cols:
        return

    legacy_rows = conn.execute(
        "SELECT id, register_number, name, department FROM students ORDER BY id;"
    ).fetchall()

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS departments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            name TEXT UNIQUE NOT NULL
        );
        """
    )
    legacy_dept_names = {
        "CSE": "Computer Science and Engineering",
        "ECE": "Electronics and Communication Engineering",
        "IT": "Information Technology",
    }
    for row in legacy_rows:
        dept_code = row["department"].strip().upper()
        dept_name = legacy_dept_names.get(dept_code, dept_code)
        conn.execute(
            "INSERT OR IGNORE INTO departments (code, name) VALUES (?, ?);",
            (dept_code, dept_name),
        )

    conn.execute("ALTER TABLE students RENAME TO students_phase1_legacy;")
    conn.execute(
        """
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            register_number TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department_id INTEGER NOT NULL,
            FOREIGN KEY (department_id) REFERENCES departments(id)
        );
        """
    )
    for row in legacy_rows:
        dept_row = conn.execute(
            "SELECT id FROM departments WHERE code = ?;",
            (row["department"].strip().upper(),),
        ).fetchone()
        conn.execute(
            """
            INSERT INTO students (id, register_number, name, department_id)
            VALUES (?, ?, ?, ?);
            """,
            (row["id"], row["register_number"], row["name"], dept_row["id"]),
        )
    conn.execute("DROP TABLE students_phase1_legacy;")


def setup_database(
    db_path: Path | str = DB_PATH,
    schema_path: Path = SCHEMA_SQL_PATH,
    sample_data_path: Path = SAMPLE_DATA_SQL_PATH,
) -> None:
    """Create all four tables, preserve Phase 1 rows if present, and seed safely."""
    conn = get_connection(db_path)
    try:
        with conn:
            _migrate_phase1_students_if_needed(conn)
            _execute_sql_file(conn, schema_path)
            _execute_sql_file(conn, sample_data_path)
    except (sqlite3.Error, OSError) as exc:
        raise RuntimeError(f"Database setup failed: {exc}") from exc
    finally:
        conn.close()


def verify_phase2_data(db_path: Path | str = DB_PATH) -> None:
    """Print row counts, student-department mappings, and enrollment distribution."""
    conn = get_connection(db_path)
    try:
        print("=== Table Row Counts ===")
        for table in ("departments", "students", "courses", "enrollments"):
            count = conn.execute(f"SELECT COUNT(*) AS cnt FROM {table};").fetchone()["cnt"]
            print(f"{table:<12}: {count}")

        print("\n=== Students and Departments ===")
        student_rows = conn.execute(
            """
            SELECT s.id, s.register_number, s.name, d.code AS dept_code, d.name AS dept_name
            FROM students s
            INNER JOIN departments d ON s.department_id = d.id
            ORDER BY s.id;
            """
        ).fetchall()
        print("ID | Reg No | Name      | Dept | Department Name")
        print("-" * 74)
        for row in student_rows:
            print(
                f"{row['id']:<2} | {row['register_number']:<6} | {row['name']:<9} | "
                f"{row['dept_code']:<4} | {row['dept_name']}"
            )

        print("\n=== Enrollment Counts per Student ===")
        enroll_rows = conn.execute(
            """
            SELECT s.register_number, s.name, COUNT(e.id) AS enrollment_count
            FROM students s
            LEFT JOIN enrollments e ON s.id = e.student_id
            GROUP BY s.id, s.register_number, s.name
            ORDER BY enrollment_count DESC, s.id;
            """
        ).fetchall()
        print("Reg No | Name      | Enrollments")
        print("-" * 34)
        for row in enroll_rows:
            print(
                f"{row['register_number']:<6} | {row['name']:<9} | {row['enrollment_count']}"
            )
    except sqlite3.Error as exc:
        print(f"Database verification error: {exc}")
    finally:
        conn.close()


def main() -> None:
    """Initialize/upgrade college.db and print Phase 2 verification output."""
    try:
        setup_database()
        verify_phase2_data()
    except RuntimeError as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
