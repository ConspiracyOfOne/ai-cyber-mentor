# Custom PDF Report Theme Starter

Create your own reusable PDF report stylesheet without modifying tracked built-in themes.

## Quick Setup
1. Copy this folder to gitignored `setup/report-themes/<your-theme-name>/`.
2. Review [`pdf-design-guidelines.md`](../../../workflows/04_writeup-assistant/02_render-pdf/references/pdf-design-guidelines.md) and [`theme-customization.md`](../../../workflows/04_writeup-assistant/02_render-pdf/references/theme-customization.md).
3. Edit the `:root` CSS tokens and layout rules in `setup/report-themes/<your-theme-name>/style.css` (or ask your AI agent to customize it from a description or reference PDF).
4. Render any `pentest-report.md` from the workspace root:
   ```bash
   python _tools/render_report.py <path-to-report.md> --theme <your-theme-name> --out <output-dir>
   python _tools/render_report.py <path-to-report.md> --theme <your-theme-name> --qa
   python _tools/render_report.py <path-to-report.md> --theme <your-theme-name> --html-only
   python _tools/render_report.py --list-themes
   ```

## Auto-Injected Tokens & Opt-In Structural Hooks
- **Injected CSS variables:** `--page-w`, `--page-h`, `--primary-color`, `--accent-color`, `--header-title`, `--footer-org`, `--footer-client`, `--footer-classification`, plus `@page { size: ... }` from frontmatter `page_size: letter | a4` (or `default_page_size` in `setup/profile.md`).
- **Opt-in `executive-dark` structural hooks:** The renderer emits neutral-by-default hooks that your custom CSS can turn on at will: `.cover-bg-pattern`, `.cover-eyebrow`, `.cover-accent-rule`, `.cover-props`, `.exec-layout` / `.exec-sidebar`, `article.finding-card` / `.finding-sev-badge`, and `.code-frame` / `.code-frame-bar`. See `_templates/report-themes/executive-dark/style.css` for a complete reference implementation.
