# Task 7 – Write Good Coding Prompts

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 7 – Write Good Coding Prompts

---

## 1. Objective

The goal of Task 7 is to learn how to write clear, specific, and reliable prompts for AI coding assistants. Instead of typing short, vague requests that lead to buggy or off-target code, this guide demonstrates **10 structured prompt patterns** using realistic **BEFORE** (weak) and **AFTER** (improved) Python examples.

---

## 2. The 10 Coding Prompt Patterns

| # | Pattern | What It Solves |
|---|---|---|
| 1 | **Give Context** | Shares language, file location, and data shape so code fits your project |
| 2 | **Define the Goal** | States the exact problem and expected validation behavior |
| 3 | **Specify Inputs and Outputs** | Clarifies types, formatting, rounding, and error handling |
| 4 | **Set Constraints** | Enforces standard-library-only rules, style, and return structure |
| 5 | **Limit the Scope** | Prevents AI from modifying unrelated working functions |
| 6 | **Ask for Step-by-Step Implementation** | Breaks larger features into testable stages |
| 7 | **Request Examples** | Uses concrete input/output pairs to prevent ambiguous sorting or formatting |
| 8 | **Ask for Tests** | Generates `pytest` checks for normal, boundary, and error inputs |
| 9 | **Ask for Explanations** | Helps beginners understand every line before accepting code |
| 10 | **Ask AI to Review Its Code** | Surfaces hidden edge cases (`FileNotFoundError`, empty input, `ZeroDivisionError`) |

---

## 3. Key Learnings

- **Specificity saves debugging time:** Including input types, return formats, and edge cases in the prompt prevents most common AI mistakes upfront.
- **Scoping protects working code:** Explicitly telling AI which function to edit—and what *not* to touch—avoids unintended rewrites.
- **Examples beat long prose:** One clear input/output example often resolves edge-case rules (such as tie-breaking in sorting) immediately.
- **AI output still needs review and tests:** Pairing clear prompts with `pytest` tests and a self-review prompt catches bugs like empty lists, unclosed files, and invalid inputs.

---

## 4. Files Included

```text
Task 7/
├── README.md                  # Task overview, pattern summary, and key learnings (this file)
└── CODING_PROMPT_GUIDE.md     # Complete guide with all 10 BEFORE/AFTER prompt patterns
```

- Full Prompt Guide: [`CODING_PROMPT_GUIDE.md`](CODING_PROMPT_GUIDE.md)
