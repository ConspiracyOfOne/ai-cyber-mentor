# 01_draft - draft walkthrough and commercial pentest report

One job: turn raw lab notes, tool outputs, logs, and screenshots into a polished Blog Walkthrough (`walkthrough.md`) and a companion Commercial Penetration Test Report (`pentest-report.md`).

## Inputs
- Working (this run): `labs/<lab-slug>/notes.md`, `labs/<lab-slug>/debrief.md`, `labs/<lab-slug>/artifacts/` (or user-supplied notes/logs/screenshots)
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Local voice (if present): `setup/my-voice.md` (fallback: `setup/my-voice.example.md`)
- Reference (every run): `../../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../../_shared/writeup-standard.md`
- Template (every run): `../../../_templates/walkthrough.md`
- Template (every run): `../../../_templates/pentest-report.md`

Do NOT load: `02_methodology-builder/`, `03_cheatsheet-builder/`, `05_skill-finder/`, or unrelated labs.

## Process
1. **Verify Inputs & Mode:** Confirm whether the learner wants the **Paired Deliverable** (`walkthrough.md` + `pentest-report.md`, default) or **Standalone Exam Report** (`pentest-report.md` only). If critical proof (target IP/URL, commands, or findings list) is missing, ask concisely before drafting.
2. **Audit Evidence Hygiene First:** Verify all flags, real secrets, cookies, and sensitive PII are redacted consistently. Replace speculative phrasing (*"could potentially"*) with proven impact statements.
3. **Draft `pentest-report.md`:** Populate all YAML frontmatter fields from `setup/profile.md` (brand name, acronym, contact info, classification, default PDF theme) and structure every section per `_shared/writeup-standard.md` (Confidentiality, Overview, Severity Ratings, Scope, Executive Summary, Vulnerability Summary Table, Detailed Technical Findings with CVSS 3.1 + Evidence/Figures + Remediation, Conclusion).
4. **Draft `walkthrough.md` (if paired mode):** Match `setup/my-voice.md` strictly (frontmatter, tone, section flow, callouts, figure captions) and include the Penetration Test Report section pointing to the companion PDF path.
5. **Stage Outputs:** Save drafts to `output/<slug>-walkthrough.md` and `output/<slug>-pentest-report.md` (and copy into `labs/<lab-slug>/writeup/` if linked to a lab record).

## Outputs
- `output/<slug>-walkthrough.md` (blog walkthrough draft)
- `output/<slug>-pentest-report.md` (commercial pentest report Markdown ready for `02_render-pdf`)

## Check
The learner reviews both Markdown drafts for technical accuracy, CVSS ratings, redactions, screenshot paths, and personal voice before proceeding to `02_render-pdf` or approving delivery into the configured `Blog Posts Folder` (honoring `Blog Posts Subfolders`), `Blog Assets Folder`, and `Reports Folder` (honoring `Reports Organization`) in `setup/profile.md`.
