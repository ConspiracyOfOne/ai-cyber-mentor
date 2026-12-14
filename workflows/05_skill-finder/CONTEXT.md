# 05_skill-finder - search, audit and install external skills

One job: discover relevant penetration testing or red-team agent skills from `skills.sh` and curated GitHub repositories, security-audit them before installation, and register approved skills in gitignored `setup/installed-skills.md`.

## Inputs
- Working (this run): learner's requested topic, cert domain, or skill gap (e.g., "Active Directory", "Kubernetes", "Mobile", "Cloud IAM")
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Local skills overlay (optional): `setup/installed-skills.md` (starter: `setup/installed-skills.example.md`)
- Reference (every run): `../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../_shared/skill-routing.md`
- Reference (every run): `references/audit-rubric.md`
- Reference (catalog lookup): `../../_shared/reference-catalogs/pentest-skills.md`
- Reference (catalog lookup): `../../_shared/reference-catalogs/claude-bughunter-pentest-skills.md`

Do NOT load: active lab artifacts in `<vault_root>/<labs_folder>/` or `04_writeup-assistant/` references.

## Process
1. **Check Local Catalogs First:** Search `_shared/reference-catalogs/pentest-skills.md` and `_shared/reference-catalogs/claude-bughunter-pentest-skills.md` for already-vetted skills matching the learner's need.
2. **Search Online Registries (if needed):** If `npx` is available and online search is permitted, search `skills.sh` via `npx skills find <query>` or web search reputable repositories; rank top 3–5 candidates by relevance, maintainer reputation, stars/installs, and maintenance freshness.
3. **Mandatory Audit-Before-Install:** Before recommending installation, inspect the candidate's `SKILL.md` and any bundled scripts against `references/audit-rubric.md` (prompt injection check, hidden shell execution, network exfiltration, educational guardrail compatibility, scope overlap).
4. **Stage Audit Summary:** Resolve `<drafts_dir>` as `<vault_root>/<drafts_folder>/skills/` from `setup/profile.md` (defaulting `<vault_root>` to `user_files/` and `<drafts_folder>` to `drafts`). Write a concise audit report to `<drafts_dir>/<topic>-skill-audit.md` listing each candidate's verdict (`PASS` / `CAUTION` / `REJECT`), exact install command, and recommended scope (project vs. global).
5. **Install & Register (Only After Approval):** Once the learner explicitly approves a skill at the Check gate, run the install command (or provide it for the learner to run) and add a row to gitignored `setup/installed-skills.md` (copying `setup/installed-skills.example.md` first if it does not exist) so tracked `_shared/skill-routing.md` stays clean.

## Outputs
- `<vault_root>/<drafts_folder>/skills/<topic>-skill-audit.md` (ranked candidates + 6-point safety audit verdicts)
- Updated gitignored `setup/installed-skills.md` registry row (only after learner approves installation)

## Check
The learner reviews `<vault_root>/<drafts_folder>/skills/<topic>-skill-audit.md` and explicitly approves which skill(s) (if any) to install. Never install an unaudited skill or auto-install without approval.
