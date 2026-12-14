# 01_draft - draft walkthrough and commercial pentest report

One job: turn raw lab notes, tool outputs, logs, and screenshots into a polished, anti-slop Blog Walkthrough (`walkthrough.md`) and a companion Commercial Penetration Test Report (`pentest-report.md`).

## Inputs
- Working (this run): `<vault_root>/<labs_folder>/<lab-slug>/notes.md`, `<vault_root>/<labs_folder>/<lab-slug>/debrief.md`, `<vault_root>/<labs_folder>/<lab-slug>/artifacts/` (or user-supplied notes/logs/screenshots)
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Local voice (if present): `setup/my-voice.md` (fallback: `setup/my-voice.example.md`)
- Local sources overlay (optional): `setup/custom-sources.md`
- Reference (every run): `../../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../../_shared/writeup-standard.md`
- Reference (every run): `../../../_shared/anti-slop-guide.md`
- Reference (every run): `../../../_shared/reputable-sources.md`
- Template (every run): `../../../_templates/walkthrough.md`
- Template (every run): `../../../_templates/pentest-report.md`

Do NOT load: `02_methodology-builder/`, `03_cheatsheet-builder/`, `05_skill-finder/`, or unrelated labs.

## Process
1. **Verify Inputs & Mode:** Confirm whether the learner wants the **Paired Deliverable** (`walkthrough.md` + `pentest-report.md`, default), **Walkthrough Only**, or **Standalone Exam Report** (`pentest-report.md` only). If critical proof (target IP/URL, commands, or findings list) is missing, ask concisely before drafting.
   - **Safety-Filter Pre-Flight:** Before loading large raw lab logs, redact raw hashes, tickets, and plaintext credentials (see `../../../_shared/guardrails-and-scope.md`). In Paired mode, draft `pentest-report.md` and `walkthrough.md` in separate turns to avoid frontier-model content filter blocks.
2. **Audit Evidence Hygiene & Screenshots First (Mandatory Gate):**
   - Verify all flags, real secrets, cookies, local attacker paths/usernames, and sensitive PII are redacted consistently. Replace speculative phrasing (*"could potentially"*) with proven impact statements, and record explicit `Test Boundary` limits for every finding.
   - **Screenshot Audit & Obfuscation Gate:** Scan the lab notes and attachments folder for screenshots relevant to each finding (GUI views, BloodHound graphs, high-impact compromise proof). Visually inspect every candidate screenshot for unredacted passwords, NTLM/Kerberos hashes, tokens, out-of-scope internal hostnames/IPs, attacker terminal prompts/paths, or PII. Present a per-image obfuscation checklist to the tester before finalizing and copy approved images into `<draft_dir>/assets/<slug>/` so report image paths resolve cleanly.
3. **Research Attacks, Vulnerabilities & Finding References:**
   - **Walkthroughs:** Identify every vulnerability class, attack technique, CVE, Windows/AD ACL right, or niche application/protocol mentioned in the walkthrough. Research each item online using `../../../_shared/reputable-sources.md` (Tier 1 primary sources first, then Tier 2 vetted research; reject blocklisted SEO farms) and prepare a crisp **2 to 4 sentence inline explanation** on first mention plus verified URLs for `## References` (no Markdown `[^1]` footnotes).
   - **Pentest Reports:** Look up and verify authoritative URLs (CWE, MITRE ATT&CK, OWASP, NIST, Microsoft KB / vendor advisories) for every finding's `References` table row so every reference is a clickable Markdown hyperlink (`[Label](https://...)`). If a source cannot be verified live, mark `[VERIFY-SOURCE]` and flag it at the Check gate.
4. **Draft `pentest-report.md` (if paired or standalone report):**
   - Apply **Register B (ASD-STE100 Technical Precision)** from `../../../_shared/anti-slop-guide.md` (short active/imperative sentences, one word per concept, zero em-dashes, zero AI clichés, proven facts only).
   - Populate all YAML frontmatter fields from `setup/profile.md` (brand name, acronym, contact info, classification, `default_pdf_theme` -> `theme`, `default_page_size` -> `page_size`) and structure every section per `../../../_shared/writeup-standard.md`, including `Severity Rationale`, `Test Boundary`, and **hyperlinked `References`** inside every Technical Finding Metadata Table.
   - In `#### Evidence / Steps to Reproduce`, keep each command (`$ <command>`) and its output inside **one combined fenced code block** (never split command and output into two separate blocks) and place `<SNIP>` on its own line to denote omitted top, middle, or bottom output. Embed relevant captioned screenshots (`assets/<slug>/<image>.png`) where they strengthen proof.
   - Start every `#### Remediation` section with a crisp imperative action sentence (used to auto-populate the executive sidebar in `executive-dark`).
5. **Draft `walkthrough.md` (if paired or walkthrough only):**
   - Match `setup/my-voice.md` strictly (frontmatter, metadata block, tone/POV, lab skeleton, callouts, code highlighting if configured, screenshot captions, and companion PDF report embed in Paired mode).
   - Apply **Register A (Walkthrough Prose)** from `../../../_shared/anti-slop-guide.md` (natural varied rhythm, zero AI clichés/em-dashes/triplets/negative parallelisms).
   - Insert a plain-text `Command Breakdown:` right below the first occurrence of every offensive/enumeration tool **and** every distinct subcommand/protocol (e.g., `nxc smb` vs. `nxc ldap`, `certipy find` vs. `certipy req`), starting with the tool binary as bullet #1 through every flag and target. Skip routine shell glue (`cd`, `tee /etc/hosts`, `nc -nvlp`, basic `git`) and repeat invocations.
   - Embed the researched 2 to 4 sentence explanations inline on first mention, link CVEs/official repos inline, and collect verified URLs under `## References`.
6. **Mandatory 2-Pass Anti-Slop Audit & Linter Gate:**
   - Resolve `<draft_dir>` as `<vault_root>/<drafts_folder>/01_draft/` from `setup/profile.md` (defaulting `<vault_root>` to `user_files/` and `<drafts_folder>` to `drafts`).
   - Stage drafts to `<draft_dir>/<slug>-walkthrough.md` and/or `<draft_dir>/<slug>-pentest-report.md` (with referenced report images copied to `<draft_dir>/assets/<slug>/`).
   - Run the automated linter from the workspace root (add `--target-ip <TARGET_IP>` to catch Command Breakdown IP drift, `--strict` to fail on warnings, or `--sources <path>` for a custom sources file):
     ```bash
     python -I _tools/check_writing.py <draft_dir>/<slug>-walkthrough.md --mode walkthrough --target-ip <TARGET_IP>
     python -I _tools/check_writing.py <draft_dir>/<slug>-pentest-report.md --mode report
     ```
   - Fix all `FAIL` items and review every `WARN` item (including any copy-paste IP/username drift in Command Breakdowns and any unlisted reference domains).
   - Perform the Pass 2 50-point Stop-Slop rubric check from `../../../_shared/anti-slop-guide.md` (must score >= 35/50 with no dimension below 6; max two rewrite passes).
   - Copy approved staged files into `<vault_root>/<labs_folder>/<lab-slug>/writeup/` if linked to a lab record.

## Outputs
- `<vault_root>/<drafts_folder>/01_draft/<slug>-walkthrough.md` (anti-slop audited blog walkthrough draft)
- `<vault_root>/<drafts_folder>/01_draft/<slug>-pentest-report.md` (commercial pentest report Markdown ready for `02_render-pdf`)
- `<vault_root>/<drafts_folder>/01_draft/assets/<slug>/` (co-located report screenshots)

## Check
The learner reviews both Markdown drafts (plus the `_tools/check_writing.py` summary, the per-image **Screenshot Obfuscation Checklist**, and any newly cited domains suggested for gitignored `setup/custom-sources.md`) for technical accuracy, CVSS ratings, test boundaries, redactions, hyperlinked references, screenshot paths, and personal voice before proceeding to `02_render-pdf` or approving `stage-then-approve` delivery. When delivery is approved, apply the configured `setup/profile.md` fields (defaulting blank paths under `<Vault Root>` / `user_files/`): `Blog Posts Folder` (honoring `Blog Posts Subfolders` and `Blog Framework`), `Blog Assets Folder`, `Reports Folder` (honoring `Reports Organization`, `Report Filename Pattern`, and co-locating `assets/<slug>/` beside the delivered `.md`), and optional `Obsidian Write-ups Copy Folder` / `Obsidian Reports Copy Folder`.
