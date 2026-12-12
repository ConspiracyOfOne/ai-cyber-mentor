# ai-cyber-mentor

An **Interpretable Context Methodology (ICM)** cybersecurity mentorship workspace for learning Penetration Testing and Red Teaming across certifications (**HTB CPTS, OSCP, CRTP, CRTO, HTB CWES, HTB CAPE**, and custom tracks).

Designed to work with any CLI AI coding agent (**Claude Code, OpenAI Codex CLI, Gemini CLI, Google Antigravity, OpenCode, GitHub Copilot**, and DeepSeek-backed CLI clients) and integrate cleanly with any **Obsidian vault** (or plain Markdown notes).

## Features

1. **Lab Guide & Coach (`workflows/01_lab-coach`)** — Ingests command outputs, logs, screenshots, and errors from authorized labs. Supports three selectable modes (**Guided** default, **Exam-Prep** strict Socratic L1→L3, **Pair** direct commands + reasoning) and ends every lab with a structured debrief proposing new Methodology and Cheat Sheet updates.
2. **Methodology Builder (`workflows/02_methodology-builder`)** — Creates or updates checklist-driven methodology notes (Goal, Prerequisites, Resources, Steps, Tools, `IF → THEN` triage cues) with a **Stage-then-Approve** safety gate before writing to your Obsidian vault.
3. **Cheat Sheet Builder (`workflows/03_cheatsheet-builder`)** — Creates or updates exam-fast cheat sheets (YAML frontmatter, Overview/When to Use, Quick Reference Table, Scenario/OS commands with `<PLACEHOLDERS>`, flags, expected signals, and Troubleshooting/OPSEC).
4. **Write-up & Commercial Pentest Report Assistant (`workflows/04_writeup-assistant`)** — Converts lab notes and artifacts into a linked pair:
   - **Blog Walkthrough** (`walkthrough.md`) matched to your personal writing voice (includes a built-in **Style Extractor**).
   - **Commercial Penetration Test Report** (`pentest-report.md` + styled **PDF** via `_tools/render_report.py` with 3 swappable CSS themes: `corporate-classic`, `executive-modern`, `minimal-print`, plus custom theme support).
5. **Skill Finder (`workflows/05_skill-finder`)** — Searches `skills.sh` and curated GitHub repositories for relevant pentest agent skills, runs a mandatory **Audit-Before-Install** check on `SKILL.md` and scripts, and registers approved skills in `_shared/skill-routing.md`.
6. **Extensible by Design** — Stamp `_templates/capability/` into `workflows/NN_<name>/`, write its `CONTEXT.md`, and add one row to `AGENTS.md`.

## Requirements

| Requirement | Required? | Purpose |
|---|---|---|
| A CLI AI agent (Claude Code, Codex CLI, Gemini CLI, Antigravity, OpenCode, etc.) | **Yes** | Reads `AGENTS.md` and executes ICM workflows |
| Obsidian (or any Markdown editor) | Optional | Stores your evolving Methodologies and Cheat Sheets |
| Python 3.9+ | Optional | Runs `_tools/links.py`, `_tools/index.py`, and `_tools/render_report.py` (standard library only) |
| Microsoft Edge or Google Chrome (or `weasyprint`) | Optional | Auto-exports styled HTML reports to PDF (otherwise open HTML in any browser → Print → Save as PDF) |
| Node.js / `npx` | Optional | Used by `05_skill-finder` to search/install skills via `npx skills` |

## Setup

See [setup/README.md](setup/README.md) for full details. You can set up either **with an AI prompt** or **manually**:

### Option A: AI-Assisted Setup (Fastest)

Clone this repo (standalone anywhere on disk, or as a subfolder inside an Obsidian vault), open your CLI AI agent in the repo root, and paste:

```text
Read AGENTS.md and setup/README.md, then run setup/questionnaire.md with me one section at a time. Configure my local setup/profile.md and setup/my-voice.md (extracting my writing style if I provide sample blog posts), and verify everything with python -I _tools/links.py.
```

### Option B: Manual Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/ConspiracyOfOne/ai-cyber-mentor.git
   cd ai-cyber-mentor
   ```
2. Copy the example configuration files (both targets are gitignored so your personal paths and notes never leak to GitHub):
   ```bash
   cp setup/profile.example.md setup/profile.md
   cp setup/my-voice.example.md setup/my-voice.md
   ```
3. Edit `setup/profile.md` with your Obsidian vault path, methodology/cheat-sheet folder paths, link style (`obsidian` or `markdown`), target cert track, and PDF report branding.
4. Edit `setup/my-voice.md` (or ask your AI agent to extract your voice from 2–3 existing blog posts).
5. *(Optional)* Verify workspace integrity:
   ```bash
   python -I _tools/links.py
   ```

## Quick Start Examples

- **Start a lab:** *"Start a new lab record for `htb-example` (HTB CPTS track, Guided mode) using `workflows/01_lab-coach/CONTEXT.md`."*
- **Get coaching mid-lab:** Drop raw scans/screenshots in `labs/htb-example/artifacts/` and say *"Review `labs/htb-example/artifacts/nmap.txt` and guide my next steps."*
- **Build a methodology:** *"Use `02_methodology-builder` to create a Linux Privilege Escalation methodology from my lab debrief."*
- **Build a cheat sheet:** *"Use `03_cheatsheet-builder` to create a Ligolo-ng pivoting cheat sheet and link it to my Active Directory methodology."*
- **Create a walkthrough + styled PDF report:** *"Use `04_writeup-assistant` on `labs/htb-example/` with the `corporate-classic` PDF theme."*
- **Find a skill:** *"Use `05_skill-finder` to find and audit skills for Active Directory or web API testing."*

## Safety & Authorized Educational Use

This workspace is strictly built for **authorized educational environments** (Hack The Box, Pro Labs, TryHackMe, Hack Smarter, HackingHub, personal home labs, and certification exam prep). The AI acts as a mentor, methodology partner, and documentation coach—it never executes exploits on your behalf and never targets unauthorized systems. See [_shared/guardrails-and-scope.md](_shared/guardrails-and-scope.md).

## Adding New Capabilities

Want to add a new workflow (e.g., *Exam Mock Grader*, *Detection Engineering Mapper*, or *Flashcard Generator*)? Follow the 4-step extension recipe in [workflows/CONTEXT.md](workflows/CONTEXT.md).

## License

MIT — see [LICENSE](LICENSE).
