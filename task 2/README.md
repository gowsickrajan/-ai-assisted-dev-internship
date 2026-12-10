# Task 2 – Set Up an AI Pair Programmer (GitHub Copilot in VS Code)

![Internship](https://img.shields.io/badge/Training_Trains-AI--Assisted_Development_Internship-blue)
![Task](https://img.shields.io/badge/Task-02_AI_Pair_Programmer-informational)
![Tool](https://img.shields.io/badge/AI_Tool-GitHub_Copilot-black?logo=github)
![IDE](https://img.shields.io/badge/IDE-Visual_Studio_Code-007ACC?logo=visualstudiocode)
![Language](https://img.shields.io/badge/Language-Python_3-3776AB?logo=python&logoColor=white)

> **Internship:** Training Trains – AI-Assisted Development Internship  
> **Task:** Task 2 – Set Up an AI Pair Programmer  
> **Student:** Gowsickrajan A.  
> **AI Coding Tool:** GitHub Copilot  
> **IDE:** Visual Studio Code  
> **Programming Language:** Python  
> **Project:** Python Addition Program (`copilot_test.py`)

---

## Table of Contents

- [1. Project Introduction](#1-project-introduction)
- [2. Tools and Technologies](#2-tools-and-technologies)
- [3. Installation and Setup](#3-installation-and-setup)
- [4. GitHub Copilot Features](#4-github-copilot-features)
- [5. Python Practical Implementation](#5-python-practical-implementation)
- [6. Execution and Output](#6-execution-and-output)
- [7. Privacy and Security Settings](#7-privacy-and-security-settings)
- [8. How to Enable and Disable AI Suggestions](#8-how-to-enable-and-disable-ai-suggestions)
- [9. Practical Implementation – Screenshot Evidence](#practical-implementation--screenshot-evidence)
- [10. Learning Outcomes](#10-learning-outcomes)
- [11. Official Documentation](#11-official-documentation)
- [12. Project Folder Structure](#12-project-folder-structure)
- [13. Conclusion](#13-conclusion)

---

## 1. Project Introduction

### What is an AI Pair Programmer?

An **AI pair programmer** is an artificial intelligence assistant integrated into a developer's code editor or terminal that collaborates with the programmer in real time. Similar to traditional pair programming—where one developer writes code and another reviews, suggests improvements, and spots errors—an AI pair programmer suggests code completions, answers technical questions, explains unfamiliar logic, and assists with debugging while the human developer remains in full control of what is accepted and shipped.

### What is GitHub Copilot?

**GitHub Copilot** is an AI-powered coding assistant developed by GitHub. It integrates directly into editors such as Visual Studio Code to provide inline code completions, conversational assistance through Copilot Chat, and multi-step editing support through Agent mode.

### How AI Coding Assistants Help Developers

AI coding assistants improve day-to-day software development in several practical ways:

- **Faster prototyping:** Generate boilerplate code, input/output routines, and standard syntax quickly.
- **Learning support:** Explain unfamiliar functions, error messages, and language concepts directly inside the IDE.
- **Reduced context switching:** Ask questions or request examples in Chat without leaving the editor.
- **Error detection and debugging:** Help identify syntax errors, type mismatches, and edge cases before running code.

### Why I Selected GitHub Copilot with VS Code

I selected **GitHub Copilot** with **Visual Studio Code** for this task because:

- **Native VS Code integration:** Copilot and Copilot Chat work directly inside the VS Code sidebar, editor, and status bar without requiring a separate IDE.
- **Student accessibility:** Verified students can access GitHub Copilot through the GitHub Student Developer Pack / GitHub Education.
- **Complete workflow in one place:** I can prompt Copilot Chat, inspect the generated Python code in `copilot_test.py`, and run it immediately in the integrated VS Code PowerShell terminal.
- **Clear privacy controls:** GitHub provides explicit web settings to block suggestions matching public code and opt out of data collection for AI model training.

---

## 2. Tools and Technologies

| Tool / Technology | Role in This Project |
|---|---|
| **Visual Studio Code** | Primary code editor (IDE) used to write, inspect, and run Python code and host Copilot extensions |
| **GitHub Copilot** | AI pair programmer providing inline code suggestions and assistance inside VS Code |
| **GitHub Copilot Chat** | Conversational AI panel inside VS Code used to generate and explain the Python addition program |
| **Python 3** | Programming language runtime used to execute `copilot_test.py` from the VS Code terminal |
| **Python VS Code Extension** | Provides Python language support, syntax highlighting, and execution integration in VS Code |
| **GitHub Account** | Authenticates VS Code, activates GitHub Copilot access, and manages Copilot privacy settings |

---

## 3. Installation and Setup

Below is the step-by-step setup process followed to configure GitHub Copilot in Visual Studio Code:

1. **Opened Visual Studio Code**  
   Launched Visual Studio Code and opened the Task 2 project folder in the Explorer sidebar.

2. **Connected my GitHub account**  
   Used the Accounts icon in the bottom-left Activity Bar of VS Code to sign in and authorize Visual Studio Code with my GitHub account.

3. **Installed or enabled GitHub Copilot and Copilot Chat**  
   Ensured the GitHub Copilot and Copilot Chat features/extensions were installed and enabled inside VS Code so both inline suggestions and the Chat sidebar were available.

4. **Signed in to GitHub Copilot**  
   Completed Copilot authentication using the connected GitHub account so the Copilot status icon appeared in the VS Code status bar.

5. **Opened Copilot Chat**  
   Opened the **Chat** panel on the right side of Visual Studio Code to ask coding questions and generate a Python example.

6. **Tested AI-generated Python code**  
   Prompted Copilot Chat with *"Write a Python program to add two numbers"*, placed the generated code into `copilot_test.py`, reviewed each line, and executed it in the VS Code integrated terminal.

---

## 4. GitHub Copilot Features

GitHub Copilot provides three main ways to assist developers inside VS Code:

### A. Autocomplete (Inline Suggestions)

As you type code or write a descriptive comment (for example, `# add two numbers`), Copilot predicts and displays grey "ghost text" inline suggestions directly in the editor. You can accept a suggestion, dismiss it, or continue typing.

### B. Chat

Copilot Chat opens a conversational panel inside VS Code where you can ask programming questions in plain English, generate code snippets, request line-by-line explanations, or debug errors using the currently open file as context.

### C. Agent

Copilot Agent mode is designed for multi-step coding tasks. Instead of only answering a single question, Agent mode can inspect project files, propose structured edits across files, and suggest or run terminal steps while asking for user approval where needed.

### Features Observed in My Installed VS Code Setup

Based on my active VS Code workspace (visible in the captured VS Code screenshot):

| Feature | Availability in My Setup | How It Was Used / Observed |
|---|---|---|
| **Copilot Chat** | Available and active | Used in the right-hand Chat panel (`Local · Python program to add numbers`) to generate and explain the addition program with `copilot_test.py` attached as context. |
| **Agent Mode & Auto Model Selection** | Visible in Chat panel controls | The Chat input bar displays the `Agent` mode selector, `Auto` (`Balance`) model selector, `Local` environment, and `Default permissions`. |
| **Inline Autocomplete** | Available via Copilot in VS Code | Controlled via the VS Code Command Palette and status bar Copilot menu (see [Section 8](#8-how-to-enable-and-disable-ai-suggestions)). |

> **Note:** Exact extension version numbers are not displayed in the captured workspace screenshot, so only the features directly observed in the VS Code interface are listed above.

---

## 5. Python Practical Implementation

The practical exercise for Task 2 uses `copilot_test.py`, a Python addition program generated with assistance from GitHub Copilot Chat and tested locally.

### Source Code (`copilot_test.py`)

```python
number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

sum = number1 + number2

print("The sum is:", sum)
```

### Line-by-Line Explanation

- **`input()`:** Prompts the user in the terminal and reads their typed response as a text string (`str`). Here, it asks for `"Enter the first number: "` and `"Enter the second number: "`.
- **`float()`:** Converts the text string returned by `input()` into a floating-point number (`float`) so the program can handle both whole numbers and decimals (for example, `30` becomes `30.0`, or `12.5` stays `12.5`).
- **Addition operator (`+`):** Adds the numeric values stored in `number1` and `number2` and stores the result in the variable `sum`.
- **`print()`:** Displays output to the terminal. Passing `"The sum is:"` and `sum` prints the label followed by the calculated total.

---

## 6. Execution and Output

### How to Run the Program in the VS Code Terminal

1. Open `copilot_test.py` in Visual Studio Code.
2. Open the integrated terminal using **Terminal → New Terminal** (or press `` Ctrl + ` ``).
3. Ensure the terminal working directory is the Task 2 project folder.
4. Run the script using Python:

   ```powershell
   python copilot_test.py
   ```

5. Enter the first and second numbers when prompted and press `Enter` after each input.

### Recorded Test Case and Output

- **First number input:** `30`
- **Second number input:** `20`

```text
Enter the first number: 30
Enter the second number: 20
The sum is: 50.0
```

Because `float()` converts both inputs (`30` → `30.0` and `20` → `20.0`), the addition produces `50.0`, confirming the program works as expected.

---

## 7. Privacy and Security Settings

Before using an AI pair programmer regularly, it is important to configure account-level privacy controls and follow safe coding practices.

### Configured GitHub Copilot Privacy Settings

| Privacy Setting | Configured Value | What This Setting Does |
|---|---|---|
| **Suggestions matching public code** | **Blocked** | Instructs GitHub Copilot to filter out code suggestions that closely match publicly available code on GitHub, reducing the risk of introducing unattributed or license-restricted snippets. |
| **Allow GitHub to use my data for AI model training** | **Disabled** | Prevents GitHub from collecting and using my prompts, outputs, and associated code context to train or improve AI models. |

*(After changing these settings on GitHub, GitHub notes that updates can take up to 30 minutes to apply, or you can restart VS Code for changes to take effect immediately.)*

### Safe AI Coding Best Practices

- **Never share API keys, passwords, or secrets:** Do not paste credentials, access tokens, `.env` values, or private certificates into AI prompts or source files.
- **Avoid sending confidential source code:** Do not share proprietary, client-restricted, or sensitive coursework/company code unless explicitly permitted by your organization's policy.
- **Always review AI-generated code:** Verify logic, input handling, security, and edge cases yourself before accepting or running suggestions.
- **Understand separate privacy controls:** **VS Code telemetry settings** (which govern editor usage diagnostics sent to Microsoft) and **GitHub Copilot privacy settings** (which govern code matching and AI model training on GitHub) are separate settings and must each be reviewed independently.

---

## 8. How to Enable and Disable AI Suggestions

GitHub Copilot inline suggestions can be turned on or off anytime inside Visual Studio Code.

### How to Enable Inline Suggestions

1. Open **Visual Studio Code**.
2. Open the **Command Palette** by pressing `Ctrl + Shift + P`.
3. Type **`Copilot: Enable`** or search for the Copilot inline suggestions toggle command (for example, `GitHub Copilot: Enable Completions` / `Toggle (Enable/Disable) Completions`).
4. Select the command to **enable** inline suggestions.
5. Open a `.py` file, type a Python comment such as `# calculate the sum of two numbers`, and wait briefly to observe grey inline ghost-text suggestions appear.

### How to Disable Inline Suggestions

1. Open the **Command Palette** (`Ctrl + Shift + P`).
2. Search for the same Copilot inline suggestions toggle command (for example, `GitHub Copilot: Disable Completions` / `Toggle (Enable/Disable) Completions`).
3. Select **Disable** (either globally or specifically for Python).
4. Verify by typing a comment or partial line of Python code and confirming that automatic inline ghost-text suggestions no longer appear.

### Keyboard Shortcuts for Inline Suggestions

- **Accept a suggestion:** Press **`Tab`** to insert the displayed ghost-text completion into your code.
- **Reject / dismiss a suggestion:** Press **`Esc`** to clear the current suggestion without inserting it.

---

## Practical Implementation – Screenshot Evidence

> **Evidence Integrity Note:** Only genuine screenshots actually captured during this project are embedded below. Items not yet captured are clearly marked as pending placeholders so no unverified proof is claimed.

### 1. GitHub Account Connected in VS Code

> [!NOTE]
> **Pending Screenshot (`screenshots/github-connected.png`)**  
> **What to capture:** Open VS Code, click the **Accounts** icon in the bottom-left Activity Bar (or open the Copilot status menu) showing your GitHub account signed in. Blur or crop out any personal email address or sensitive details before saving as `screenshots/github-connected.png`.

---

### 2. GitHub Copilot Extension or Chat Available

The Copilot Chat interface is confirmed active and open in the right-hand sidebar of VS Code in the workspace screenshot below (`screenshots/copilot-chat-code-output.png`).

> [!NOTE]
> **Optional Dedicated Screenshot (`screenshots/copilot-extension.png`)**  
> If your evaluator requires a separate view of the **Extensions** panel (`Ctrl + Shift + X`) showing the installed **GitHub Copilot** / **GitHub Copilot Chat** extension details, capture that view and save it as `screenshots/copilot-extension.png`.

---

### 3, 4, and 5. Copilot Chat Generating Python Code, `copilot_test.py` Open in VS Code, and Terminal Output (`30 + 20 = 50.0`)

![VS Code showing Copilot Chat generating Python code, copilot_test.py open in the editor, and terminal output 50.0](screenshots/copilot-chat-code-output.png)

**What this screenshot demonstrates:**
- **Copilot Chat generating Python code (Right panel):** Shows the prompt *"Write a Python program to add two numbers...."* alongside the generated Python addition code and bullet-point explanation of `input()`, `float()`, `number1 + number2`, and `print()`.
- **Python program open in VS Code (Left & Center panels):** Shows the `task 2` folder in the Explorer with `copilot_test.py` open in the editor containing the 5-line addition program.
- **Python terminal showing successful output (Bottom panel):** Shows `PS E:\task 2> python copilot_test.py` executed with inputs `30` and `20`, producing `The sum is: 50.0`.

---

### 6. GitHub Copilot Privacy Settings

![GitHub Copilot privacy settings showing public code matching Blocked and AI model training Disabled](screenshots/privacy-settings.png)

**What this screenshot demonstrates:**
- **Suggestions matching public code:** Set to **`Blocked`**.
- **Allow GitHub to use my data for AI model training:** Set to **`Disabled`**.
- No account tokens, passwords, or private identifiers are exposed in this screenshot.

---

### 7. Inline Suggestions Enabled

> [!NOTE]
> **Pending Screenshot (`screenshots/suggestions-enabled.png`)**  
> **What to capture:** In VS Code, ensure Copilot inline suggestions are enabled (via `Ctrl + Shift + P` or the Copilot status bar icon), type a Python comment (e.g., `# add two numbers`) in a `.py` file, and capture the visible grey ghost-text suggestion before pressing `Tab`. Save as `screenshots/suggestions-enabled.png`.

---

### 8. Inline Suggestions Disabled

> [!NOTE]
> **Pending Screenshot (`screenshots/suggestions-disabled.png`)**  
> **What to capture:** Disable Copilot inline suggestions via the Command Palette (`Ctrl + Shift + P`) or the Copilot status bar menu, then capture the disabled Copilot indicator / status menu alongside the editor showing that automatic inline suggestions do not appear while typing. Save as `screenshots/suggestions-disabled.png`.

---

## 10. Learning Outcomes

Through completing Task 2, I learned how to:

- **Set up an AI coding assistant** inside Visual Studio Code by linking a GitHub account and enabling Copilot features.
- **Use GitHub Copilot Chat** to request code examples and read clear explanations of unfamiliar syntax.
- **Generate Python code with AI assistance** using plain-English prompts.
- **Understand and test generated code** line by line (`input()`, `float()`, `+`, `print()`) and verify results in the VS Code terminal.
- **Configure privacy settings** on GitHub to block public code matches and disable AI model training on my coding data.
- **Manage inline code suggestions** by enabling/disabling completions from the Command Palette and accepting (`Tab`) or dismissing (`Esc`) suggestions.
- **Use AI responsibly in software development** by keeping secrets out of prompts, reviewing all generated code, and understanding separate VS Code and GitHub privacy controls.

---

## 11. Official Documentation

- **GitHub Copilot:** https://github.com/features/copilot
- **GitHub Copilot Documentation:** https://docs.github.com/en/copilot
- **VS Code Copilot Setup:** https://code.visualstudio.com/docs/setup/copilot
- **VS Code AI Suggestions:** https://code.visualstudio.com/docs/editing/ai-powered-suggestions
- **GitHub Student Developer Pack:** https://education.github.com/pack

---

## 12. Project Folder Structure

Current files in `task 2/` along with remaining pending screenshot files to be added once captured:

```text
task 2/
│
├── copilot_test.py                     # Python addition program (add/keep exact file here)
├── README.md                           # Task 2 documentation (this file)
└── screenshots/
    ├── copilot-chat-code-output.png    # [Captured] Chat generation, editor code, and terminal output (30 + 20 = 50.0)
    ├── privacy-settings.png            # [Captured] Public code Blocked & AI model training Disabled
    ├── github-connected.png            # [Pending] GitHub account connected in VS Code
    ├── suggestions-enabled.png         # [Pending] Inline suggestions enabled with ghost-text example
    └── suggestions-disabled.png        # [Pending] Inline suggestions disabled verification
```

---

## 13. Conclusion

In Task 2 of the Training Trains AI-Assisted Development Internship, I configured **GitHub Copilot** in **Visual Studio Code** and used it as an AI pair programmer to build and test a Python addition program (`copilot_test.py`). By using Copilot Chat to generate and explain the code, verifying the output (`30 + 20 = 50.0`) in the integrated terminal, configuring strict GitHub privacy controls (`Blocked` for public code matches and `Disabled` for AI model training), and practicing how to toggle inline suggestions on and off, I gained practical experience using AI tools productively while maintaining code ownership, security, and privacy.

