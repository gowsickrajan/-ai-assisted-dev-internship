"""Phase 3: Execute and display all 10 SQL queries in read-only mode."""

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "college.db"


def get_readonly_connection(db_path: Path | str = DB_PATH) -> sqlite3.Connection:
    """Open a read-only SQLite connection so queries cannot alter data."""
    path = Path(db_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Database not found at {path}. Run 'python database.py' first."
        )
    conn = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def execute_query(
    conn: sqlite3.Connection,
    sql: str,
    params: tuple = (),
) -> tuple[list[str], list[sqlite3.Row]]:
    """Run a parameterized SELECT query and return column headers and rows."""
    cursor = conn.execute(sql, params)
    headers = [desc[0] for desc in cursor.description] if cursor.description else []
    rows = cursor.fetchall()
    return headers, rows


def format_table(
    headers: list[str],
    rows: list[sqlite3.Row],
    empty_message: str = "No matching records found.",
) -> str:
    """Format SQLite query results into an aligned plain-text table."""
    if not rows:
        return empty_message

    display_rows = [
        ["NULL" if row[col] is None else str(row[col]) for col in headers]
        for row in rows
    ]
    widths = [
        max(len(headers[idx]), *(len(r[idx]) for r in display_rows))
        for idx in range(len(headers))
    ]

    header_line = " | ".join(headers[idx].ljust(widths[idx]) for idx in range(len(headers)))
    separator = "-+-".join("-" * widths[idx] for idx in range(len(headers)))
    body_lines = [
        " | ".join(r[idx].ljust(widths[idx]) for idx in range(len(headers)))
        for r in display_rows
    ]
    return "\n".join([header_line, separator, *body_lines])


def search_students_by_name(conn: sqlite3.Connection, keyword: str) -> str:
    """Search students safely by name keyword using a parameterized LIKE query."""
    if not isinstance(keyword, str) or not keyword.strip():
        return "Invalid search input: please provide a non-empty keyword."
    cleaned = keyword.strip()
    sql = """
        SELECT id, register_number, name
        FROM students
        WHERE LOWER(name) LIKE '%' || LOWER(?) || '%' ESCAPE '\\'
        ORDER BY id;
    """
    escaped = cleaned.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    headers, rows = execute_query(conn, sql, (escaped,))
    return format_table(headers, rows, empty_message=f"No students matched '{cleaned}'.")


def run_safe_custom_sql(conn: sqlite3.Connection, sql: str) -> str:
    """Execute a SQL statement safely and return formatted output or a friendly error."""
    try:
        headers, rows = execute_query(conn, sql)
        return format_table(headers, rows)
    except sqlite3.Error as exc:
        return f"SQL error: {exc}"


def run_all_queries(
    db_path: Path | str = DB_PATH,
    department_code: str = "CSE",
    name_keyword: str = "ra",
    min_average: float = 75.0,
) -> None:
    """Execute all 10 required SQL queries and display formatted outputs."""
    try:
        conn = get_readonly_connection(db_path)
    except (FileNotFoundError, sqlite3.Error) as exc:
        print(f"Database connection error: {exc}")
        return

    queries = [
        (
            "Query 1: Display all students",
            """
            SELECT id, register_number, name, department_id
            FROM students
            ORDER BY id;
            """,
            (),
        ),
        (
            f"Query 2: Filter students by department ({department_code})",
            """
            SELECT s.id, s.register_number, s.name, d.code AS department_code
            FROM students s
            INNER JOIN departments d ON s.department_id = d.id
            WHERE LOWER(d.code) = LOWER(TRIM(?))
            ORDER BY s.id;
            """,
            (department_code,),
        ),
        (
            f"Query 3: Search students by name keyword ('{name_keyword}')",
            """
            SELECT id, register_number, name
            FROM students
            WHERE LOWER(name) LIKE '%' || LOWER(TRIM(?)) || '%' ESCAPE '\\'
            ORDER BY id;
            """,
            (name_keyword.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_"),),
        ),
        (
            "Query 4: Count students in each department",
            """
            SELECT d.code AS department_code, d.name AS department_name, COUNT(s.id) AS student_count
            FROM departments d
            LEFT JOIN students s ON d.id = s.department_id
            GROUP BY d.id, d.code, d.name
            ORDER BY d.code;
            """,
            (),
        ),
        (
            "Query 5: INNER JOIN students with departments",
            """
            SELECT s.register_number, s.name AS student_name, d.code AS department_code, d.name AS department_name
            FROM students s
            INNER JOIN departments d ON s.department_id = d.id
            ORDER BY s.id;
            """,
            (),
        ),
        (
            "Query 6: LEFT JOIN students with enrollments (including zero enrollments)",
            """
            SELECT s.register_number, s.name AS student_name, c.course_code, c.title AS course_title, e.marks
            FROM students s
            LEFT JOIN enrollments e ON s.id = e.student_id
            LEFT JOIN courses c ON e.course_id = c.id
            ORDER BY s.id, c.course_code;
            """,
            (),
        ),
        (
            "Query 7: Count students enrolled in each course",
            """
            SELECT c.course_code, c.title AS course_title, COUNT(e.student_id) AS enrolled_students
            FROM courses c
            LEFT JOIN enrollments e ON c.id = e.course_id
            GROUP BY c.id, c.course_code, c.title
            ORDER BY c.course_code;
            """,
            (),
        ),
        (
            "Query 8: Calculate average marks for each course",
            """
            SELECT c.course_code, c.title AS course_title, ROUND(AVG(e.marks), 2) AS average_marks
            FROM courses c
            LEFT JOIN enrollments e ON c.id = e.course_id
            GROUP BY c.id, c.course_code, c.title
            ORDER BY c.course_code;
            """,
            (),
        ),
        (
            f"Query 9: Students with average marks > {min_average}",
            """
            SELECT s.register_number, s.name AS student_name, ROUND(AVG(e.marks), 2) AS average_marks
            FROM students s
            INNER JOIN enrollments e ON s.id = e.student_id
            GROUP BY s.id, s.register_number, s.name
            HAVING AVG(e.marks) > ?
            ORDER BY average_marks DESC, s.id;
            """,
            (min_average,),
        ),
        (
            "Query 10: Department with the highest average student marks",
            """
            SELECT
                d.code AS department_code,
                d.name AS department_name,
                COUNT(e.id) AS total_enrollments,
                ROUND(AVG(e.marks), 2) AS average_marks
            FROM departments d
            INNER JOIN students s ON d.id = s.department_id
            INNER JOIN enrollments e ON s.id = e.student_id
            GROUP BY d.id, d.code, d.name
            ORDER BY average_marks DESC
            LIMIT 1;
            """,
            (),
        ),
    ]

    try:
        for title, sql, params in queries:
            print(f"\n=== {title} ===")
            try:
                headers, rows = execute_query(conn, sql, params)
                print(format_table(headers, rows))
            except sqlite3.Error as exc:
                print(f"SQL error while running query: {exc}")
    finally:
        conn.close()


if __name__ == "__main__":
    run_all_queries()
