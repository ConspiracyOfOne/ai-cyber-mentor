# Optional External Skill Routing Bridge

This workspace is **100% self-contained** without third-party dependencies. If you also install external pentest skill bundles (such as `Claude-BugHunter` or `skills.sh` packs), use this routing table so the mentor loads the right skill for the right surface without wasting context on out-of-scope skills.

## Scope Boundary Rule
| Domain | Primary Source | Optional External Skill Pack |
|---|---|---|
| **Web Apps, APIs, Auth/SSO, Cloud, External Recon, Reporting** | Your Obsidian vault + `_shared/` | `Claude-BugHunter` (`web2-recon`, 58 `hunt-*` skills, `exploit-completion`, `triage-validation`, `evidence-hygiene`, `report-writing`, `redteam-report-template`) or `skills.sh` (`web-app-penetration-testing`, `api-security-testing`, `ctf-web`) |
| **Internal Active Directory, Pivoting, Local Linux/Win Privesc, C2/OPSEC** | **Your Obsidian Methodologies & Cheat Sheets** + `01_lab-coach` | *Intentionally outside `Claude-BugHunter` scope*; search `skills.sh` via `workflows/05_skill-finder/CONTEXT.md` if needed |
| **Reverse Engineering, Binary Pwn, Crypto, Forensics, Mobile** | Your notes + `01_lab-coach` | `ljagiello/ctf-skills` (`ctf-reverse`, `ctf-pwn`, `ctf-crypto`, `ctf-forensics`) or `yaklang/hack-skills` (`android-pentesting-tricks`, `ios-pentesting-tricks`, `kubernetes-pentesting`) |

## Quick Phase-to-Skill Lookup (When `Claude-BugHunter` Is Installed)
- **Recon & Surface Mapping:** `web2-recon`, `osint-methodology`, `recon-scope-triage`, `hunt-source-leak`, `hunt-spa-api`, `hunt-shadow-api`, `hunt-ntlm-info`, `bb-methodology`, `redteam-mindset`
- **Web Injection & Server-Side:** `hunt-sqli`, `hunt-nosqli`, `hunt-xss`, `hunt-dom`, `hunt-ssti`, `hunt-lfi`, `hunt-xxe`, `hunt-ssrf`, `hunt-rce`, `hunt-file-upload`, `hunt-deserialization`, `hunt-ldap`
- **Auth, Access Control & Logic:** `hunt-idor`, `hunt-auth-bypass`, `hunt-ato`, `hunt-jwt-crypto`, `hunt-oauth`, `hunt-saml`, `hunt-session`, `hunt-mfa-bypass`, `hunt-forgot-password`, `hunt-brute-force`, `hunt-business-logic`, `hunt-race-condition`
- **Frameworks:** `hunt-nextjs`, `hunt-nodejs`, `hunt-laravel`, `hunt-springboot`, `hunt-aspnet`, `hunt-sharepoint`, `hunt-graphql`, `hunt-grpc`, `hunt-websocket`
- **Perimeter & Cloud:** `hunt-cloud-misconfig`, `cloud-iam-deep`, `hunt-k8s`, `hunt-cicd`, `m365-entra-attack`, `okta-attack`, `enterprise-vpn-attack`
- **Proof & Reporting:** `exploit-completion`, `triage-validation`, `evidence-hygiene`, `report-writing`, `redteam-report-template`

## Installed Custom Skills Registry
*(Personal installed skills are stored in gitignored `setup/installed-skills.md`, copied from `setup/installed-skills.example.md` and updated by `workflows/05_skill-finder/CONTEXT.md` after passing the Audit-Before-Install gate, so this tracked routing table stays clean on upstream updates.)*

| Skill Name | Source Repo | Domains Covered | Audited Date | Status |
|---|---|---|---|---|
| *(Example)* `claude-bughunter` | `ElementalSoul/claude-bughunter` | Web/External/Cloud/Reporting | Reference catalog | Optional |

## Full Source Reference Catalogs
- [Claude-BugHunter Pentest Skills Reference](reference-catalogs/claude-bughunter-pentest-skills.md)
- [HTB CPTS Study Workflow Reference](reference-catalogs/cpts-bughunter-study-workflow.md)
- [Curated skills.sh Pentest Catalog](reference-catalogs/pentest-skills.md)
