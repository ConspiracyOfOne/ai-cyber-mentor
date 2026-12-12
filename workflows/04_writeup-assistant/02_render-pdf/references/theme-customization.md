# PDF Report Theme Customization Guide

See [`pdf-design-guidelines.md`](pdf-design-guidelines.md) for typography, print margins, color contrast, pagination engineering, and visual QA standards.

## Built-In Themes (`_templates/report-themes/`)
| Theme | Visual Style | Best For |
|---|---|---|
| `executive-modern` *(default)* | Clean white cover with dark-slate (`#0f172a`) top bar & indigo (`#4f46e5`) left accent, rounded Severity KPI cards, dark code blocks, subtle shadows | Default commercial reports, HTB CPTS, HTB CAPE, clean executive deliverables |
| `executive-dark` | Full-bleed dark-slate (`#0f172a`) cover with geometric SVG mesh & indigo (`#4f46e5`) rule, subtle running header & footer, 2-column Executive Summary with stat & auto top-recommendations sidebar, severity-bordered Finding Cards, macOS-style dark terminal evidence frames | High-impact enterprise consulting reports, portfolio deliverables, modern dark-cover executive PDFs |
| `corporate-classic` | Centered white cover, navy (`#134f5c`) & cyan (`#4ba3d9`) headers, bordered 5-column Severity KPI bar, light-blue 2-column Finding Metadata Cards, running confidential footer | Traditional TCM Security / classic enterprise consulting layout |
| `minimal-print` | High-contrast monochrome/muted slate palette, serif body text, clean borders, low-ink tables | Black-and-white printing, OSCP/CRTP exam submissions |

## Three Ways to Customize Styling

### 1. Zero-CSS Branding Overrides (Fastest)
Set `default_pdf_theme` and `default_page_size` in `setup/profile.md` or override per report in YAML frontmatter:
```yaml
theme: executive-modern         # or executive-dark | corporate-classic | minimal-print
page_size: letter               # letter | a4
primary_color: "#0f172a"
accent_color: "#4f46e5"
logo: "/absolute/or/relative/path/to/logo.png"
classification: "BUSINESS CONFIDENTIAL"
```
`_tools/render_report.py` injects `@page { size: ... }` and CSS custom properties (`--page-w`, `--page-h`, `--primary-color`, `--accent-color`, `--header-title`, `--footer-org`, `--footer-client`, `--footer-classification`) into both `:root` and `@page`, and tints `executive-dark`'s cover background and SVG geometry automatically without editing any stylesheet. Relative `logo:` paths resolve against the report folder first and fall back to the workspace root.

### 2. Create a Reusable Custom CSS Theme
1. Copy `_templates/report-themes/_custom-starter/` to gitignored `setup/report-themes/<my-theme>/`.
2. Edit `setup/report-themes/<my-theme>/style.css` following `pdf-design-guidelines.md` (CSS tokens live at `:root` at the top of the file).
3. Render with `--theme <my-theme>` (the renderer loads custom themes from `Custom Report Themes Folder` in `setup/profile.md`, defaulting to `setup/report-themes/`, overriding built-in names if duplicated).

### 3. AI-Assisted Theme Generation
Describe the look you want (or provide a reference screenshot/PDF) and ask the agent:
*"Create a custom PDF report theme called `<name>` in `setup/report-themes/<name>/style.css` following `references/pdf-design-guidelines.md` and based on `_templates/report-themes/_custom-starter/style.css` matching these colors/typography..."*

## Renderer CLI Options
```bash
python _tools/render_report.py <report.md> --theme executive-modern --out <output-dir>
python _tools/render_report.py <report.md> --theme executive-dark --qa --out <output-dir>
python _tools/render_report.py --list-themes
python _tools/render_report.py <report.md> --html-only
python _tools/render_report.py <report.md> --no-qa
```
- **Optional progressive enhancements:** Run `render_report.py` with plain `python` (not `python -I`) so optional user-installed packages load cleanly:
  ```bash
  pip install -r requirements-optional.txt
  ```
  WeasyPrint resolves TOC page numbers natively via CSS `target-counter()`, installing `pypdf` enables automatic 2-3 pass TOC page-number resolution under Edge/Chrome, and installing `pymupdf` + `pillow` enables automatic 4-column visual QA contact sheets (`qa/<stem>-contact-sheet.png`). The renderer runs zero-dependency without them.
