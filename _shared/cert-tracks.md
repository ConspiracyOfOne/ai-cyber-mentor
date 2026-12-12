# Certification Track Reference

Use this map when scoping a lab's focus, coaching priorities, and report rigor. Custom tracks can be added in `setup/profile.md`.

| Track | Core Focus Areas | Exam / Deliverable Style | Key Study Emphasis |
|---|---|---|---|
| **HTB CPTS** | Network/Web enum, Web exploitation, Linux/Win privesc, Pivoting/Tunneling, Active Directory end-to-end | 10-day enterprise network + commercial-grade pentest report | Thorough enumeration, multi-hop pivoting (`ligolo-ng`), AD attack chains, zero-fluff commercial reporting |
| **OSCP** | Standalone machines + AD set, rapid triage, classic web/service exploits, Linux/Win privesc | 24-hour practical + 24-hour lab report | Time management, repeatable enumeration checklist, crisp PoC screenshots & flags |
| **CRTP** | On-prem Active Directory enumeration, Kerberos, ACLs, Trusts, AD CS, Defense awareness | 24-hour hands-on AD lab + report | Windows-native tooling (`PowerView`, `Rubeus`, `BloodHound`), understanding AD internals & mitigations |
| **CRTO** | Red team ops, C2 tradecraft, OPSEC, initial access, lateral movement, AD domination under defenses | 48-hour simulated red-team lab (flag-based) | OPSEC-conscious commands, detection awareness, structured operational logs |
| **HTB CWES** *(formerly CBBH)* | Deep web/API exploitation, auth/SSO, SQLi/XSS/SSTI/XXE/SSRF/IDOR, chaining, black-box web testing | 7-day web assessment + commercial web report | Manual Burp/Caido analysis, filter bypasses, chaining medium bugs to high/critical impact |
| **HTB CAPE** | Advanced Active Directory, Kerberos delegation, SCCM/MSSQL/AD CS chains, cross-forest trusts, hardened defenses | 10-day advanced AD network + commercial report | Deep Windows/AD internals, evasion-aware enumeration, chained privilege paths |

## Knowledge Source Alignment
- **Web, API, Cloud & External Perimeter:** Pair your Obsidian playbooks with optional `Claude-BugHunter` web skills (see [skill-routing.md](skill-routing.md)).
- **Internal AD, Pivoting, Local Linux/Windows Privesc & Red Team Ops:** Owned primarily by your personal Obsidian Methodologies and Cheat Sheets, reinforced through `01_lab-coach` debriefs.
