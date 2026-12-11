# Human Responsibility in AI-Assisted Git Workflows (`HUMAN_REVIEW.md`)

**Task:** Task 12 – Git Workflow with AI

---

## 1. Why Developers Must Review Every AI-Generated Change

AI coding tools predict plausible code from patterns, not from guaranteed understanding of your requirements, edge cases, or security rules. An AI suggestion can compile and pass a happy-path check while still containing off-by-one errors, missing validation, or unintended edits to unrelated files. Inspecting the diff line by line ensures only intended, correct code enters the repository.

---

## 2. Why Commit Messages Must Match Actual Code Changes

Git history is the team's permanent record of *what* changed and *why*. If a commit message says *"Add 100% test coverage"* or *"Fix login bug"* when the commit actually changed formatting or added unverified tests, future developers hunting for a regression or reverting a commit will be misled. A good commit message matches the exact files and behavior in `git diff --staged`.

---

## 3. Why PR Descriptions Must Not Claim Unperformed Tests

Reviewers rely on the **Testing** section of a pull request to decide how much manual re-testing is needed before merging. Claiming *"all edge cases tested"* or *"CI passed"* when tests were never run creates false confidence and lets broken code reach `main`. Always state the exact command run, the exact count passed (`9 passed`), and any mocked inputs or untested scenarios.

---

## 4. Why the Developer Is Responsible for Every Merged Line

Git records **your** author name and email on commits and pull requests—not the AI assistant's. If merged code introduces a bug, security flaw, or licence issue, the developer who authored and merged the PR is accountable for understanding, fixing, and maintaining every line.

---

## 5. How Incorrect AI Descriptions Can Mislead Reviewers

- **Overclaiming readiness** (e.g., calling a CLI demo *"production-ready"*) can cause reviewers to skip deep security or edge-case checks.
- **Hiding side effects or limitations** (e.g., not mentioning that `int()` rejects decimals or that tests mock `input()`) gives reviewers an incomplete picture of risk.
- **Vague summaries** (*"Update files"*) force reviewers to guess the intent of the PR instead of evaluating whether the implementation actually fulfills the goal.
