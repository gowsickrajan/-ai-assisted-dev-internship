# Licence and Copyright Guide for AI-Assisted Coding

**Task:** Task 10 – Licence and Copyright Check  
**Scope:** Beginner-friendly guide to software licences, public-code matching, attribution, and safe use of AI-generated code.

> **Educational Note:** This guide summarizes official GitHub and open-source licence documentation for learning purposes. It is **not** formal legal advice—always consult your project maintainer, organization policy, or legal team for binding licensing decisions.

---

## 1. Introduction

When you use an AI coding assistant, the code it suggests feels instant and effortless. However, **AI-generated code is not automatically free of copyright or licensing rules**. Software published online—even on public GitHub repositories—is protected by copyright law by default ([GitHub Docs: Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)). Without a valid open-source licence (or explicit permission), copying or reusing someone else's code can violate copyright.

Checking licences and copyright matters because:

- **Protecting your project and team:** Using code with missing or incompatible licence terms can force rework or block a project release.
- **Respecting open-source authors:** Licences explain what you are allowed to do and what notices or source-sharing duties you must follow in return.
- **Avoiding hidden risks:** Even when code comes from an AI suggestion rather than manual copy-pasting, you are still responsible for the code you commit.

---

## 2. AI Tools and Public Code Matching

### How AI Coding Assistants Generate Code

AI coding tools predict likely code tokens based on patterns learned during training and the surrounding code or prompt you give them. They do not act as a simple copy-paste search engine, yet they can still produce snippets that closely match or duplicate publicly available code.

### GitHub Copilot's Public-Code Matching and Code Referencing

GitHub provides a built-in safeguard called **Suggestions matching public code** (configured under GitHub account or organization Copilot settings) along with **code referencing** ([GitHub Docs: Finding public code that matches GitHub Copilot suggestions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/find-matching-code)):

| Copilot Setting / Mode | How It Works | What You See in the IDE |
|---|---|---|
| **Block** (blocking matching suggestions) | Copilot compares generated suggestions (along with roughly 150 characters of surrounding context) against an index of public code on GitHub.com. If a match or near match is found, the suggestion is suppressed. | The matching suggestion is **not** shown to you in the editor. |
| **Allow** (showing code references) | Copilot permits suggestions that match public code and attaches code-reference metadata so you can inspect the source. | **Copilot Chat:** Shows a notice like *"Similar code found with `n` license types - View matches"* linking to matching GitHub files and licences.<br>**Inline completions (VS Code):** Logs `[Completions Public Code Match Information]` entries in the **GitHub Copilot** Output channel so you can inspect matched URLs and licences. |

### How to Inspect Matching Repositories and Licence Information

When Copilot surfaces a code match (or when you recognize a snippet from online code):

1. Open **View matches** in Copilot Chat or check the **GitHub Copilot** output log in VS Code to find the matching GitHub repository URL(s).
2. Visit the repository on GitHub and check the **right-hand sidebar** or the root **`LICENSE` / `LICENSE.md`** file ([GitHub Docs: Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)).
3. Confirm whether a licence exists:
   - If a clear licence is present (e.g., MIT, Apache 2.0, GPL-3.0), read its terms to see if it fits your project.
   - If **no licence file** is present, default copyright applies—meaning others generally do **not** have permission to reuse or redistribute that code.

### Safeguard, Not a Legal Guarantee

Public-code matching is a **useful safeguard, not a guarantee of copyright compliance**:

- It checks against indexed public repositories on GitHub.com, not every website, book, or private codebase in existence.
- Slightly renamed variables, shorter snippets, or partial rewrites may not trigger a match even if inspired by existing code.
- A tool cannot verify whether your project's own licence is compatible with a matched repository—the human developer must decide.

---

## 3. Common Software Licences

Three open-source licences appear frequently in public repositories. Note the difference between **permissive** licences (MIT, Apache 2.0) and **copyleft** licences (GNU GPL):

### A. MIT License ([opensource.org/license/mit](https://opensource.org/license/mit))

- **Type:** Permissive.
- **What it generally allows:** Commercial use, modification, distribution, and private use—including inside closed-source or differently licensed projects.
- **Important conditions:** Software is provided *"AS IS"* without warranty or liability.
- **Attribution / notice requirements:** You **must** include the original copyright notice and the MIT permission notice text in all copies or substantial portions of the software.
- **Simple example of responsible usage:** You reuse an MIT-licensed CSV helper in your Python project, keep its original `LICENSE` text and author copyright notice in your project's `LICENSE` or `THIRD_PARTY_NOTICES.md` file, and keep source-header copyright lines intact.

### B. Apache License 2.0 ([apache.org/licenses/LICENSE-2.0](https://www.apache.org/licenses/LICENSE-2.0))

- **Type:** Permissive (with explicit patent and modification rules).
- **What it generally allows:** Commercial use, modification, distribution, and patent grant from contributors to users (subject to patent-litigation termination clauses).
- **Important conditions:** Does not grant trademark rights; software is provided on an *"AS IS"* basis; derivative works may be distributed under other terms as long as Apache 2.0 obligations for the Apache-licensed parts are met.
- **Attribution / notice requirements:**
  - Keep all original copyright, patent, trademark, and attribution notices intact.
  - Include a copy of the Apache License 2.0 text.
  - If the original repository includes a `NOTICE` file, include a readable copy of those notices in your distribution.
  - If you modify any Apache-licensed files, add a prominent notice in those modified files stating that you changed them.
- **Simple example of responsible usage:** You adapt an Apache-2.0 Python module, include the Apache-2.0 licence text and any `NOTICE` file, retain original copyright headers, and add a comment at the top of the edited file noting your modifications and date.

### C. GNU General Public License (GPL) ([gnu.org/licenses/gpl-3.0.en.html](https://www.gnu.org/licenses/gpl-3.0.en.html))

- **Type:** Strong Copyleft.
- **What it generally allows:** Running, studying, modifying, and redistributing the software (including commercially).
- **Important conditions (do not oversimplify):** Exact obligations depend on the **licence version** (e.g., GPLv2 vs. GPLv3), **how the code is used**, and **distribution circumstances**:
  - Private/internal use without distributing copies generally does not trigger source-distribution duties, whereas **distributing** software (source or binaries) containing GPL-covered code typically requires making the **complete corresponding source code** available to recipients under the **same GPL terms**.
  - For GPLv3, interactive user interfaces must also display appropriate legal notices (copyright and absence of warranty) when applicable, and patent grants / anti-tivoization provisions apply under GPLv3 terms.
- **Attribution / notice requirements:** Keep all copyright notices, warranty disclaimers, and licence notices intact; include a copy of the GPL licence; mark modified files with prominent notices stating the changes and date.
- **Simple example of responsible usage:** If you incorporate GPLv3-licensed code into an application you plan to release externally, verify that your entire distributed work can also be licensed under GPLv3, preserve all notices, document your modifications with dates, and provide the complete source code alongside the release.

---

## 4. Attribution

### What Attribution Means

**Attribution** means crediting the original creator/copyright holder and keeping required legal notices (such as copyright lines, licence text, and `NOTICE` files) attached to reused code.

### Why Copyright Notices and Licence Text Must Be Preserved

Open-source licences are legal permissions conditioned on specific rules. Removing a copyright line or deleting a `LICENSE` file breaks the condition that gave you permission to use the code in the first place.

### Simple Attribution Example

If you reuse a helper module licensed under the MIT License, keep its copyright and permission notice intact (for example, in a `THIRD_PARTY_NOTICES.md` file or at the top of the reused file):

```text
Portions of utils/date_helper.py are adapted from <Repository Name> (<URL>)
Copyright (c) <Year> <Original Author>
Licensed under the MIT License (full text included in LICENSE-MIT.txt).
```

### Why Attribution Alone Is Not Enough

**Attribution alone does not grant permission to use copyrighted code.**  
If code has **no licence** (all rights reserved) or carries a licence incompatible with your project, writing *"Credit to Author X"* does **not** make reusing it permissible. You must have a valid licence or written permission from the copyright holder first.

---

## 5. When NOT to Use AI-Generated Code

Do **not** accept or ship AI-generated code when any of the following apply:

1. **Unclear origin or licence:** The suggestion closely matches public code whose repository has no licence file or ambiguous ownership.
2. **Restricted or incompatible licence:** A matched snippet uses a licence (such as GPL or a non-commercial/proprietary licence) that conflicts with your project's licence.
3. **Copied proprietary or confidential source code:** The output reproduces private, internal, or client-owned code that you are not authorized to expose or reuse.
4. **Contains secrets or private data:** The generated snippet includes hardcoded API keys, passwords, tokens, certificates, or personal user data.
5. **Cannot verify correctness, security, or permission:** You do not understand how the code works, have not tested it, or cannot confirm you have the legal right to use it.
6. **Violates project or employer policy:** Your company, client, school, or repository explicitly restricts AI-generated code or requires blocking public-code matches.

---

## 6. Responsible Developer Checklist

Use this quick check before committing AI-assisted code:

- [ ] **Check Copilot privacy/matching settings:** Confirm **Suggestions matching public code** is set appropriately (`Blocked` when avoiding public matches, or `Allowed` with code-reference inspection enabled).
- [ ] **Inspect code references:** If Copilot Chat or VS Code logs show a public code match, open the matched repository and check its `LICENSE` file.
- [ ] **Verify licence compatibility:** Confirm the matched licence (MIT, Apache 2.0, GPL, etc.) is compatible with your project or employer policy.
- [ ] **Preserve attribution and notices:** Keep required copyright headers, `LICENSE` texts, `NOTICE` files, and modification notes when using permissively or copyleft-licensed code.
- [ ] **Scan for secrets:** Ensure no API keys, passwords, or private data appear in the code or prompt history.
- [ ] **Review and test:** Read every line, understand what it does, and run automated tests (`pytest`) before committing.

---

## 7. Conclusion

AI coding tools are powerful partners for learning and productivity, but **developers remain responsible for code quality, security, and legal compliance**. By understanding copyright defaults, configuring Copilot's public-code matching, distinguishing between permissive (MIT, Apache 2.0) and copyleft (GPL) licences, preserving attribution properly, and rejecting unverified or incompatible code, you can use AI coding assistants safely and professionally.
