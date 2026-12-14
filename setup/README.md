# Setup Guide - ai-cyber-mentor

Configure your personal Obsidian vault paths, coaching defaults, report branding, and writing voice once. `setup/profile.md`, `setup/my-voice.md`, `setup/custom-sources.md`, `setup/installed-skills.md`, `setup/report-themes/`, and the default `user_files/` folder are **gitignored**, so this repository stays clean and safe to publish or update via Git.

## Installation Modes

1. **Standalone Repo with External Vault (Recommended):** Clone `ai-cyber-mentor` anywhere (e.g., `~/Projects/ai-cyber-mentor`) and point `Vault Root` in `setup/profile.md` at your existing Obsidian vault path. All drafts (`<Vault Root>/drafts/{01_draft,02_render-pdf,...}`) and lab records (`<Vault Root>/labs/`) live inside your vault, leaving the repo completely clean.
2. **Standalone Repo without External Vault (Zero-Config Default):** Leave `Vault Root` blank (or set `user_files`) during onboarding. All user-generated files (`labs/`, `drafts/`, `methodologies/`, `cheatsheets/`, `blogs/`, `reports/`) are stored inside gitignored `user_files/` at the workspace root.
3. **Drop-In Vault Subfolder:** Clone `ai-cyber-mentor` inside your Obsidian vault (e.g., `MyVault/_mentor/`) and set `Vault Root: ..` in `setup/profile.md`.

## Option 1: AI-Assisted Setup (Recommended)

Open your CLI coding agent (Claude Code, Codex CLI, Gemini CLI, Antigravity, OpenCode, etc.) inside `ai-cyber-mentor` and paste:

```text
Read AGENTS.md and setup/questionnaire.md. Interview me through the setup questions, create my gitignored setup/profile.md from setup/profile.example.md, and either copy setup/my-voice.example.md or extract my writing style from 3 to 6 of my sample blog posts into setup/my-voice.md. When finished, run python -I _tools/links.py and report any issues.
```

## Option 2: Manual Setup

1. Copy the starter files:
   - `setup/profile.example.md` -> `setup/profile.md`
   - `setup/my-voice.example.md` -> `setup/my-voice.md`
2. Open `setup/profile.md` and fill in:
   - Your **Obsidian vault root** (leave blank or set `user_files` to use gitignored `user_files/` at the repo root) and folders for **Labs**, **Drafts**, **Methodologies**, and **Cheat Sheets**
   - `link_style`: `obsidian` (`[[Note Name]]`) or `markdown` (`[Note Name]({relative/path}.md)`)
   - Your optional **blog and report delivery folders** (`Blog Posts Folder`, `Blog Posts Subfolders`, `Blog Assets Folder`, `Blog Framework`, `Reports Folder`, `Reports Organization`, `Report Filename Pattern`, and optional Obsidian copy folders; all `stage-then-approve`)
   - Your **default coaching mode** (`guided`, `exam-prep`, or `pair`) and active **cert track**
   - Your **PDF report defaults**: `default_pdf_theme` (`executive-modern` [default], `executive-dark`, `corporate-classic`, `minimal-print`, or a custom theme in `setup/report-themes/`), `default_page_size` (`letter` or `a4`), branding (assessor/org name, acronym, contact email, classification banner), and optional logo/color overrides
3. Open `setup/my-voice.md` and customize your blog walkthrough tone, frontmatter schema, `Command Breakdown:` conventions, and section flow (or run [`workflows/04_writeup-assistant/references/style-extractor.md`](../workflows/04_writeup-assistant/references/style-extractor.md) on 3 to 6 existing posts).
4. *(Optional)* Copy `setup/custom-sources.example.md` -> gitignored `setup/custom-sources.md` to add personal trusted security research domains or extra exclusions (automatically merged by `_tools/check_writing.py` on top of [`_shared/reputable-sources.md`](../_shared/reputable-sources.md)).
5. *(Optional)* Install optional Python PDF enhancements for Edge/Chrome 2-pass TOC page numbers and 4-column visual QA contact sheets:
   ```bash
   pip install -r requirements-optional.txt
   ```
   *(Not required: `_tools/render_report.py`, `_tools/check_writing.py`, `_tools/links.py`, and `_tools/index.py` all run zero-dependency on Python 3 stdlib by default.)*
6. *(Optional)* Install external pentest skills if desired. See [_shared/skill-routing.md](../_shared/skill-routing.md) or run [`workflows/05_skill-finder/CONTEXT.md`](../workflows/05_skill-finder/CONTEXT.md) (approved installs are logged in gitignored `setup/installed-skills.md`).
7. *(Optional)* Verify workspace links and scripts:
   ```bash
   python -I _tools/links.py
   python _tools/render_report.py --list-themes
   ```

## CLI Agent Compatibility Notes

| CLI Agent / Model | Entry File Loaded Automatically |
|---|---|
| OpenAI Codex CLI, OpenCode, Google Antigravity, generic ICM agents | `AGENTS.md` |
| Anthropic Claude Code | `CLAUDE.md` (1-line pointer `@AGENTS.md`) |
| Google Gemini CLI | `GEMINI.md` (1-line pointer `@./AGENTS.md`) |
| GitHub Copilot | `.github/copilot-instructions.md` (1-line pointer) |
| Aider / Cline / DeepSeek CLI wrappers | Pass `AGENTS.md` as read-only context or system instructions |
