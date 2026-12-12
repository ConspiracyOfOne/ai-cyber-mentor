# 04_writeup-assistant - walkthroughs, pentest reports & styled PDFs

One job: route lab write-up and commercial penetration test report generation through two checked stages (Markdown drafting -> themed PDF rendering), plus optional writing-style extraction.

## Stage Routing

| If you are... | Go to | Stop at |
|---|---|---|
| drafting a blog walkthrough + commercial pentest report from lab notes/artifacts | [01_draft](01_draft/CONTEXT.md) | anti-slop lint (`_tools/check_writing.py`), accuracy & evidence hygiene check |
| styling, customizing a theme, or rendering a `pentest-report.md` to PDF | [02_render-pdf](02_render-pdf/CONTEXT.md) | visual PDF / QA contact-sheet inspection |
| extracting a new user's writing style from existing blog posts | [references/style-extractor.md](references/style-extractor.md) | `setup/my-voice.md` approved |

## Modes Supported
- **Paired Deliverable (Default):** Produces both `walkthrough.md` (your personal blog style with first-time `Command Breakdown:` blocks, online Tier 1/Tier 2 concept research, and embedded/linked report section) AND `pentest-report.md` -> styled PDF (`executive-modern` default, or `executive-dark` / `corporate-classic` / `minimal-print`).
- **Walkthrough Only:** Produces `walkthrough.md` with anti-slop audit, Command Breakdowns, and verified references without a companion pentest report.
- **Exam / Standalone Report:** Produces `pentest-report.md` -> styled PDF only (ideal for HTB CPTS, OSCP, CRTP, CAPE mock reports).
- **Direct Re-Style / Re-Render:** Jump straight to [02_render-pdf](02_render-pdf/CONTEXT.md) on any existing `pentest-report.md` to swap themes or customize CSS styling.
