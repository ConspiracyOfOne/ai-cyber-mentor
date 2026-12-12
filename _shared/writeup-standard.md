# Write-up & Commercial Pentest Report Standard

Defines the dual-deliverable standard for `workflows/04_writeup-assistant/`: every completed lab can produce a **Blog Walkthrough** (`walkthrough.md`) paired with a **Commercial Penetration Test Report** (`pentest-report.md` -> styled PDF).

## Deliverable A: Blog / Lab Walkthrough (`walkthrough.md`)
- Governed by the user's personal voice file (`setup/my-voice.md`, falling back to `setup/my-voice.example.md`).
- Tells the chronological investigative story (**Enumeration -> Vulnerability Analysis -> Foothold -> Lateral Movement -> Privilege Escalation -> Lessons Learned**) so readers learn *how* to think, not just which commands to type.
- Includes a dedicated **Penetration Test Report** section at the end (or top, per voice profile) embedding or linking the companion commercial report PDF.

## Deliverable B: Commercial Penetration Test Report (`pentest-report.md`)
Modeled on enterprise consulting reports (TCM Security / HTB CPTS standards) and structured so `_tools/render_report.py` renders clean cover pages, TOC, auto-computed Severity KPI bars, and styled Finding Metadata Cards.

### Required YAML Frontmatter
```yaml
---
type: pentest-report
theme: corporate-classic        # corporate-classic | executive-modern | minimal-print | <custom>
client: "<Target / Client Name>"
project: "<Project / Lab Name>"
report_title: "Security Assessment Findings Report"
assessment_type: "Web Application Penetration Test"  # or Network / Active Directory / Internal
classification: "BUSINESS CONFIDENTIAL"
date: "YYYY-MM-DD"
version: "1.0"
assessor_org: "<Org Name>"
assessor_acronym: "<ACRONYM>"
assessor_name: "<Assessor Name>"
assessor_title: "Penetration Tester"
assessor_email: "<email>"
logo: ""                        # optional relative or absolute path
primary_color: ""               # optional hex override, e.g. #134f5c
accent_color: ""                # optional hex override, e.g. #4ba3d9
---
```

### Required Report Sections (in order)
1. **Confidentiality Statement, Disclaimer & Contact Information** (3-column table: Name | Title | Contact Information).
2. **Assessment Overview & Components** (standards referenced e.g. NIST SP 800-115 / OWASP WSTG, 4-phase flow, assessment scope narrative).
3. **Finding Severity Ratings & Risk Factors** (Critical 9.0–10.0, High 7.0–8.9, Medium 4.0–6.9, Low 0.1–3.9, Informational N/A; Likelihood & Impact definitions).
4. **Scope, Exclusions & Client Allowances** (exact target domains/IPs/subnets, excluded attack types, provided wordlists/creds if grey-box).
5. **Executive Summary** (Scoping & Time Limitations, Testing Summary / Attack Chain narrative, Tester Notes & Recommendations, Key Strengths & Weaknesses).
6. **Vulnerability Summary & Report Card** (auto-rendered Severity KPI bar + Summary Table: Finding | Severity | Recommendation).
7. **Technical Findings** — Each finding uses heading format `### Finding <ID>: <Title> (<Severity>)` (e.g., `### Finding WPT-001: ... (Critical)` or `### Finding AD-001: ... (High)`), followed by:
   - **Metadata Table** (`Description`, `CVSS Score` with CVSS 3.1 vector, `Risk` with Likelihood & Impact, `System` exact IP/URL/param, `Tools Used`, `References` CWE/OWASP/NIST)
   - **`#### Evidence / Steps to Reproduce`** — reproducible commands, HTTP requests/responses, and captioned screenshots (`*Figure N: <Tool> – <Proof>.*`)
   - **`#### Remediation`** — concrete short-term fix + long-term architectural hardening
8. **Conclusion & Next Steps** — prioritized remediation roadmap (Immediate / Short-Term / Strategic).

## Evidence Hygiene & Validation Gate (Mandatory)
- **No Speculative Language:** Never write *"could potentially allow"*; state only **proven** impact (*"allowed the assessor to..."*).
- **Sanitize Evidence:** Mask flags (`[^FLAGREDACTED]`), real passwords/cookies/tokens where appropriate, and personal PII in logs and screenshots.
- **Reproducibility:** Every finding must specify exact target host/IP/port/URL/parameter and exact steps/commands.
- **Honest Severity:** Rate severity using CVSS 3.1 based on proven impact in target context; cross-reference chained findings explicitly (e.g., `WPT-006 -> WPT-001 -> WPT-005`).
