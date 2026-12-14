# Post-Lab Debrief & Playbook Handoff Protocol

Run this protocol at the end of every completed lab to turn experience into durable skill and structured Obsidian playbook updates.

## Required Sections in `<vault_root>/<labs_folder>/<lab-slug>/debrief.md`
1. **End-to-End Attack Chain Summary:** Clean arrow timeline (`Recon -> Foothold -> Lateral Movement -> Privesc -> Objective`).
2. **Commands & Tools Review:** Compact table of key commands run during the lab, what each achieved, and any cleaner/faster/more OPSEC-friendly alternative the learner should know for exams.
3. **Methodology & Blind-Spot Coaching:**
   - What went well (good hypotheses, disciplined enumeration).
   - Where time was lost (wrong assumption, missed signal, or tunnel vision).
   - Concrete guidance on how to handle that pattern faster next time.
4. **Extracted `IF -> THEN` Rules:** 2–5 crisp rules ready for methodologies or exam cheat sheets:
   - `IF <observable signal>, THEN <specific verification step>.`
5. **Actionable Handoff Proposals:**
   - **Methodology Updates (`02_methodology-builder`):** Exact target methodology file(s) and which new TTPs, checklists, or `IF -> THEN` cues should be added or refined.
   - **Cheat Sheet Updates (`03_cheatsheet-builder`):** Exact new cheat sheets to create or existing cheat sheets to enrich with newly learned commands/flags/troubleshooting tips.
   - **Write-up & Report Readiness (`04_writeup-assistant`):** Checklist of findings (with provisional severities, `Severity Rationale`, and `Test Boundary`), confirmation that screenshots/logs are saved and redaction-ready in `<vault_root>/<labs_folder>/<lab-slug>/artifacts/`, and a quick list of CVEs/attack techniques/CWEs/MITRE ATT&CK links to research via `_shared/reputable-sources.md` during drafting.
