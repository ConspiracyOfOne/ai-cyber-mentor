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

| Finding | Severity | Recommendation |
|---|---|---|
| WPT-001: Remote Code Execution | Critical | Disable unsafe shell invocation immediately. |
| WPT-002: Missing Access Control | High | Enforce server-side role checks. |

# Technical Findings

## Web Application Findings

### Finding WPT-001: Remote `Code` Execution (Critical)

| Field | Details |
|---|---|
| Description | Verified command execution on the application host. |
| References | [CWE-78: OS Command Injection](https://cwe.mitre.org/data/definitions/78.html) |

#### Evidence / Steps to Reproduce

1. Trigger command execution:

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

2. Verify proof screenshot:

![Evidence Screenshot](proof (1).png)
*Figure 1: Proof of command execution.*

##### Additional Note

Confirmed command execution without modifying database records.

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

                # Semantic figure + caption from adjacent lines (including parens in filename)
                self.assertIn("<figure>", html_text)
                self.assertIn('src="proof (1).png"', html_text)
                self.assertIn("<figcaption>Figure 1: Proof of command execution.</figcaption>", html_text)
                # Smart-fit sections wrap front-matter H1s; Technical Findings and Conclusion force page breaks
                self.assertIn('<section class="report-section">', html_text)
                self.assertIn('<section class="report-section section-technical-findings">', html_text)
                self.assertIn('<section class="report-section section-page-break">', html_text)
                self.assertIn('class="section-break">Technical Findings</h1>', html_text)
                self.assertIn('class="section-break">Conclusion &amp; Next Steps</h1>', html_text)
                # First finding stays attached to Technical Findings; subsequent findings break
                self.assertIn('<article class="finding-card finding-first sev-critical">', html_text)
                self.assertIn('<article class="finding-card finding-next sev-high">', html_text)
                # Trailing severity wrapped in .finding-title-sev for badge dedup
                self.assertIn('<span class="finding-title-sev"> (Critical)</span>', html_text)
                # Ordered list preserves start="2" across code blocks & Evidence steps wrapped
                self.assertIn('<ol start="2">', html_text)
                self.assertIn('<div class="evidence-step">', html_text)
                self.assertIn('class="finding-subsection finding-evidence', html_text)
                self.assertIn('class="finding-subsection finding-remediation"', html_text)
                # TOC strips inline code backticks cleanly
                self.assertIn('<span class="toc-label">Finding WPT-001: Remote Code Execution (Critical)</span>', html_text)
                # Summary table receives colgroup + summary-table class
                self.assertIn('<table class="summary-table">', html_text)
                self.assertIn('<col class="col-severity">', html_text)
                # H5 headings rendered cleanly
                self.assertIn('<h5 id="additional-note">Additional Note</h5>', html_text)
                # Hyperlinked finding reference rendered as anchor
                self.assertIn('<a href="https://cwe.mitre.org/data/definitions/78.html">CWE-78: OS Command Injection</a>', html_text)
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
                # accent_color lightens --accent-soft instead of clobbering it with the raw hex
                self.assertIn("--accent-color: #0ea5e9;", html_text)
                self.assertNotIn("--accent-soft: #0ea5e9;", html_text)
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
                self.assertIn("white-space: nowrap", css)
                self.assertIn("--finding-sev-color", css)
                self.assertIn("text-decoration: underline", css)
                self.assertIn(".code-frame.tall", css)
                self.assertIn("orphans:", css)
                self.assertIn("break-before: avoid", css)

    def test_normalize_pdf_text_handles_hyphen_wraps(self):
        raw = "Finding AD-002: Kerberos Pre-Authentication Disabled on Domain Account (AS-\nREP Roasting)"
        norm = render_report._normalize_pdf_text(raw)
        self.assertIn("(as-rep roasting)", norm)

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
