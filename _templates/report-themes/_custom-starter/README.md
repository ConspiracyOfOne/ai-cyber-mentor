# Custom PDF Report Theme Starter

1. Copy this folder to gitignored `setup/report-themes/<your-theme-name>/`.
2. Customize the CSS variables at the top of `style.css` (or ask your AI agent to tailor the CSS from a description or sample PDF).
3. Render any `pentest-report.md` using:
   ```bash
   python _tools/render_report.py <path-to-report.md> --theme <your-theme-name>
   ```
