# Task 10 – Licence and Copyright Check

**Internship:** Training Trains – AI-Assisted Development Internship  
**Task:** Task 10 – Licence and Copyright Check

---

## 1. Objective

Create a clear, beginner-friendly reference guide explaining how AI coding assistants handle public-code matching, common open-source software licences, proper attribution, and situations where AI-generated code should not be used—grounded strictly in current official documentation.

---

## 2. How to Read This Guide

1. Start with [`LICENSE_COPYRIGHT_GUIDE.md`](LICENSE_COPYRIGHT_GUIDE.md) for the complete 7-section explanation and developer checklist.
2. Use [`SOURCES.md`](SOURCES.md) to read the original official documentation from GitHub, Open Source Initiative, Apache Software Foundation, and GNU.

---

## 3. Summary of Main Topics

| Section | Topic Covered |
|---|---|
| **1. Introduction** | Why licence and copyright checks still apply to AI-generated code |
| **2. AI Tools & Public Code Matching** | How Copilot's `Block` filter and `Allow` code referencing work, plus why duplicate detection is a safeguard rather than a legal guarantee |
| **3. Common Software Licences** | Plain-English breakdown of **MIT**, **Apache License 2.0**, and **GNU GPL** (including version/use/distribution conditions) |
| **4. Attribution** | Preserving copyright notices and licence texts, example notice, and why attribution alone does not grant permission |
| **5. When NOT to Use AI Code** | 6 concrete red flags (missing licence, incompatible licence, proprietary code, secrets, unverified code, policy violations) |
| **6. Responsible Developer Checklist** | Step-by-step pre-commit verification checklist |
| **7. Conclusion** | Core principles for responsible AI-assisted development |

---

## 4. What I Learned

- **AI-generated code is not automatically copyright-free:** Default copyright applies to unlicensed public repositories, and developers are responsible for the code they commit.
- **Public-code matching helps, but has limits:** GitHub Copilot can block matches or show repository/licence references, yet human review is still required to verify licence compatibility.
- **Permissive vs. copyleft licences differ significantly:** MIT and Apache 2.0 focus on keeping notices/attribution (plus patent and `NOTICE`/modification rules in Apache 2.0), whereas GPL requires source-code sharing under the same GPL terms when distributing derivative works.
- **Attribution ≠ permission:** Crediting an author without a valid licence does not make copying protected code legal.

---

## 5. Files Included

```text
Task 10/
├── README.md                      # Task overview, topic summary, and learnings (this file)
├── LICENSE_COPYRIGHT_GUIDE.md     # Complete 7-section guide & developer checklist
└── SOURCES.md                     # Verified official documentation references
```
