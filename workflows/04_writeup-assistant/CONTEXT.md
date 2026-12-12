# 04_writeup-assistant - walkthroughs, pentest reports & styled PDFs

One job: route lab write-up and commercial penetration test report generation through two checked stages (Markdown drafting -> themed PDF rendering), plus optional writing-style extraction.

## Stage Routing

| If you are... | Go to | Stop at |
|---|---|---|
| drafting a blog walkthrough + commercial pentest report from lab notes/artifacts | [01_draft](01_draft/CONTEXT.md) | human accuracy & evidence hygiene check |
| styling, customizing a theme, or rendering a `pentest-report.md` to PDF | [02_render-pdf](02_render-pdf/CONTEXT.md) | visual PDF inspection |
| extracting a new user's writing style from existing blog posts | [references/style-extractor.md](references/style-extractor.md) | `setup/my-voice.md` approved |

## Modes Supported
- **Paired Deliverable (Default):** Produces both `walkthrough.md` (your personal blog style, including an embedded/linked report section) AND `pentest-report.md` -> styled PDF.
- **Exam / Standalone Report:** Produces `pentest-report.md` -> styled PDF only (ideal for HTB CPTS, OSCP, CRTP, CAPE mock reports).
- **Direct Re-Style / Re-Render:** Jump straight to [02_render-pdf](02_render-pdf/CONTEXT.md) on any existing `pentest-report.md` to swap themes or customize CSS styling.
