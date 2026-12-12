import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK_SCRIPT = ROOT / "_tools" / "check_writing.py"
SPEC = importlib.util.spec_from_file_location("check_writing", CHECK_SCRIPT)
check_writing = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_writing)


class TestCheckWriting(unittest.TestCase):
    def _write_temp(self, tmpdir, name, content):
        p = Path(tmpdir) / name
        p.write_text(content, encoding="utf-8")
        return p

    def test_clean_walkthrough_passes_strict(self):
        with tempfile.TemporaryDirectory(prefix="acm-cw-") as tmp:
            doc = self._write_temp(
                tmp,
                "clean-walkthrough.md",
                (
                    "---\n"
                    "title: \"HTB - Example Writeup\"\n"
                    "date: 2026-04-12 00:00:00 +0000\n"
                    "---\n\n"
                    "## Information Gathering\n\n"
                    "We scan the target host for open TCP ports.\n\n"
                    "```bash\n"
                    "nmap -sVC 10.10.11.42\n"
                    "```\n\n"
                    "Command Breakdown:\n"
                    "- `nmap`: Run port scanner.\n"
                    "- `-sVC`: Run version detection and default scripts.\n"
                    "- `10.10.11.42`: Target IP address.\n\n"
                    "## References\n\n"
                    "- [NVD](https://nvd.nist.gov)\n"
                    "- [OWASP](https://owasp.org)\n"
                ),
            )
            res = subprocess.run(
                [
                    sys.executable, "-I", str(CHECK_SCRIPT),
                    str(doc), "--mode", "walkthrough",
                    "--target-ip", "10.10.11.42", "--strict",
                    "--custom-sources", "",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_filled_pentest_report_template_passes_strict(self):
        template_text = (ROOT / "_templates" / "pentest-report.md").read_text(encoding="utf-8")
        replacements = {
            "<Target / Client Name>": "Acme Corp",
            "<Project / Lab Name>": "External Web Lab",
            "YYYY-MM-DD": "2026-04-12",
            "<Client Name>": "Acme Corp",
            "<Assessor Org>": "Example Security",
            "<ORG>": "EXS",
            "<Your Name>": "Jane Tester",
            "<Date>": "2026-04-12",
            "<Start Date>": "2026-04-10",
            "<End Date>": "2026-04-12",
            "<Finding Title>": "SQL Injection in Login Form",
            "<One-line actionable remediation>": "Use parameterized SQL queries across authentication endpoints.",
            "<list any provided wordlists, test accounts, or grey-box materials>": "one standard test user account",
            "<Concise 2 to 3 paragraph narrative connecting the full attack chain and referencing finding IDs, e.g., Finding WPT-001 -> Finding WPT-002.>": "The assessor confirmed SQL injection in Finding WPT-001.",
            "<Highlight systemic root causes (e.g., weak authentication controls, missing authorization checks) and top strategic recommendations.>": "Enforce parameterized queries across all database calls.",
            "<Observed effective security control>": "TLS 1.3 enforced on all external endpoints.",
            "<Systemic weakness 1>": "Unparameterized SQL queries in login handlers.",
            "<Systemic weakness 2>": "Missing server-side authorization checks.",
            "<Clear factual description of the confirmed vulnerability and proven impact. State proven facts only.>": "The login handler concatenated user input directly into SQL queries.",
            "<Concise justification of why this CVSS score and severity tier fit the target environment.>": "Unauthenticated remote compromise of database accounts warrants Critical severity.",
            "<Why exploitation is reliable.>": "Payload succeeds deterministically without authentication.",
            "<Concrete proven impact.>": "Read access to application database tables.",
            "<Explicitly state what was demonstrated and where testing stopped (what was not executed or modified).>": "Stopped after confirming database version read without altering records.",
            "<Tool 1>, <Tool 2>": "Burp Suite, curl",
            "<Weakness Name>": "SQL Injection",
            "<Category>": "A03:2021 Injection",
            "<Exact step 1 with command or HTTP request>": "Send the crafted login POST request to the login endpoint.",
            "<Lead with a crisp imperative action sentence (auto-extracted for executive sidebars), followed by short-term fix and long-term architectural hardening.>": "Replace string-concatenated SQL queries with parameterized statements.",
            "<Summary of overall risk posture and prioritized remediation plan: Immediate (Critical/High), Short-Term (Medium), and Continuous Verification (retest).>": "Prioritize Critical findings immediately and verify fixes through retesting.",
        }
        filled = template_text
        for old, new in replacements.items():
            filled = filled.replace(old, new)

        with tempfile.TemporaryDirectory(prefix="acm-rpt-") as tmp:
            doc = self._write_temp(tmp, "acme-pentest-report.md", filled)
            mode, findings = check_writing.check_document(doc, "report", check_writing.DEFAULT_SOURCES)
            self.assertEqual(mode, "report")
            self.assertEqual(findings, [], f"Filled report template produced findings: {findings}")

    def test_frontmatter_placeholders_detected_and_comments_ignored(self):
        with tempfile.TemporaryDirectory(prefix="acm-fm-") as tmp:
            doc = self._write_temp(
                tmp,
                "draft.md",
                (
                    "---\n"
                    "type: pentest-report\n"
                    "theme: executive-modern  # executive-modern | <custom>\n"
                    "client: \"<Target / Client Name>\"\n"
                    "date: \"YYYY-MM-DD\"\n"
                    "notes: TODO\n"
                    "---\n\n"
                    "# Scope\n\nScoped to `10.10.11.42`.\n"
                ),
            )
            _, findings = check_writing.check_document(doc, "report", check_writing.DEFAULT_SOURCES)
            cats = [(sev, ln, msg) for sev, ln, cat, msg in findings if cat == "placeholder"]
            lines = {ln for _, ln, _ in cats}
            self.assertNotIn(3, lines, "YAML comment with <custom> must not trigger placeholder FAIL")
            self.assertIn(4, lines)
            self.assertIn(5, lines)
            self.assertIn(6, lines)

    def test_path_aware_blocklist_for_wallarm(self):
        with tempfile.TemporaryDirectory(prefix="acm-wallarm-") as tmp:
            doc = self._write_temp(
                tmp,
                "refs.md",
                (
                    "## References\n\n"
                    "- [Wallarm Glossary](https://www.wallarm.com/what/what-is-sqli)\n"
                    "- [Wallarm Root Glossary](https://www.wallarm.com/what)\n"
                    "- [Wallarm Advisory](https://www.wallarm.com/blog/cve-2026-0001)\n"
                ),
            )
            _, findings = check_writing.check_document(doc, "walkthrough", check_writing.DEFAULT_SOURCES)
            blocked = [f for f in findings if f[2] == "blocked-source"]
            blocked_lines = {f[1] for f in blocked}
            self.assertEqual(blocked_lines, {3, 4}, f"Expected lines 3 & 4 blocked, got {blocked}")

    def test_custom_sources_overlay_merges(self):
        with tempfile.TemporaryDirectory(prefix="acm-overlay-") as tmp:
            custom = self._write_temp(
                tmp,
                "custom-sources.md",
                (
                    "## Custom / User-Added Sources\n"
                    "- [My Lab Docs](https://trusted.example.org) - AD notes\n\n"
                    "## Excluded / Blocklist\n"
                    "- [Bad Glossary](https://mixed.example.net/glossary) - SEO filler\n"
                ),
            )
            doc = self._write_temp(
                tmp,
                "post.md",
                (
                    "## References\n\n"
                    "- [Trusted](https://trusted.example.org/ad)\n"
                    "- [Bad](https://mixed.example.net/glossary/sqli)\n"
                    "- [Other](https://mixed.example.net/research/cve)\n"
                ),
            )
            _, findings = check_writing.check_document(
                doc, "walkthrough", check_writing.DEFAULT_SOURCES, custom_sources_path=custom
            )
            by_line = {ln: (sev, cat) for sev, ln, cat, _ in findings}
            self.assertNotIn(3, by_line, "Custom allowlisted domain should pass without warning")
            self.assertEqual(by_line.get(4), ("FAIL", "blocked-source"))
            self.assertEqual(by_line.get(5), ("WARN", "unlisted-source"))

    def test_target_ip_drift_warning_not_duplicated(self):
        with tempfile.TemporaryDirectory(prefix="acm-ip-") as tmp:
            doc = self._write_temp(
                tmp,
                "drift.md",
                (
                    "```bash\n"
                    "nmap 10.10.11.42\n"
                    "```\n\n"
                    "Command Breakdown:\n"
                    "- `nmap`: Port scanner.\n"
                    "- `10.10.11.99`: Target host.\n"
                ),
            )
            _, findings = check_writing.check_document(
                doc, "walkthrough", check_writing.DEFAULT_SOURCES, target_ip="10.10.11.42"
            )
            drift = [f for f in findings if f[2] == "copy-paste-drift"]
            self.assertEqual(len(drift), 1, f"Expected exactly 1 drift warning, got {drift}")

    def test_detect_mode_spaced_findings_report(self):
        self.assertEqual(check_writing.detect_mode(Path("Target - Findings Report.md"), {}), "report")
        self.assertEqual(check_writing.detect_mode(Path("target-findings-report.md"), {}), "report")

    def test_hard_fails_em_dash_speculative_and_flag(self):
        with tempfile.TemporaryDirectory(prefix="acm-fail-") as tmp:
            doc = self._write_temp(
                tmp,
                "bad-report.md",
                (
                    "---\n"
                    "type: pentest-report\n"
                    "---\n\n"
                    "This flaw — if chained — could potentially allow admin takeover.\n"
                    "Flag recovered: `HTB{super_secret_flag_1234}`\n"
                ),
            )
            _, findings = check_writing.check_document(doc, "report", check_writing.DEFAULT_SOURCES)
            cats = {cat for sev, _, cat, _ in findings if sev == "FAIL"}
            self.assertTrue({"em-dash", "speculative-report", "unredacted-flag"}.issubset(cats))


if __name__ == "__main__":
    unittest.main()
