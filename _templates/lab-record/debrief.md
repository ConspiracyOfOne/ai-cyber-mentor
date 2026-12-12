# Post-Lab Debrief: <Lab / Target Name>

- **Date:** YYYY-MM-DD
- **Platform / Difficulty:** `<Platform>` | `<Easy / Medium / Hard>`
- **Cert Track:** `<HTB CPTS / OSCP / CRTP / CRTO / CWES / CAPE>`
- **Coaching Mode Used:** `<guided / exam-prep / pair>` (Max hint level if exam-prep: `Solo / L1 / L2 / L3`)
- **Time Spent:** `Xh Ym`

## 1. End-to-End Attack Chain
`Recon` -> `Foothold` -> `User / Pivot` -> `Privilege Escalation` -> `Root / DA`

## 2. Key Commands & Cleaner Alternatives

| Phase | Command Used | What It Achieved | Mentor Tip / Exam Alternative |
|---|---|---|---|
| Recon | | | |

## 3. Coaching Review (What Worked vs. Blind Spots)
- **Strengths:**
- **Friction / Time Lost:** (Phase, wrong assumption, signal missed)
- **Next-Time Adjustment:**

## 4. New Playbook Rules (`IF -> THEN`)
- **IF** `<observable signal>`, **THEN** `<specific check or verification>`.
- **IF** `<tool / payload fails with symptom>`, **THEN** `<diagnostic step>`.

## 5. Playbook Evolution Proposals (Select to Execute)

### A. Methodology Updates (`02_methodology-builder`)
- [ ] Target file: `<Methodology Name>.md` | Add/update `<Section / TTP / IF->THEN rule>`

### B. Cheat Sheet Updates (`03_cheatsheet-builder`)
- [ ] Create / Update: `<Cheat Sheet Name>.md` | Add `<Tool / Command / OPSEC note>`

### C. Write-up & Commercial Report Readiness (`04_writeup-assistant`)
- [ ] All screenshots & sanitized outputs saved in `artifacts/`, with `Severity Rationale` and `Test Boundary` noted
- [ ] Generate paired `walkthrough.md` + `pentest-report.md` -> lint with `_tools/check_writing.py` -> render PDF (`--theme executive-modern` or `--theme executive-dark`)
