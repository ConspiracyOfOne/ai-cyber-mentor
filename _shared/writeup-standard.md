# Write-up & Commercial Pentest Report Standard

Defines the dual-deliverable standard for `workflows/04_writeup-assistant/`: every completed lab can produce a **Blog Walkthrough** (`walkthrough.md`) paired with a **Commercial Penetration Test Report** (`pentest-report.md` -> styled PDF).

All prose across both deliverables must comply with [`anti-slop-guide.md`](anti-slop-guide.md) and pass `_tools/check_writing.py` before staging.

---

## Deliverable A: Blog / Lab Walkthrough (`walkthrough.md`)
- Governed by the user's personal voice file (`setup/my-voice.md`, falling back to `setup/my-voice.example.md`) and **Register A (Walkthrough Prose)** of `anti-slop-guide.md`.
- Tells the chronological investigative story so readers learn *how* to think and why each enumeration signal drives the next move (keeping informative dead ends concise and honest).
- Supports Paired Mode by including a **Penetration Test Report** embed/download section pointing to the companion PDF report (omit that section in **Walkthrough Only** mode; omit `walkthrough.md` entirely in **Standalone Exam Report** mode).

### First-Time Command Breakdown Rule (Mandatory for Walkthroughs)
Whenever an offensive, enumeration, or analysis tool appears **for the first time** in a walkthrough (or is invoked with a **new distinct subcommand/protocol**, such as `nxc smb` vs. `nxc ldap` or `certipy find` vs. `certipy req`), include a plain-text `Command Breakdown:` immediately below the clean copy-pasteable command block:
- Start with the tool binary as bullet #1, explain every flag and argument in order, and include the target host/URL/parameter as its own bullet.
- Keep each bullet concise and active (Register B / ASD-STE100 clarity).
- **Skip** breakdowns for routine shell/OS glue (`cd`, `ls`, `cat`, `tee /etc/hosts`, `nc -nvlp`, basic `git`, `python3 -m http.server`) and skip repeat invocations of the same tool + subcommand later in the same post.
- Always verify every IP address, hostname, domain, username, and protocol in the breakdown matches the current lab (no copy-paste drift from older notes).

### Online Concept, Vulnerability & Reference Research (Walkthroughs & Finding References)
- **Walkthroughs (`walkthrough.md`):** When mentioning a vulnerability class, attack technique, CVE, Windows/AD ACL right, or niche application/protocol for the first time (for example: SQLi, XSS, IDOR, `GenericAll`, `ForceChangePassword`, `GenericWrite`, Kerberoasting, Targeted Kerberoasting, Shadow Credentials, AD CS ESC1/ESC8, EternalBlue MS17-010):
  1. **Research online** using the priority registry in [`reputable-sources.md`](reputable-sources.md) (Tier 1 primary/authoritative sources first, then Tier 2 vetted security research; never cite blocklisted SEO farms).
  2. **Write a concise inline explanation (2 to 4 sentences)** right where the concept first appears, covering: what it is, required preconditions/permissions, and high-level attack mechanics.
  3. **Cite cleanly without footnotes:** Link CVEs, official advisories, and official tool repositories inline where helpful, and collect all consulted authoritative sources in a clean bulleted `## References` section at the end of the post (`- [Title - Source](https://...)`). Do not use Markdown footnotes (`[^1]`).
  4. **Never fabricate URLs:** If offline or a source URL cannot be verified live, place `[VERIFY-SOURCE]` next to the entry and flag it at the Stage 1 check gate.
- **Commercial Pentest Reports (`pentest-report.md`):** Every entry in a finding's `References` row (CWE, MITRE ATT&CK, OWASP, NIST, Microsoft KB/vendor advisories) **must be formatted as a verified clickable Markdown link** (`[CWE-294: Authentication Bypass by Capture-replay](https://cwe.mitre.org/data/definitions/294.html)`). Never leave bare plain-text reference IDs without URLs; mark `[VERIFY-SOURCE]` only when offline.

---

## Deliverable B: Commercial Penetration Test Report (`pentest-report.md`)
Modeled on enterprise consulting reports (TCM Security / HTB CPTS schema enriched with evidence-first `Test Boundary` and `Severity Rationale` discipline) and governed by **Register B (Technical Precision / ASD-STE100)** of `anti-slop-guide.md`.

Structured so `_tools/render_report.py` renders full-bleed or classic cover pages, Table of Contents, Executive Summary stat/recommendation sidebars, auto-computed Severity KPI bars, structured Finding Cards, dark terminal evidence frames, and running headers/footers.

### Required YAML Frontmatter
```yaml
---
type: pentest-report
theme: executive-modern         # executive-modern | executive-dark | corporate-classic | minimal-print | <custom>
page_size: letter               # letter | a4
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
primary_color: ""               # optional hex override, e.g. #0f172a
accent_color: ""                # optional hex override, e.g. #4f46e5
---
```

### Required Report Sections (in order)
1. **Confidentiality Statement, Disclaimer & Contact Information** (3-column table: Name | Title | Contact Information).
2. **Assessment Overview & Components** (standards referenced e.g. NIST SP 800-115 / OWASP WSTG, 4-phase flow, assessment scope narrative).
3. **Finding Severity Ratings & Risk Factors** (Critical 9.0-10.0, High 7.0-8.9, Medium 4.0-6.9, Low 0.1-3.9, Informational N/A; Likelihood & Impact definitions).
4. **Scope, Exclusions & Client Allowances** (exact target domains/IPs/subnets, excluded attack types, provided wordlists/creds if grey-box).
5. **Executive Summary** (Scoping & Time Limitations, Testing Summary / Attack Chain narrative, Tester Notes & Recommendations, Key Strengths & Weaknesses).
6. **Vulnerability Summary & Report Card** (auto-rendered Severity KPI bar via `<!-- AUTO_KPI_BAR -->` + Summary Table: Finding | Severity | Recommendation).
7. **Technical Findings** - Each finding uses heading format `### Finding <ID>: <Title> (<Severity>)` (e.g., `### Finding WPT-001: ... (Critical)` or `### Finding AD-001: ... (High)`), followed by:
   - **Metadata Table** (`Description`, `CVSS Score` with CVSS 3.1 vector, `Severity Rationale` explaining why the rating fits this environment, `Risk` with Likelihood & Impact, `System` exact IP/URL/param, `Test Boundary` stating explicitly what was demonstrated and what was not tested, `Tools Used`, `References` with verified clickable Markdown links `[Label](https://...)` for every CWE/MITRE/OWASP/NIST/advisory entry)
   - **`#### Evidence / Steps to Reproduce`** - reproducible numbered steps using **combined command + output code blocks** (place the command with a prompt prefix such as `$ <command>` followed directly by its output inside the **same** fenced block; never split command and output into two consecutive code blocks). Use `<SNIP>` on its own line to indicate omitted top, middle, or bottom output. Include relevant captioned screenshots (`*Figure N: <Tool> - <Proof>.*`) from lab notes when they strengthen visual proof (GUI tools, BloodHound graphs, high-impact compromise screens).
   - **`#### Remediation`** - concrete short-term fix and long-term architectural hardening (the first sentence is auto-extracted into executive recommendation sidebars in `executive-dark`, so lead with a clear imperative action)
8. **Conclusion & Next Steps** - prioritized remediation roadmap (Immediate / Short-Term / Strategic).

---

## Evidence Hygiene & Validation Gate (Mandatory)
- **No Speculative Language:** Never write *"could potentially allow"* or *"might enable"*; state only **proven** impact (*"allowed the assessor to..."*).
- **No Em-Dashes or Leftover Placeholders:** Eliminate all `—`, `TODO`, `TBD`, `PLACEHOLDER`, and unfilled `<...>` tokens before staging.
- **Explicit Test Boundaries:** Document what the assessment actually proved and where testing stopped (for example, stopped after confirming administrative read access without modifying production records).
- **Sanitize Evidence & Screenshot Obfuscation Gate (Mandatory):**
  - Mask flags (e.g., `[REDACTED]` or your voice profile's redaction convention), real passwords, session cookies, local attacker paths/usernames, and PII in logs and terminal blocks.
  - **Screenshot Audit:** Before embedding screenshots from lab notes or attachments, evaluate which images add genuine visual proof per finding (GUI views, BloodHound graphs, high-impact compromise captures) and inspect every candidate image for unredacted items (plaintext passwords, NTLM/Kerberos hashes, session tokens, internal hostnames/IPs outside scope, local attacker prompts/paths, or PII). Explicitly notify the tester with a per-image obfuscation checklist before finalizing the report.
  - **Asset Co-location:** Always copy every referenced screenshot into a co-located `assets/` folder next to the staged and delivered report `.md` so relative image paths resolve cleanly during re-rendering.
- **Reproducibility:** Every finding must specify exact target host/IP/port/URL/parameter and exact reproducible commands.
- **Honest Severity:** Rate severity using CVSS 3.1 based on proven impact in target context; cross-reference chained findings explicitly (e.g., `WPT-006 -> WPT-001 -> WPT-005`).
- **Automated Pre-Gate Linter:** Run `python -I _tools/check_writing.py <draft.md> --mode <walkthrough|report> [--target-ip <IP>] [--strict]` and pass the 2-pass editorial rubric in `anti-slop-guide.md` before presenting drafts to the learner.
