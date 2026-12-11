# Screenshot Capture Guide (`Task 13/screenshots/`)

To complete visual evidence for submission without fabricating images, capture these genuine screenshots in VS Code and save them into this folder:

1. **`cli-demo-output.png`** — Run `python cli.py` in the VS Code terminal, add 2–3 students (`PASS` and `FAIL`), display all records, and run a combined search + filter query. (Delete `Task 13/students.json` afterward if you do not want sample data committed.)
2. **`pytest-40-passed.png`** — Run `python -m pytest "Task 13/tests" -v` from `E:\ai` showing all `40 passed`.
3. **`implementation-files.png`** — VS Code Explorer showing `Task 13/` files alongside `student_manager.py` or `cli.py` open in the editor.

After saving the PNG files here, embed them in `Task 13/TEST_REPORT.md` and `Task 13/README.md` using relative paths such as `![Task 13 Pytest Output](screenshots/pytest-40-passed.png)`.
