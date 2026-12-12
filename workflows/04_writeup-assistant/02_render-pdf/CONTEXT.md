# 02_render-pdf - style and export commercial PDF report

One job: apply a built-in or custom CSS theme to a `pentest-report.md` file and render a clean, publication-grade HTML and PDF deliverable (plus visual QA contact sheet and optional blog embed snippet).

## Inputs
- Working (this run): `../01_draft/output/<slug>-pentest-report.md` (or any user-specified `pentest-report.md`)
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Reference (every run): `../../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../../_shared/writeup-standard.md`
- Reference (every run): `references/theme-customization.md`
- Reference (every run): `references/pdf-design-guidelines.md`
- Themes (built-in): `../../../_templates/report-themes/` (`executive-modern` [default], `executive-dark`, `corporate-classic`, `minimal-print`, `_custom-starter`)
- Custom themes (optional local): `setup/report-themes/`

Do NOT load: `01_lab-coach/`, `02_methodology-builder/`, `03_cheatsheet-builder/`, or `05_skill-finder/`.

## Process
1. **Select or Customize Theme:** Confirm which theme to apply (`executive-modern` [default], `executive-dark` [dark full-bleed cover, 2-col Exec Summary sidebar, finding cards, dark terminal frames], `corporate-classic`, `minimal-print`, or a custom theme in `setup/report-themes/<name>/`). If the learner wants custom styling, follow `references/theme-customization.md` and `references/pdf-design-guidelines.md` to create or edit `setup/report-themes/<name>/style.css`.
2. **Apply Branding & Frontmatter Overrides:** Confirm YAML frontmatter overrides (`theme`, `page_size: letter | a4`, `primary_color`, `accent_color`, `logo`, `classification`).
3. **Render HTML, PDF & QA Sheet:** Run from the workspace root:
   ```bash
   python _tools/render_report.py <path-to-pentest-report.md> --theme <theme-name> --out workflows/04_writeup-assistant/02_render-pdf/output
   ```
   - `_tools/render_report.py` runs zero-dependency by default and automatically exports `.pdf` via WeasyPrint or headless Edge/Chrome when installed (falling back to print-ready HTML for browser **Print -> Save as PDF** with *Background graphics* enabled).
   - Progressive enhancements activate automatically when optional packages are installed: WeasyPrint resolves TOC page numbers natively via CSS `target-counter()`, `pypdf` performs 2-3 pass TOC page-number resolution under Edge/Chrome, and `PyMuPDF` + `Pillow` generate a 4-column visual QA grid (`output/qa/<slug>-pentest-report-contact-sheet.png`, naming pattern `qa/<report-stem>-contact-sheet.png`, controllable via `--qa` / `--no-qa`).
4. **Emit Blog Embed Snippet (if paired with walkthrough):** Provide the ready-to-paste PDF download + `<embed>` block matching the user's blog framework in `setup/my-voice.md`.

## Outputs
- `output/<slug>-pentest-report.html` (styled print-ready HTML)
- `output/<slug>-pentest-report.pdf` (final commercial PDF report, when headless browser / WeasyPrint is available)
- `output/qa/<slug>-pentest-report-contact-sheet.png` (4-column visual QA page overview, when `PyMuPDF` + `Pillow` are installed)

## Check
Inspect the rendered PDF (and `qa/<slug>-pentest-report-contact-sheet.png` when generated) against the **Stage 2 Visual QA Checklist** in `references/pdf-design-guidelines.md` (cover page bleed, TOC hierarchy/page numbers, KPI counts, table wrapping, terminal frames, screenshot legibility/redactions, pagination breaks, running headers/footers) before approving `stage-then-approve` delivery. When approved, copy final files into `Reports Folder` (honoring `Reports Organization` and `Report Filename Pattern`), `Blog Assets Folder` (for paired PDF embeds), and optional `Obsidian Reports Copy Folder` as configured in `setup/profile.md`.
