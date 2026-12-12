import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RENDER_SCRIPT = ROOT / "_tools" / "render_report.py"
THEMES_DIR = ROOT / "_templates" / "report-themes"

SPEC = importlib.util.spec_from_file_location("render_report", RENDER_SCRIPT)
render_report = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render_report)

SAMPLE_REPORT = """---
type: pentest-report
theme: executive-dark
page_size: a4
client: "Acme Lab"
project: "External Web Test"
report_title: "Security Assessment Findings Report"
assessment_type: "Web Application Penetration Test"
classification: "LAB CONFIDENTIAL"
date: "2026-04-12"
version: "1.0"
assessor_org: "Example Security"
assessor_acronym: "EXS"
assessor_name: "Jane Tester"
primary_color: "#1b2a4a"
accent_color: "#0ea5e9"
---

<!-- internal draft note that must not appear in rendered HTML -->

# Assessment Overview & Components

Acme Lab engaged Example Security to assess `api_service_name` with _emphasized_ focus.

# Scope, Exclusions & Client Allowances

| Asset | Protocol \\| Notes |
|---|---|
| `app.acme.lab` | HTTPS \\| Port 443 |

# Executive Summary

- Top item one
  - Nested detail A
  - Nested detail B
- Top item two

# Vulnerability Summary & Report Card

<!-- AUTO_KPI_BAR -->

# Technical Findings

### Finding WPT-001: Remote Code Execution (Critical)

| Field | Details |
|---|---|
| Description | Verified command execution on the application host. |

#### Evidence / Steps to Reproduce

```bash
line01
line02
line03
line04
line05
line06
line07
line08
line09
line10
line11
line12
line13
line14
line15
line16
line17
line18
line19
line20
line21
```

![Evidence Screenshot](proof.png)
*Figure 1: Proof of command execution.*

#### Remediation

Disable unsafe shell invocation immediately. Apply strict allowlist validation on user inputs.

### Finding WPT-002: Missing Access Control (High)

#### Remediation

Enforce server-side role checks on every administrative route.

# Conclusion & Next Steps

Remediate Critical findings immediately.
"""


class TestRenderReport(unittest.TestCase):
    def test_list_themes_includes_all_builtins(self):
        themes = render_report.list_available_themes()
        for name in ("executive-modern", "executive-dark", "corporate-classic", "minimal-print"):
            self.assertIn(name, themes)

    def test_html_smoke_render_all_builtin_themes(self):
        with tempfile.TemporaryDirectory(prefix="acm-render-") as tmp:
            rpt = Path(tmp) / "sample-report.md"
            rpt.write_text(SAMPLE_REPORT, encoding="utf-8")
            out_dir = Path(tmp) / "out"

            for theme in ("executive-modern", "executive-dark", "corporate-classic", "minimal-print"):
                theme_out = out_dir / theme
                res = subprocess.run(
                    [
                        sys.executable, "-I", str(RENDER_SCRIPT),
                        str(rpt), "--theme", theme, "--out", str(theme_out), "--html-only",
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(res.returncode, 0, f"{theme} failed:\n{res.stdout}\n{res.stderr}")
                html_text = (theme_out / "sample-report.html").read_text(encoding="utf-8")

                # Semantic figure + caption from adjacent lines
                self.assertIn("<figure>", html_text)
                self.assertIn("<figcaption>Figure 1: Proof of command execution.</figcaption>", html_text)
                # Combined H1 titles still trigger section breaks
                self.assertIn('class="section-break">Assessment Overview &amp; Components</h1>', html_text)
                self.assertIn('class="section-break">Scope, Exclusions &amp; Client Allowances</h1>', html_text)
                # Non-KPI HTML comments stripped
                self.assertNotIn("internal draft note", html_text)
                # Underscore italic works without mangling snake_case
                self.assertIn("<code>api_service_name</code>", html_text)
                self.assertIn("<em>emphasized</em>", html_text)
                # Escaped pipes inside table cells preserved
                self.assertIn("<th>Protocol | Notes</th>", html_text)
                self.assertIn("<td>HTTPS | Port 443</td>", html_text)
                # Nested list rendered cleanly
                self.assertIn("<li>Top item one\n<ul>\n<li>Nested detail A</li>", html_text)
                # Tall code block marked for smart pagination
                self.assertIn('class="code-frame tall"', html_text)
                # @page receives A4 + classification vars directly
                self.assertIn("size: A4;", html_text)
                self.assertIn('--footer-classification: "LAB CONFIDENTIAL";', html_text)
                # WeasyPrint target-counter TOC rule present
                self.assertIn("target-counter(attr(href), page)", html_text)
                # KPI bar & top recommendations sidebar populated
                self.assertIn('<td class="kpi-critical">1</td>', html_text)
                self.assertIn('<td class="kpi-high">1</td>', html_text)
                self.assertIn("Disable unsafe shell invocation immediately.", html_text)
                # Cover SVG tints to primary/accent overrides
                self.assertIn('stop-color="#0ea5e9"', html_text)
                self.assertIn('stop-color="#1b2a4a"', html_text)

    def test_all_five_stylesheets_meet_print_parity(self):
        for name in ("executive-modern", "executive-dark", "corporate-classic", "minimal-print", "_custom-starter"):
            css = (THEMES_DIR / name / "style.css").read_text(encoding="utf-8")
            with self.subTest(theme=name):
                self.assertTrue("@page :first" in css or "@page cover" in css)
                self.assertIn("var(--page-w", css)
                self.assertIn("table-header-group", css)
                self.assertIn("overflow-wrap: anywhere", css)
                self.assertIn(".code-frame.tall", css)
                self.assertIn("orphans:", css)
                self.assertIn("break-before: avoid", css)

    def test_custom_themes_dir_and_repo_root_logo_fallback(self):
        with tempfile.TemporaryDirectory(prefix="acm-custom-theme-") as tmp:
            custom_dir = Path(tmp) / "my-themes"
            (custom_dir / "neon-test").mkdir(parents=True)
            (custom_dir / "neon-test" / "style.css").write_text("body { color: #000; }\n", encoding="utf-8")
            themes = render_report.list_available_themes(str(custom_dir))
            self.assertIn("neon-test", themes)
            self.assertEqual(themes["neon-test"][1], "custom")

            # Logo fallback resolves against fallback_dir when absent from base_dir
            logo_file = Path(tmp) / "brand.png"
            logo_file.write_bytes(b"\x89PNG\r\n\x1a\n")
            report_dir = Path(tmp) / "nested" / "report"
            report_dir.mkdir(parents=True)
            resolved = render_report.resolve_image_src("brand.png", report_dir, fallback_dir=Path(tmp))
            self.assertTrue(resolved.startswith("data:image/png;base64,"))


if __name__ == "__main__":
    unittest.main()
