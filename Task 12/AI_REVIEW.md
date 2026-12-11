# AI Assistance Review (`AI_REVIEW.md`)

**Task:** Task 12 – Git Workflow with AI  
**Scope:** Evaluating how AI helped draft commit messages and the pull request description, and what required human editing.

---

## 1. Where AI Helped

- **Speed and structure:** AI quickly generated structured templates for commit messages and the pull request sections (`Summary`, `Changes`, `Testing`, `Limitations`).
- **Consistent formatting:** AI organized diff summaries cleanly in Markdown without syntax errors.
- **Drafting starting points:** Having an initial draft made it faster to refine wording than starting from a blank document.

---

## 2. Where AI Needed Human Correction

- **Generic commit verbs and missing scope:** AI suggested `"Update grade_calculator.py..."` and `"Update docs and readme"`, which hid that `grade_calculator.py` was a newly added file and omitted what feature/validation it implemented.
- **Exaggerated testing claims:** AI wrote *"100% coverage"* and *"Verified everything in CI"* even though neither a coverage tool nor CI was run.
- **False workflow state:** AI wrote *"merged cleanly"* and *"ready to merge"* without checking Git state—even though the branch had not been pushed or merged.
- **Omitted limitations:** AI skipped important boundaries (rejecting decimal marks, using mocked `input()` in tests, and console-only execution).

---

## 3. Conclusion

AI is useful as a drafting assistant for Git documentation, but every commit message and PR description must be checked against `git diff`, `git status`, and real terminal test output before sharing with reviewers.
