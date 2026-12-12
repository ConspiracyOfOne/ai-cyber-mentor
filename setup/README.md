# Setup Guide — ai-cyber-mentor

Configure your personal Obsidian vault paths, coaching defaults, branding, and writing voice once. Both `setup/profile.md` and `setup/my-voice.md` are **gitignored**, so this repository stays clean and safe to publish or update via Git.

## Installation Modes

1. **Standalone Repo (Recommended):** Clone `ai-cyber-mentor` anywhere (e.g., `~/Projects/ai-cyber-mentor`) and point `setup/profile.md` at your existing Obsidian vault path.
2. **Drop-In Vault Subfolder:** Clone `ai-cyber-mentor` inside your Obsidian vault (e.g., `MyVault/_mentor/`) and set `vault_root: ..` in `setup/profile.md`.

## Option 1: AI-Assisted Setup (Recommended)

Open your CLI coding agent (Claude Code, Codex CLI, Gemini CLI, Antigravity, OpenCode, etc.) inside `ai-cyber-mentor` and paste:

```text
Read AGENTS.md and setup/questionnaire.md. Interview me through the setup questions, create my gitignored setup/profile.md from setup/profile.example.md, and either copy setup/my-voice.example.md or extract my writing style from my sample blog posts into setup/my-voice.md. When finished, run python -I _tools/links.py and report any issues.
```

## Option 2: Manual Setup

1. Copy the starter files:
   - `setup/profile.example.md` → `setup/profile.md`
   - `setup/my-voice.example.md` → `setup/my-voice.md`
2. Open `setup/profile.md` and fill in:
   - Your **Obsidian vault root** and folders for **Methodologies** and **Cheat Sheets**
   - `link_style`: `obsidian` (`[[Note Name]]`) or `markdown` (`[Note Name]({relative/path}.md)`)
   - Your **default coaching mode** (`guided`, `exam-prep`, or `pair`) and active **cert track**
   - Your **PDF report branding** (assessor/company name, acronym, contact email, default theme, classification banner)
3. Open `setup/my-voice.md` and customize your blog walkthrough tone, frontmatter schema, and section flow.
4. *(Optional)* Install external pentest skills if desired — see [_shared/skill-routing.md](../_shared/skill-routing.md) or run `workflows/05_skill-finder/CONTEXT.md`.
5. *(Optional)* Verify workspace links and scripts:
   ```bash
   python -I _tools/links.py
   ```

## CLI Agent Compatibility Notes

| CLI Agent / Model | Entry File Loaded Automatically |
|---|---|
| OpenAI Codex CLI, OpenCode, Google Antigravity, generic ICM agents | `AGENTS.md` |
| Anthropic Claude Code | `CLAUDE.md` (1-line pointer `@AGENTS.md`) |
| Google Gemini CLI | `GEMINI.md` (1-line pointer `@./AGENTS.md`) |
| GitHub Copilot | `.github/copilot-instructions.md` (1-line pointer) |
| Aider / Cline / DeepSeek CLI wrappers | Pass `AGENTS.md` as read-only context or system instructions |
