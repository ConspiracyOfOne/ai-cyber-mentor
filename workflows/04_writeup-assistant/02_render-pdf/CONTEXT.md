# 02_render-pdf - style and export commercial PDF report

One job: apply a built-in or custom CSS theme to a `pentest-report.md` file and render a clean, print-ready HTML and PDF deliverable (plus optional blog embed snippet).

## Inputs
- Working (this run): `../01_draft/output/<slug>-pentest-report.md` (or any user-specified `pentest-report.md`)
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Reference (every run): `../../../_shared/writeup-standard.md`
- Reference (every run): `references/theme-customization.md`
- Themes (built-in): `../../../_templates/report-themes/` (`corporate-classic`, `executive-modern`, `minimal-print`, `_custom-starter`)
- Custom themes (optional local): `setup/report-themes/`

Do NOT load: `01_lab-coach/`, `02_methodology-builder/`, `03_cheatsheet-builder/`, or `05_skill-finder/`.

## Process
1. **Select or Customize Theme:** Confirm which theme to apply (`corporate-classic`, `executive-modern`, `minimal-print`, or a custom theme in `setup/report-themes/<name>/`). If the learner wants custom styling (new palette, fonts, layout, logo placement), follow `references/theme-customization.md` to create or edit `setup/report-themes/<name>/style.css` first.
2. **Apply Branding & Frontmatter Overrides:** Confirm the report's YAML frontmatter carries any desired overrides (`theme`, `primary_color`, `accent_color`, `logo`, `classification`).
3. **Render HTML & PDF:** Run from the workspace root:
   `python _tools/render_report.py <path-to-pentest-report.md> --theme <theme-name> --out workflows/04_writeup-assistant/02_render-pdf/output`
   - `_tools/render_report.py` generates a styled print-ready `.html` file (with Cover Page, TOC, auto-computed Severity KPI bar, styled Finding Metadata Cards, bordered figures, and running confidential footer) and automatically exports `.pdf` via local Edge/Chrome headless or WeasyPrint when available.
   - If no headless browser or WeasyPrint is available, instruct the learner to open the generated `.html` in any browser and use **Print -> Save as PDF** (with *Background graphics* enabled).
4. **Emit Blog Embed Snippet (if paired with walkthrough):** Provide the ready-to-paste PDF download + `<embed>` block matching the user's blog framework in `setup/my-voice.md`.

## Outputs
- `output/<slug>-pentest-report.html` (styled print-ready HTML)
- `output/<slug>-pentest-report.pdf` (final commercial PDF report, when headless browser / WeasyPrint is available)

## Check
The learner opens the rendered PDF (or HTML print preview) and visually confirms: cover page layout, severity KPI counts, table wrapping, screenshot legibility/redactions, page breaks, and running footer before approving delivery into the configured `Reports Folder` (using `Reports Organization` and `Report Filename Pattern`) and/or `Blog Assets Folder` in `setup/profile.md`.
