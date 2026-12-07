# AI-Assisted Development Tools: Student Comparison

A practical comparison of **GitHub Copilot, Cursor, Claude Code, OpenAI Codex, and Gemini Code Assist**. This guide focuses on how each tool helps while coding, what a student can use for free or at a discount, and the privacy controls worth checking before sharing source code.

> **Checked:** 7 December 2026. Pricing, student eligibility, quotas, and product availability can change. Prices below are published list prices in USD unless a local price is stated; taxes, regional availability, and usage limits may apply. Always confirm on the linked official pricing page.

## At a glance

| Tool | Autocomplete | Chat | Agent / multi-step work | Student cost snapshot |
|---|---|---|---|---|
| **GitHub Copilot** | Yes — inline completions and next-edit suggestions | Yes — explain, debug, generate, and discuss code | Yes — IDE agent mode and cloud agent can plan, edit files, run tools/tests, and prepare PRs | **Free for verified GitHub Education students** through Copilot Student. |
| **Cursor** | Yes — Tab completions / next-edit predictions | Yes — codebase-aware chat | Yes — Agent can inspect and edit multiple files, run terminal commands, and iterate | Free Hobby tier; no new sign-ups for the former student discount since 25 June 2026. |
| **Claude Code** | Not primarily an inline autocomplete product | Yes — ask about the repo through its terminal/IDE interfaces | Yes — its core product is an agent that reads files, edits code, runs commands, and verifies work | Claude Code is included with paid Claude plans (Pro starts at $20/month monthly, or $17/month billed annually); no general student price listed. |
| **OpenAI Codex** | Not primarily an inline autocomplete product | Yes — task-oriented coding conversations in app, CLI, and IDE extension | Yes — local/cloud coding agent that can inspect, edit, run tests, and work through tasks | Codex is included in eligible ChatGPT plans. ChatGPT Free is $0 with limited access; Plus is $20/month. No general student discount listed. |
| **Gemini Code Assist** | Yes — code completions and code transformations | Yes — IDE chat with project/file context | Yes — agent mode can plan multi-step work and call tools with permission | **Important transition:** new Code Assist Standard/Enterprise subscriptions stopped being sold 9 Oct 2026; new individual IDE-extension requests stopped 18 June 2026. Existing subscriptions continue under sunset terms. No current general student plan listed for Code Assist. |

## How each tool works

### 1. GitHub Copilot

- **Autocomplete:** Inline suggestions appear as you type; accept, cycle, or dismiss them. Next-edit suggestions can predict a nearby edit.
- **Chat:** Ask mode explains code, answers programming questions, and proposes snippets. It can use selected code and repository context.
- **Agent:** IDE Agent mode can decide which files to change, propose terminal commands, make multi-file edits, and iterate on errors. Copilot's cloud agent can work against a GitHub repository and prepare a pull request for review.
- **Best fit:** Students who use VS Code/JetBrains and GitHub regularly and want a single tool for autocomplete, Q&A, and GitHub workflow automation.

Official docs: [Copilot overview](https://docs.github.com/en/copilot/get-started/about-github-copilot) · [Chat in the IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/chat-in-ide) · [Agent mode](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode) · [Plans](https://docs.github.com/en/copilot/get-started/plans)

### 2. Cursor

- **Autocomplete:** Cursor Tab predicts code and likely next edits in the editor.
- **Chat:** Chat can answer questions using codebase context; you can reference files and symbols.
- **Agent:** Agent can search the project, edit several files, run terminal commands, and use results to continue the task. Review diffs and command approvals rather than blindly accepting changes.
- **Best fit:** Developers who want an AI-first editor experience with strong project-wide editing and a familiar VS Code-style workflow.

Official docs: [Cursor documentation](https://docs.cursor.com/) · [Pricing](https://cursor.com/pricing) · [Pricing and plans help](https://prod.cursor.com/help/account-and-billing/pricing) · [Student discount status](https://cursor.com/students) · [Data use and privacy](https://cursor.com/data-use)

### 3. Claude Code

- **Autocomplete:** Claude Code is not designed as a continuous inline completion engine. Use it for task-level work rather than expecting Copilot-style suggestions after every keystroke.
- **Chat:** Ask questions about the repository from its terminal, desktop, or IDE interface; it can read relevant project files to answer.
- **Agent:** This is the central workflow. Claude gathers context, takes actions (read/search/edit files, run shell commands and tests), checks results, and repeats. You can interrupt it and control permissions.
- **Best fit:** Larger debugging, refactoring, documentation, and implementation tasks where the agent needs to work across the repository and verify the result.

Official docs: [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) · [Claude Code overview](https://code.claude.com/docs/en/overview) · [Claude pricing](https://claude.com/pricing) · [Training/data use FAQ](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)

### 4. OpenAI Codex

- **Autocomplete:** Codex is primarily an agent, not a keystroke-by-keystroke autocomplete product.
- **Chat:** Give it a coding task and continue the conversation with constraints, feedback, and follow-up requests. It is available through the Codex app, CLI, and IDE extension.
- **Agent:** Codex can inspect a repository, propose a plan, edit files, run commands/tests, and iterate. Depending on the surface, work can run locally or in a cloud environment; review the proposed changes and permissions.
- **Best fit:** Delegating well-scoped features, bug fixes, test writing, code review, and multi-step engineering tasks.

Official docs: [Codex guide](https://developers.openai.com/learn/codex) · [Codex documentation](https://developers.openai.com/codex) · [ChatGPT plans and Codex pricing](https://learn.chatgpt.com/docs/pricing) · [ChatGPT data controls](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt)

### 5. Gemini Code Assist

- **Autocomplete:** The IDE extension historically provided inline code completions and code transformations.
- **Chat:** IDE chat can explain code, generate code, and use selected files/folders or terminal output as context.
- **Agent:** Agent mode (Preview in the cited documentation) can handle multi-step tasks, use built-in tools/MCP, and request permission for file-system changes or other actions.
- **Availability warning (Dec 2026):** Google announced that Gemini Code Assist IDE extensions and Gemini CLI stopped serving individual, Google AI Pro, and Google AI Ultra tiers on 18 June 2026. New Standard and Enterprise subscriptions stopped being sold on 9 October 2026. Existing subscriptions continue only under the published sunset/renewal terms. Google points users toward Antigravity for future agentic coding.
- **Best fit:** Existing Google Cloud customers with a still-active Code Assist entitlement; new students should check the current Antigravity offering rather than assume Code Assist can still be newly activated.

Official docs: [Code Assist overview](https://docs.cloud.google.com/gemini/docs/codeassist/overview) · [Chat features](https://docs.cloud.google.com/gemini/docs/codeassist/chat-overview) · [Agent mode](https://docs.cloud.google.com/gemini/docs/codeassist/agent-mode) · [Pricing](https://cloud.google.com/products/gemini/pricing) · [Subscription sunset](https://docs.cloud.google.com/gemini/docs/codeassist/sunset) · [Data protection FAQ](https://docs.cloud.google.com/gemini/docs/codeassist/faqs)

## Student pricing and eligibility

| Tool | What students should expect |
|---|---|
| **GitHub Copilot** | Verified students can activate the free **Copilot Student** benefit through [GitHub Education](https://education.github.com/pack). Verification and Copilot activation are separate steps; eligibility is rechecked periodically. |
| **Cursor** | Hobby is free with limited usage. Cursor says new sign-ups for its legacy student discount ended **25 June 2026**. It mentions event-based credits/discounts and a request path for graduate researchers/educators; check the current [student page](https://cursor.com/students). |
| **Claude Code** | Claude Code is included with paid Claude plans and Console/API access. Claude Pro is listed at **$20/month monthly** or **$17/month effective with annual billing ($200 upfront)**. Claude's free plan does not list Claude Code. No general student discount is advertised on the pricing page. |
| **OpenAI Codex** | Codex access and usage depend on the ChatGPT plan. The current pricing page lists Free at **$0/month** with limited Codex use and Plus at **$20/month**. API-key use is billed separately. No general student discount is listed on the Codex pricing page. |
| **Gemini Code Assist** | The old individual free tier and new paid subscriptions are not a dependable new-student option after the 2026 service changes. Existing Standard/Enterprise customers have limited renewal windows; consult the sunset notice. No general student price is listed for Code Assist. |

**Student recommendation:** Start by checking GitHub Education for Copilot Student. Pair it with a free-tier tool only after checking usage limits and privacy settings. For agent products, a free chat plan does not necessarily include the coding agent.

## Privacy and data controls

| Tool | Privacy settings / what to check |
|---|---|
| **GitHub Copilot** | On individual Free/Pro plans, GitHub's policy says interactions may be used to train/improve models unless you opt out. Open **GitHub → Settings → Copilot** and disable **Allow GitHub to use my data for AI model training**. Business/Enterprise data has separate contractual protections. Review public-code matching and organization policies too. |
| **Cursor** | Turn on **Privacy Mode** in Cursor settings if you do not want Customer Data used for Cursor model training. Cursor says it has zero-data-retention agreements with model providers when Privacy Mode is enabled, subject to abuse/safety review exceptions and model-specific caveats. Check the current data-use page and workspace model restrictions. |
| **Claude Code** | For consumer Claude Free/Pro/Max accounts, review **Settings → Privacy** / model-improvement controls and choose whether chats and coding sessions can be used to improve models. Anthropic says training use depends on the user's choice and certain safety/feedback exceptions. Claude Code reads project files locally and sends the portions needed for the task; use file-read deny rules for `.env`, keys, and other secrets. Commercial/API terms differ. |
| **OpenAI Codex** | On personal ChatGPT plans, open **Settings → Data Controls** and turn off **Improve the model for everyone** to prevent eligible new conversations from being used for model improvement. Business/Enterprise/Edu data is not used for training by default. API usage has separate terms. Avoid putting secrets in prompts and review local/cloud execution permissions. |
| **Gemini Code Assist** | Google says prompts/responses for Code Assist Standard/Enterprise are not used to train Gemini models; Google also says it does not train on Gemini CLI data under those licensed tiers without permission. Do not assume this policy applies identically to consumer Gemini products or third-party integrations. Check the specific product's data terms and the current Antigravity privacy controls before use. |

### Safe-use checklist for student projects

1. Never paste passwords, API keys, access tokens, private certificates, or production `.env` files into an AI prompt.
2. Keep secrets out of the repository; use environment variables and a secret manager.
3. Check whether the tool is operating locally or in a cloud workspace, and what files/context it can access.
4. Enable the strongest available privacy/training opt-out before sharing private coursework or unpublished project code.
5. Review diffs, terminal commands, dependency changes, and test results before accepting an agent's work.
6. Follow your college, internship, client, and repository policies. A personal privacy toggle does not override an organization's rules.

## Quick selection guide

- **Best starting point for verified students:** GitHub Copilot Student.
- **Best AI-first editor workflow:** Cursor, if its free quota is enough.
- **Best terminal-based repository agent:** Claude Code (paid plan/API access required).
- **Best task-delegating agent with app, CLI, and IDE options:** OpenAI Codex.
- **Gemini Code Assist:** Treat as a legacy/transitioning product in December 2026; check Antigravity for Google's current direction.

## Sources and update policy

All product and policy links above point to official vendor documentation or pricing pages. This comparison is a student-friendly summary, not a guarantee of eligibility or a substitute for the linked terms. Recheck pricing, plan quotas, student verification, and privacy policies before subscribing or using a tool with confidential code.
