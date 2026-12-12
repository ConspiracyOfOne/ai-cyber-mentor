# PDF Report Theme Customization Guide

## Built-In Themes (`_templates/report-themes/`)
| Theme | Visual Style | Best For |
|---|---|---|
| `corporate-classic` | Clean white cover, navy (`#134f5c`) & cyan (`#4ba3d9`) headers, bold 5-column Severity KPI bar, light-blue 2-column Finding Metadata Cards, running confidential footer | Commercial web/network reports, TCM Security / consulting report style |
| `executive-modern` | Dark-slate & indigo accent cover bar, modern rounded pill severity badges, crisp dark code/HTTP blocks, subtle card shadows | HTB CPTS, HTB CAPE, modern enterprise consulting |
| `minimal-print` | High-contrast monochrome/muted slate palette, clean borders, low-ink tables | Black-and-white printing, OSCP/CRTP exam submissions |

## Three Ways to Customize Styling

### 1. Zero-CSS Branding Overrides (Fastest)
Set defaults in `setup/profile.md` or override per report in YAML frontmatter:
```yaml
theme: corporate-classic
primary_color: "#134f5c"
accent_color: "#4ba3d9"
logo: "/absolute/or/relative/path/to/logo.png"
classification: "BUSINESS CONFIDENTIAL"
```
`_tools/render_report.py` injects `--primary-color` and `--accent-color` CSS custom properties automatically without editing any stylesheet.

### 2. Create a Reusable Custom CSS Theme
1. Copy `_templates/report-themes/_custom-starter/` to gitignored `setup/report-themes/<my-theme>/`.
2. Edit `setup/report-themes/<my-theme>/style.css` (CSS variables live at `:root` at the top of the file).
3. Render with `--theme <my-theme>` (the renderer checks `setup/report-themes/` first, then `_templates/report-themes/`).

### 3. AI-Assisted Theme Generation
Describe the look you want (or provide a reference screenshot/PDF) and ask the agent:
*"Create a custom PDF report theme called `<name>` in `setup/report-themes/<name>/style.css` based on `_templates/report-themes/_custom-starter/style.css` matching these colors/typography..."*

## Renderer CLI Options
```bash
python _tools/render_report.py <report.md> --theme corporate-classic --out <output-dir>
python _tools/render_report.py <report.md> --list-themes
python _tools/render_report.py <report.md> --html-only
```
