# ai-cyber-mentor

An **Interpretable Context Methodology (ICM)** cybersecurity mentorship workspace for learning Penetration Testing and Red Teaming across practical certifications (**HTB CPTS, OSCP, CRTP, CRTO, HTB CWES, HTB CAPE**, and custom tracks).

Designed to work with any CLI AI coding agent (**Claude Code, OpenAI Codex CLI, Gemini CLI, Google Antigravity, OpenCode, GitHub Copilot**, and DeepSeek-backed CLI clients) and integrate cleanly with any **Obsidian vault** or plain Markdown notes folder.

## Contents
- [Architecture & Workspace Map](#architecture--workspace-map)
- [Core Workflows](#core-workflows)
- [Writing Quality, Anti-Slop & Reputable Sources](#writing-quality-anti-slop--reputable-sources)
- [Commercial PDF Report Themes & Design System](#commercial-pdf-report-themes--design-system)
- [CLI Tools & Optional Python Extras](#cli-tools--optional-python-extras)
- [Requirements & Setup](#requirements--setup)
- [Quick Start Examples](#quick-start-examples)
- [Safety & Authorized Educational Use](#safety--authorized-educational-use)
- [Adding New Capabilities](#adding-new-capabilities)
- [License](#license)

---

## Architecture & Workspace Map

Each workflow runs independently or as part of a continuous lab-to-playbook learning loop. Agents load only `AGENTS.md`, the active workflow's `CONTEXT.md`, and its declared inputs.

```text
<Vault Root>/labs/<slug>/ (01_lab-coach: Guided | Exam-Prep | Pair)
   ├──> debrief.md proposes TTPs   ──> 02_methodology-builder ──> [Draft + Approve] ──> Vault Methodologies
   ├──> debrief.md proposes cmds   ──> 03_cheatsheet-builder  ──> [Draft + Approve] ──> Vault Cheat Sheets
   └──> notes + artifacts/         ──> 04_writeup-assistant
                                          ├── Stage 1 (drafts/01_draft)      ──> Walkthrough + Pentest Report (.md)
                                          └── Stage 2 (drafts/02_render-pdf) ──> Styled HTML + PDF + QA Sheet
```

| Folder | What It Holds |
|---|---|
| `workflows/` | Five modular ICM capabilities (`01` to `05`); all staged drafts and lab records write under `<Vault Root>` (default: gitignored `user_files/`), and `04_writeup-assistant` splits into `01_draft` and `02_render-pdf` |
| `_shared/` | Stable factory rules: scope/guardrails, coaching modes, formatting standards, anti-slop guide, reputable research sources, cert tracks, and skill routing |
| `_templates/` | Copyable stamps for labs, capabilities, methodologies, cheat sheets, walkthroughs, pentest reports, and 4 built-in PDF CSS themes |
| `_tools/` | Zero-dependency Python 3 utilities (`links.py`, `index.py`, `check_writing.py`, `render_report.py`) |
| `setup/` | Onboarding guide, questionnaire, example configs, plus gitignored `profile.md`, `my-voice.md`, `custom-sources.md`, `installed-skills.md`, and `report-themes/` |
| `user_files/` | Default gitignored `<Vault Root>` when no external vault is set (stores `labs/`, `drafts/`, `methodologies/`, `cheatsheets/`, `blogs/`, `reports/` so the repo stays clean for Git updates) |

---

## Core Workflows

1. **Lab Guide & Coach ([`workflows/01_lab-coach`](workflows/01_lab-coach/CONTEXT.md)):** Ingests command outputs, logs, screenshots, and errors from authorized labs. Supports three selectable modes (**Guided** default, **Exam-Prep** strict Socratic L1 to L3, **Pair** direct commands + reasoning) and ends every lab with a structured `debrief.md` proposing Methodology, Cheat Sheet, and Write-up updates.
2. **Methodology Builder ([`workflows/02_methodology-builder`](workflows/02_methodology-builder/CONTEXT.md)):** Creates or updates checklist-driven methodology notes (`Goal`, `Prerequisites`, `Resources`, checklist steps, `IF -> THEN` triage cues, `Tools`). Enforces Register B (ASD-STE100) via `_shared/anti-slop-guide.md`, lints staged drafts with `_tools/check_writing.py --mode reference`, and requires human approval before writing to your Obsidian vault.
3. **Cheat Sheet Builder ([`workflows/03_cheatsheet-builder`](workflows/03_cheatsheet-builder/CONTEXT.md)):** Creates or updates exam-fast cheat sheets (`Overview`, `Quick Reference`, scenario/OS command blocks with `<UPPER_SNAKE_PLACEHOLDERS>`, non-obvious flags, expected signals, and `Troubleshooting & OPSEC`). Enforces Register B (ASD-STE100), lints staged drafts with `_tools/check_writing.py --mode reference`, and stages before vault write.
4. **Write-up & Commercial Pentest Report Assistant ([`workflows/04_writeup-assistant`](workflows/04_writeup-assistant/CONTEXT.md)):** Runs a checked two-stage pipeline (`01_draft` -> `02_render-pdf`) supporting four modes (**Paired Deliverable** default, **Walkthrough Only**, **Standalone Exam Report**, and **Direct Re-Style / Re-Render**):
   - **Blog Walkthrough (`walkthrough.md`):** Matched to your personal voice in `setup/my-voice.md` (built via [`references/style-extractor.md`](workflows/04_writeup-assistant/references/style-extractor.md)), including first-time `Command Breakdown:` blocks and verified online vulnerability/attack explanations.
   - **Commercial Penetration Test Report (`pentest-report.md` -> PDF):** TCM Security / HTB CPTS 8-section schema with CVSS 3.1, `Severity Rationale`, `Test Boundary`, auto-computed Severity KPI bar, and 4 swappable PDF themes.
5. **Skill Finder ([`workflows/05_skill-finder`](workflows/05_skill-finder/CONTEXT.md)):** Searches `skills.sh` and curated GitHub repositories for pentest agent skills, runs a mandatory **Audit-Before-Install** check on `SKILL.md` and scripts, and registers approved skills in gitignored `setup/installed-skills.md`.

---

## Writing Quality, Anti-Slop & Reputable Sources

Every generated walkthrough, pentest report, methodology, and cheat sheet follows structured writing craft rules rather than generic LLM prose:

- **Dual-Register Anti-Slop System ([`_shared/anti-slop-guide.md`](_shared/anti-slop-guide.md)):** Synthesizes `avoid-ai-writing`, `unslop`, `humanizer`, `stop-slop`, `Wikipedia:Signs_of_AI_writing`, `aircraft-manual-anti-slop`, and `ASD-STE100`:
  - **Register A (Walkthrough Prose):** Bans em-dashes, AI clichés, triplets, negative parallelisms, false ranges, and throat-clearing while keeping natural human rhythm and your voice from `setup/my-voice.md`.
  - **Register B (Technical Precision / ASD-STE100):** Applies to pentest reports, remediations, command breakdowns, methodologies, and cheat sheets. Enforces <=20-word procedural steps, <=25-word descriptive sentences, active/imperative voice, consistent terminology, and proven facts only (no *"could potentially"*).
  - **Mandatory 2-Pass Rubric Gate:** Drafts run through `_tools/check_writing.py` and a 50-point Stop-Slop rubric (Directness, Rhythm, Trust, Authenticity, Density; pass threshold >=35/50).
- **First-Time `Command Breakdown:` Rule:** In walkthroughs, every offensive or enumeration tool gets a flag-by-flag `Command Breakdown:` starting with the binary as bullet #1 the first time it appears, and again whenever it switches to a distinct subcommand or protocol (for example, `nxc smb` vs. `nxc ldap` or `certipy find` vs. `certipy req`). Routine shell glue and repeat invocations are skipped.
- **Online Vulnerability & Terminology Research ([`_shared/reputable-sources.md`](_shared/reputable-sources.md)):** During walkthrough drafting (`01_draft`), first mentions of attacks, vulnerabilities, CVEs, AD ACL rights, or niche apps are researched online against a curated **Tier 1** (NVD, MITRE ATT&CK/CWE, Microsoft Learn/MSRC, OWASP, PortSwigger, RFCs, SpecterOps, official tool repos) and **Tier 2** (The Hacker Recipes, HackTricks, PayloadsAllTheThings, `adsecurity.org`, `dirkjanm.io`, `ired.team`, Semperis, CrowdStrike, SentinelOne, Rapid7, SEC Consult, BHIS) registry. Explanations are written inline in 2 to 4 sentences with verified links in `## References` (no `[^1]` footnotes; `[VERIFY-SOURCE]` if offline).
  - **Customizing Sources:** Copy `setup/custom-sources.example.md` to gitignored `setup/custom-sources.md` and add your own trusted domains (or extra blocklist rules) using `- [Source Name](https://domain.example) - Topics`. `_tools/check_writing.py` merges `setup/custom-sources.md` automatically on top of [`_shared/reputable-sources.md`](_shared/reputable-sources.md) without dirtying tracked files.

---

## Commercial PDF Report Themes & Design System

[`_tools/render_report.py`](_tools/render_report.py) converts `pentest-report.md` into standalone print-ready HTML and PDF using four built-in themes (plus unlimited custom themes in gitignored `setup/report-themes/`) guided by [`pdf-design-guidelines.md`](workflows/04_writeup-assistant/02_render-pdf/references/pdf-design-guidelines.md):

| Theme | Visual Style | Best For |
|---|---|---|
| `executive-modern` *(default)* | Clean white cover with dark-slate (`#0f172a`) top bar & indigo (`#4f46e5`) accent, rounded Severity KPI cards, dark code blocks, subtle shadows | Default commercial reports, HTB CPTS, HTB CAPE, clean executive deliverables |
| `executive-dark` | Full-bleed dark-slate (`#0f172a`) cover with inline geometric SVG mesh & indigo (`#4f46e5`) rule, subtle running header & footer, 2-column Executive Summary with stat & auto top-recommendations sidebar, severity-bordered Finding Cards, macOS-style dark terminal evidence frames | High-impact enterprise consulting reports, portfolio deliverables, modern dark-cover executive PDFs |
| `corporate-classic` | Centered white cover, navy (`#134f5c`) & cyan (`#4ba3d9`) headers, bordered 5-column Severity KPI bar, light-blue 2-column Finding Metadata Cards | Traditional TCM Security / classic consulting layout |
| `minimal-print` | High-contrast monochrome/muted slate palette, serif body text, clean borders, low-ink tables | Black-and-white printing, OSCP/CRTP exam submissions |

- **Zero-CSS Branding Overrides:** Configure defaults in `setup/profile.md` or override per report in YAML frontmatter (`theme`, `page_size: letter | a4`, `primary_color`, `accent_color`, `logo`, `classification`). See [`theme-customization.md`](workflows/04_writeup-assistant/02_render-pdf/references/theme-customization.md).
- **Evidence-First Finding Schema:** Combines TCM/CPTS structure (`CVSS Score`, `Risk`, `System`, `Tools Used`, `References`, `Evidence / Steps to Reproduce`, `Remediation`) with `Severity Rationale` and explicit `Test Boundary` fields.

---

## CLI Tools & Optional Python Extras

All scripts in `_tools/` run on **Python 3 standard library only** out of the box.

| Script | Purpose | Common Invocation & Key Flags |
|---|---|---|
| `_tools/links.py` | Validates all relative Markdown links, `@imports`, and workflow `## Inputs` | `python -I _tools/links.py` |
| `_tools/index.py` | Rebuilds `<labs_dir>/_index.md` (or any folder index) from frontmatter | `python -I _tools/index.py user_files/labs` |
| `_tools/check_writing.py` | Audits drafts for AI slop, em-dashes, placeholders, speculative report wording, unredacted flags, ASD-STE100 length, Command Breakdown IP/username drift, and `reputable-sources.md` domains | `python -I _tools/check_writing.py <file.md> [--mode walkthrough\|report\|reference] [--strict] [--target-ip <IP>] [--sources <path>]` (auto-detects mode from frontmatter/filename; supports multiple files) |
| `_tools/render_report.py` | Renders `pentest-report.md` to standalone HTML, auto-exports PDF via WeasyPrint or headless Edge/Chrome, and supports optional TOC resolution & QA grids | `python _tools/render_report.py <report.md> [--theme NAME] [--out DIR] [--html-only] [--qa] [--no-qa]` or `python _tools/render_report.py --list-themes` |

> **Why `python -I` vs. `python`?** Pure stdlib tools (`links.py`, `index.py`, `check_writing.py`) use `python -I` (isolated mode) cleanly. Run `render_report.py` with plain `python` (no `-I`) so it can auto-detect optional user-installed packages below.

### Optional Progressive Enhancements for `render_report.py`
`render_report.py` works with zero external packages. Installing these optional packages unlocks two automatic PDF upgrades:

```bash
pip install -r requirements-optional.txt
```

- **`pypdf`:** Enables automatic 2 to 3 pass Table of Contents page-number resolution when rendering via headless Edge/Chrome.
- **`pymupdf` + `pillow`:** Generates a 4-column visual QA page overview (`qa/<report-stem>-contact-sheet.png` inside the `--out` directory) automatically after PDF export (suppress with `--no-qa`, or request explicitly with `--qa`).

---

## Requirements & Setup

| Requirement | Required? | Purpose |
|---|---|---|
| A CLI AI agent (Claude Code, Codex CLI, Gemini CLI, Antigravity, OpenCode, Copilot) | **Yes** | Reads `AGENTS.md` and executes ICM workflows |
| Obsidian (or any Markdown editor) | Optional | Stores your evolving Methodologies and Cheat Sheets |
| Python 3.9+ | Optional | Runs `_tools/links.py`, `_tools/index.py`, `_tools/check_writing.py`, and `_tools/render_report.py` (stdlib only by default) |
| Microsoft Edge, Google Chrome, or `weasyprint` | Optional | Auto-exports styled HTML reports to PDF (otherwise open HTML in any browser -> Print -> Save as PDF with *Background graphics*) |
| `pypdf`, `pymupdf`, `pillow` | Optional | Progressive enhancements for Edge/Chrome TOC page numbering and 4-column QA contact sheets |
| Node.js / `npx` | Optional | Used by `05_skill-finder` to search and install skills via `npx skills` |

See [setup/README.md](setup/README.md) for complete setup details. You can configure the workspace either **with an AI prompt** or **manually**:

### Option A: AI-Assisted Setup (Fastest)

Clone this repo (standalone anywhere on disk, or as a subfolder inside an Obsidian vault), open your CLI AI agent in the repo root, and paste:

```text
Read AGENTS.md and setup/README.md, then run setup/questionnaire.md with me one section at a time. Configure my local setup/profile.md and setup/my-voice.md (extracting my writing style if I provide 3 to 6 sample blog posts), and verify everything with python -I _tools/links.py.
```

### Option B: Manual Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/ConspiracyOfOne/ai-cyber-mentor.git
   cd ai-cyber-mentor
   ```
2. Copy the example configuration files (both targets are gitignored so personal paths and notes never leak to Git):
   ```bash
   cp setup/profile.example.md setup/profile.md
   cp setup/my-voice.example.md setup/my-voice.md
   ```
3. Edit `setup/profile.md` with your Obsidian vault path, methodology/cheat-sheet folder paths, link style (`obsidian` or `markdown`), target cert track, `default_pdf_theme`, `default_page_size` (`letter` or `a4`), and report branding/color overrides.
4. Edit `setup/my-voice.md` (or ask your AI agent to extract your voice from 3 to 6 existing blog posts using [`workflows/04_writeup-assistant/references/style-extractor.md`](workflows/04_writeup-assistant/references/style-extractor.md)).
5. *(Optional)* Copy `setup/custom-sources.example.md` to gitignored `setup/custom-sources.md` if you want to add personal trusted security domains or custom blocklist rules.
6. *(Optional)* Verify workspace integrity and run the stdlib test suite:
   ```bash
   python -I _tools/links.py
   python -I -m unittest discover -s tests -v
   ```

---

## Quick Start Examples

### Agent Prompts
- **Start a lab:** *"Start a new lab record for `htb-example` (HTB CPTS track, Guided mode) using `workflows/01_lab-coach/CONTEXT.md`."*
- **Get coaching mid-lab:** Drop raw scans/screenshots in `<Vault Root>/labs/htb-example/artifacts/` (default: `user_files/labs/htb-example/artifacts/`) and say *"Review my `nmap.txt` artifact and guide my next steps."*
- **Build a methodology:** *"Use `02_methodology-builder` to create a Linux Privilege Escalation methodology from my lab debrief."*
- **Build a cheat sheet:** *"Use `03_cheatsheet-builder` to create a Ligolo-ng pivoting cheat sheet and link it to my Active Directory methodology."*
- **Extract your blog voice:** *"Run `workflows/04_writeup-assistant/references/style-extractor.md` on these 4 blog posts to build my `setup/my-voice.md`."*
- **Create a paired walkthrough + styled PDF report:** *"Use `04_writeup-assistant` on `<Vault Root>/labs/htb-example/` with the `executive-dark` PDF theme."*
- **Create a standalone exam report:** *"Use `04_writeup-assistant` in Standalone Exam Report mode on `<Vault Root>/labs/cpts-mock/` with `executive-modern`."*
- **Create a custom PDF theme:** *"Use `02_render-pdf` and `pdf-design-guidelines.md` to create a custom theme in `setup/report-themes/my-brand/style.css`."*
- **Find and audit a skill:** *"Use `05_skill-finder` to find and audit skills for Active Directory or web API testing."*

### Direct CLI Commands
```bash
# Audit a walkthrough draft for AI slop, blocked/unlisted sources, and Command Breakdown IP drift
python -I _tools/check_writing.py user_files/drafts/01_draft/lab-walkthrough.md --mode walkthrough --target-ip 10.10.11.42

# Audit a commercial pentest report strictly (treat warnings as failures)
python -I _tools/check_writing.py user_files/drafts/01_draft/lab-pentest-report.md --mode report --strict

# Render a pentest report with executive-dark and generate a 4-column visual QA contact sheet
python _tools/render_report.py user_files/drafts/01_draft/lab-pentest-report.md --theme executive-dark --qa --out user_files/drafts/02_render-pdf

# List all built-in and custom PDF themes
python _tools/render_report.py --list-themes

# Validate workspace links and rebuild the lab index
python -I _tools/links.py
python -I _tools/index.py user_files/labs
```

---

## Safety & Authorized Educational Use

This workspace is built strictly for **authorized educational environments** (Hack The Box, Pro Labs, TryHackMe, Hack Smarter, HackingHub, personal home labs, and certification exam prep). The AI acts as a mentor, methodology partner, and documentation coach: it never executes exploits on your behalf and never targets unauthorized systems. See [_shared/guardrails-and-scope.md](_shared/guardrails-and-scope.md).

## Adding New Capabilities

Want to add a new workflow (for example, *Exam Mock Grader*, *Detection Engineering Mapper*, or *Flashcard Generator*)? Follow the 4-step extension recipe in [workflows/CONTEXT.md](workflows/CONTEXT.md).

## License

MIT. See [LICENSE](LICENSE).
