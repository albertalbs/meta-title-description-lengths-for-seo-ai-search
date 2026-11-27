# Install the meta-title-description-sop skill

A step-by-step guide for every common AI platform, coding agent and desktop app. Pick your tool, follow its steps, then run the test prompt at the end.

The skill is one folder, `meta-title-description-sop`, with a `SKILL.md` file, reference files and three Python scripts. Agents that support **Agent Skills** (the `SKILL.md` format) load it on their own when you ask for meta titles, descriptions, Open Graph tags, SEO briefs or audits. Tools without skill support can still use it as instructions or knowledge files.

## Why install it

Once installed, your agent writes and checks meta titles, meta descriptions and Open Graph tags the same way every time, using limits measured on Google in Nov 2026 instead of guesses. It fits into the work you already do:

| Your workflow | What the skill adds |
|---|---|
| Content generation | 3 title and 2 description options per page, each checked for length, pixel width and Zone 1 |
| SEO briefs (SCWS or any format) | A ready meta block: title, alternatives, description, og tags, H1 alignment, answer placement |
| Head tag creation | Escaped, ready-to-paste title, description, canonical, Open Graph and X tags |
| On-page SEO audits | Title, description, H1, snippet controls, canonical, dates and social tags for any live URL |
| Bulk audits | A whole crawl or CMS export checked in one command, with duplicates flagged and an Excel report |
| AEO, GEO and AI search optimization | Titles that read well as citation labels, descriptions whose first 80 chars carry the message, and checks for settings that block AI citations |

It saves the slow parts: counting characters, measuring pixel widths, checking the same rules on hundreds of URLs, and explaining to writers why a title got cut.

## What it costs in tokens

The skill is small, and agents load it in layers, so you pay only for what a task needs. Approximate sizes (English text, about 4 characters per token):

| What gets loaded | When | Approx. tokens |
|---|---|---|
| Skill name and description | Always, so the agent knows when to use it | about 250-300 |
| `SKILL.md` (rules, Zone 1 / Zone 2, content lookup, workflows) | When a meta task starts | about 3,000-3,500 |
| Full SOP (`references/meta-title-description-sop.md`) | Only for big jobs such as site audits or templates | about 4,700-5,400 |
| Live test (`references/live-test-2026-11.md`) | Rarely, when the evidence behind a number is needed | about 2,700-2,900 |
| One `meta_check.py` result (one title and description) | Each check | about 200 |

A normal task, such as writing and checking the meta tags for one page, adds roughly 3,500-4,500 tokens: about the length of a 3,000-word article, or about what your agent spends reading one long web page. That is not much, and it is far less than a round of weak tags that someone has to spot, re-prompt and fix by hand. Bulk audits stay cheap too, because the script reads the crawl file on your machine and returns only the results.

What you get for that: the agent works from measured limits and checks its own output with a script, instead of guessing lengths from memory and counting characters by eye. That usually means fewer rewrites and fewer review rounds.

## Quick install: one line for every desktop and CLI tool

One command installs the skill globally into every AI tool it finds on your computer, so it works in all your projects. Open a terminal and paste the line for your system.

**Windows (PowerShell):**

```powershell
irm https://raw.githubusercontent.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/main/install.ps1 | iex
```

**Mac or Linux (Terminal):**

```bash
curl -fsSL https://raw.githubusercontent.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/main/install.sh | bash
```

It copies the `meta-title-description-sop` folder into these global skills folders, only for the tools it finds:

| Tool | Global skills folder |
|---|---|
| Claude Code (terminal, desktop app, VS Code, JetBrains) | `~/.claude/skills/` |
| OpenAI Codex and Gemini CLI | `~/.agents/skills/` |
| Google Antigravity | `~/.gemini/config/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |
| Cursor and OpenCode | They read `~/.claude/skills/` and `~/.agents/skills/`; their own folders are used only when neither of those was set up |

If it finds none of these tools, it installs to `~/.claude/skills/` and `~/.agents/skills/`, the two folders most agents read. It replaces only an older copy of this one skill folder and touches nothing else. Restart your tools afterwards.

* **Read it before you run it:** download [install.ps1](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/install.ps1) or [install.sh](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/blob/main/install.sh), read it (it is short), then run `powershell -ExecutionPolicy Bypass -File install.ps1` or `bash install.sh`. In a cloned repository you can also double-click `install.cmd` on Windows.
* **Pick the tools yourself:** `-Tools claude,antigravity` (Windows) or `--tools claude,antigravity` (Mac and Linux). Names: `claude`, `agents`, `antigravity`, `copilot`, `cursor`, `opencode`.
* **Install a fixed version:** `-Ref v1.0.0` or `--ref v1.0.0` installs a release tag instead of the latest files.
* **Web and chat apps** (Claude.ai, the Claude chat apps and ChatGPT) cannot be set up from a script: upload the ZIP as shown in their sections below.

The rest of this guide is the manual route, tool by tool.

## Before you start

1. **Get the skill folder.** Either:
   * download `meta-title-description-sop.zip` from the [latest release](https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search/releases/latest), or
   * clone the repository: `git clone https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search.git` (the folder is `skill/meta-title-description-sop/`).
2. **Python 3** is needed only for the scripts (checks and audits). The writing rules work without it. On Windows the command is `py`; on Mac and Linux it is `python3`.

In the commands below, the ZIP is in your Downloads folder. Unzipping it creates the `meta-title-description-sop` folder inside the target folder.

---

## Claude Code (terminal, desktop app Code tab, VS Code and JetBrains)

1. Make the skills folder and unzip the skill into it.
   * Windows (PowerShell):
     ```powershell
     New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
     Expand-Archive "$HOME\Downloads\meta-title-description-sop.zip" -DestinationPath "$HOME\.claude\skills" -Force
     ```
   * Mac or Linux:
     ```bash
     mkdir -p ~/.claude/skills && unzip -o ~/Downloads/meta-title-description-sop.zip -d ~/.claude/skills
     ```
2. Start a new Claude Code session.
3. For one project only, use `.claude/skills/` inside that project instead of your home folder.

## Claude.ai (web) and the Claude desktop and mobile chat apps

1. Open **Settings**, then **Capabilities**, and turn on **Code execution and file creation**.
2. Go to **Customize**, then **Skills**.
3. Click **+**, then **Create skill**, then **Upload a skill**.
4. Choose `meta-title-description-sop.zip` (do not unzip it).
5. Make sure the skill is switched on. It now works in your chats.

## ChatGPT

**With Skills (Business, Enterprise, Edu and Healthcare workspaces):**
1. Open **Skills** in ChatGPT (under your workspace tools).
2. Click **Create**, then **Upload from your computer**.
3. Choose `meta-title-description-sop.zip`.

**Without Skills (any paid plan): use a custom GPT.**
1. Go to **Explore GPTs**, then **Create**, then **Configure**.
2. Paste the text of `SKILL.md` (without the top block between the `---` lines) into **Instructions**. If it is over the Instructions limit, paste the sections from "Core numbers" to "Writing rules" and upload the full `SKILL.md` as a Knowledge file.
3. Upload `references/meta-title-description-sop.md`, `references/live-test-2026-11.md` and the three files in `scripts/` as **Knowledge**.
4. Turn on **Code Interpreter and Data Analysis** so the GPT can run the scripts.

## OpenAI Codex (CLI, IDE extension and Codex app)

1. Unzip into the shared agents folder:
   * Windows: `Expand-Archive "$HOME\Downloads\meta-title-description-sop.zip" -DestinationPath "$HOME\.agents\skills" -Force`
   * Mac or Linux: `mkdir -p ~/.agents/skills && unzip -o ~/Downloads/meta-title-description-sop.zip -d ~/.agents/skills`
2. Restart Codex.
3. For Codex cloud tasks, commit the folder to your repository under `.agents/skills/`.

## Gemini CLI

1. Install straight from GitHub (no download needed):
   ```bash
   gemini skills install https://github.com/albertalbs/meta-title-description-lengths-for-seo-ai-search --path skill/meta-title-description-sop
   ```
   Or from the downloaded file: `gemini skills install ~/Downloads/meta-title-description-sop.skill` (the `.skill` file is in the same release).
2. This installs for your user (`~/.gemini/skills/`). For one project only, add `--scope workspace` (it goes to `.gemini/skills/` in the project).
3. Check it with `gemini skills list`, then start a new Gemini CLI session.
4. Manual option: unzip the ZIP into `~/.gemini/skills/` (Gemini CLI also reads `~/.agents/skills/`).

## Google Antigravity

1. Unzip the skill into the global skills folder so it works in every workspace:
   * Windows (PowerShell):
     ```powershell
     New-Item -ItemType Directory -Force "$HOME\.gemini\config\skills" | Out-Null
     Expand-Archive "$HOME\Downloads\meta-title-description-sop.zip" -DestinationPath "$HOME\.gemini\config\skills" -Force
     ```
   * Mac or Linux:
     ```bash
     mkdir -p ~/.gemini/config/skills && unzip -o ~/Downloads/meta-title-description-sop.zip -d ~/.gemini/config/skills
     ```
2. For one workspace only, put the folder in `.agents/skills/` at the workspace root instead.
3. Older Antigravity versions read `~/.gemini/antigravity/skills/` (global) and `.agent/skills/` (workspace); use those if the new folders are not picked up.
4. Restart Antigravity, open the agent side panel, and check the skill is listed under **Customizations**.

## Cursor

1. Unzip into `~/.cursor/skills/` (Cursor also reads `~/.claude/skills/` and `~/.agents/skills/`).
2. For one project, use `.cursor/skills/` inside the project.
3. Restart Cursor and use Agent mode.

## GitHub Copilot (VS Code agent mode and Copilot CLI)

1. Unzip into `~/.copilot/skills/`, or for one repository into `.github/skills/` and commit it.
2. Reload VS Code (or restart Copilot CLI) and use agent mode.

## OpenCode

1. Unzip into `~/.config/opencode/skills/` (OpenCode also reads `~/.agents/skills/` and `~/.claude/skills/`).
2. Restart OpenCode.

## Other agents (Windsurf, Cline, Roo Code, Aider and others)

* If your tool supports Agent Skills, unzip the folder into its skills folder (see its docs).
* If not, put the folder inside a `skills` folder in your project (so the path is `skills/meta-title-description-sop/SKILL.md`) and add this line to your rules file (`AGENTS.md`, `.windsurfrules`, `.clinerules` or similar):
  `For meta titles, meta descriptions, Open Graph tags, SEO briefs and meta audits, follow skills/meta-title-description-sop/SKILL.md and run its scripts.`

## No AI tool: run the scripts yourself

```bash
cd meta-title-description-sop/scripts
python3 meta_check.py --title "Your title" --description "Your description" --keyword "primary keyword"
python3 page_audit.py https://example.com/page
python3 meta_check.py --csv crawl.csv --out meta-audit.xlsx
```

---

## Test it

Ask your agent any of these (swap in your own URL, file or keyword):

| Workflow | Try this prompt |
|---|---|
| Content generation | Write a meta title and meta description for https://example.com/your-page, then check them. |
| Draft in your folder | Write the meta tags for the draft in `content.md` and show Zone 1 for each option. |
| SEO brief | Add the meta block to the SEO brief in `brief-meta-title-length.md`. |
| Head tags | Make ready-to-paste head tags, with Open Graph and X tags, for https://example.com/your-page. |
| On-page audit | Audit the title, description and social tags of https://example.com/your-page and give me fixes that pass. |
| Bulk audit | Check every title and description in `crawl.csv` and give me the top 20 fixes as an Excel file. |
| Rewrite diagnosis | Google shows a different title for https://example.com/your-page. Why, and what should I change? |
| Video page | This is a video page: write a title that fits an AI Overview video card. |
| Templates | Build a title and description template for our city service pages, and check it with the longest city name. |
| AI search | Check whether https://example.com/your-page can be cited in AI Overviews and AI Mode, and fix its title for AI citation labels. |

A working install answers with title and description options, their character counts and pixel widths, the Zone 1 text, and PASS, WARN or FAIL results. If the agent does not mention Zone 1 or the checks, it has not loaded the skill: check the folder path, make sure `SKILL.md` sits directly inside `meta-title-description-sop/`, and restart the tool.

## Update or remove

* **Update:** download the new release and unzip it over the old folder (or re-upload the ZIP in Claude.ai or ChatGPT).
* **Remove:** delete the `meta-title-description-sop` folder, or switch the skill off in the app settings.

Install folders checked against each tool's documentation in Oct and Nov 2026 (Antigravity: [Agent skills](https://antigravity.google/docs/skills); Gemini CLI: [Agent Skills](https://geminicli.com/docs/cli/skills/)). Tools change their paths from time to time; if the skill does not load, check your tool's docs for its current skills folder.

---

Skill by Albert Adaikkalam ([bestseo-tips](https://bestseo.tips)). Apache 2.0; keep the NOTICE file when you share it.
