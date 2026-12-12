# Reputable Security Research Sources Registry

Curated priority list and blocklist for researching vulnerabilities, attack techniques, protocols, and terminologies during **walkthrough creation** (`workflows/04_writeup-assistant/01_draft/`).

## How This Registry Works
- **Priority Order:** Search **Tier 1** primary/authoritative sources first, then **Tier 2** vetted practitioner and security research sources.
- **Unlisted Primary Sources:** The agent may cite an unlisted primary vendor advisory, official RFC, or official tool repository when needed, and should note it at the check gate so you can add it to gitignored `setup/custom-sources.md`.
- **Verification Rule (No Fabricated URLs):** Never cite a URL from memory without verifying it live. If offline or a page cannot be confirmed, insert `[VERIFY-SOURCE]` and flag it at the Stage 1 check gate.
- **Local Customization Overlay:** Copy `setup/custom-sources.example.md` to gitignored `setup/custom-sources.md` and add personal trusted domains or extra exclusions using `- [Source Name](https://domain.example) - Topics`. `_tools/check_writing.py` automatically merges `setup/custom-sources.md` on top of this file (or pass explicit `--sources` / `--custom-sources` paths).

---

## Tier 1: Primary & Authoritative Sources

### Vulnerabilities, Advisories & Standards
- [NIST National Vulnerability Database (NVD)](https://nvd.nist.gov) - Official CVE descriptions, CVSS scores, affected versions, and vendor advisories
- [MITRE ATT&CK](https://attack.mitre.org) - Adversary tactics, techniques, procedures, and mitigations
- [MITRE CWE](https://cwe.mitre.org) - Common Weakness Enumeration definitions and root causes
- [MITRE CVE](https://www.cve.org) - Canonical CVE records and CNA references
- [CISA Known Exploited Vulnerabilities (KEV)](https://www.cisa.gov) - Actively exploited vulnerability advisories and remediation guidance
- [FIRST CVSS Specification](https://www.first.org) - Official CVSS v3.1 / v4.0 scoring standards
- [IETF Datatracker / RFCs](https://datatracker.ietf.org) - Authoritative protocol specifications (HTTP, Kerberos, LDAP, SMB, OAuth, TLS)
- [NIST Computer Security Resource Center (CSRC)](https://csrc.nist.gov) - Security testing standards (SP 800-115, SP 800-53)

### Vendor Documentation & Advisories
- [Microsoft Learn](https://learn.microsoft.com) - Active Directory, Windows Internals, Kerberos, AD CS, PowerShell, IIS, WinRM, ACL documentation
- [Microsoft Security Response Center (MSRC)](https://msrc.microsoft.com) - Official Microsoft security bulletins (MS17-010, CVEs, patch guidance)
- [Red Hat Security Advisories](https://access.redhat.com) - Linux package CVEs and advisories
- [Debian Security Tracker](https://security-tracker.debian.org) - Linux vulnerability tracking and patch states
- [Ubuntu Security Notices](https://ubuntu.com/security) - Official Ubuntu CVE advisories
- [GitHub Advisories & Official Tool Repos](https://github.com) - Official security advisories (GHSA) and canonical tool repos (Certipy, NetExec, Impacket, BloodHound, pywhisker, targetedKerberoast, Responder, Chisel, Ligolo-ng)

### Web Application Security Authorities
- [OWASP Foundation](https://owasp.org) - OWASP Top 10, WSTG, ASVS, Cheat Sheet Series (SQLi, XSS, IDOR, SSRF, Auth, XXE, CSRF)
- [PortSwigger Web Security Academy](https://portswigger.net) - Authoritative web vulnerability mechanics, exploitation theory, and research papers

### Active Directory & Offense Research Authorities
- [SpecterOps](https://specterops.io) - Certified Pre-Owned (AD CS ESC1-ESC16), BloodHound, Active Directory ACL abuse whitepapers
- [SpecterOps Blog](https://posts.specterops.io) - Deep technical research on AD CS, Kerberos, DPAPI, and BloodHound attack paths
- [BloodHound Documentation](https://bloodhound.specterops.io) - Official BloodHound edge definitions (`GenericAll`, `ForceChangePassword`, `GenericWrite`, `WriteDacl`, `AddKeyCredentialLink`)

---

## Tier 2: Vetted Practitioner & Security Research Sources

### Technical Playbooks & Field References
- [The Hacker Recipes](https://www.thehacker.recipes) - Active Directory, Kerberos, AD CS, ACL abuse, Shadow Credentials, lateral movement, and web techniques
- [HackTricks](https://book.hacktricks.wiki) - Practical pentest methodology, Linux/Windows privilege escalation, AD, and service enumeration
- [PayloadsAllTheThings](https://swisskyrepo.github.io/PayloadsAllTheThings) - Structured vulnerability explanations and reference links
- [ADSecurity.org](https://adsecurity.org) - Sean Metcalf's Active Directory and Kerberos attack and defense deep dives
- [Dirk-jan Mollema Research](https://dirkjanm.io) - Primary research on Kerberos, delegation, NTLM relay, Entra ID, and AD CS
- [Red Team Notes (ired.team)](https://www.ired.team) - Offensive Windows internals, Active Directory, and post-exploitation notes
- [GTFOBins](https://gtfobins.github.io) - Unix binary privilege escalation reference
- [LOLBAS Project](https://lolbas-project.github.io) - Windows Living Off The Land binaries and scripts
- [Exploit-DB](https://www.exploit-db.com) - Verified public proof-of-concept exploits and advisories

### Security Vendor Research & Threat Intel
- [Semperis](https://www.semperis.com) - Active Directory attacks (Kerberoasting, Shadow Credentials, ACL abuse, AD CS) and hardening
- [CrowdStrike](https://www.crowdstrike.com) - Enterprise security glossary, threat techniques, and vulnerability breakdowns
- [SentinelOne](https://www.sentinelone.com) - Attack mechanics, Windows/AD exploitation, and CVE analysis
- [Rapid7](https://www.rapid7.com) - Vulnerability database, AttackerKB context, and remediation notes
- [SEC Consult](https://sec-consult.com) - Original security advisories and vulnerability disclosures
- [Black Hills Information Security (BHIS)](https://www.blackhillsinfosec.com) - Practical pentesting and Active Directory attack guides
- [SANS Internet Storm Center / Reading Room](https://www.sans.org) - Defensive and offensive security whitepapers
- [Tenable Research](https://www.tenable.com) - CVE technical analyses and exploitability breakdowns
- [Qualys Threat Research](https://blog.qualys.com) - Linux/Windows local privilege escalation advisories

---

## Custom / User-Added Sources

Keep personal source additions in gitignored `setup/custom-sources.md` (copied from `setup/custom-sources.example.md`) so pulling upstream updates never creates merge conflicts. `_tools/check_writing.py` merges `setup/custom-sources.md` on top of this registry automatically.

---

## Excluded / Blocklist

Do **not** cite these categories or domains in walkthroughs (hard-flagged by `_tools/check_writing.py`):

- [GeeksforGeeks](https://www.geeksforgeeks.org) - Generic SEO tutorial mill (use OWASP, PortSwigger, or Microsoft Learn instead)
- [TutorialsPoint](https://www.tutorialspoint.com) - Generic tutorial farm
- [W3Schools](https://www.w3schools.com) - Oversimplified web reference (use OWASP/MDN/RFCs for security topics)
- [Javatpoint](https://www.javatpoint.com) - Low-signal SEO content mill
- [Wallarm SEO Glossary](https://www.wallarm.com/what) - Shallow marketing glossary (prefer OWASP/PortSwigger/MITRE)
- [Medium (generic unverified posts)](https://medium.com) - Avoid generic user posts when a Tier 1 or Tier 2 source exists
- [Dev.to (generic unverified posts)](https://dev.to) - Avoid unverified summaries when primary docs exist
- [Quora](https://www.quora.com) - Unvetted Q&A forum
- [Reddit](https://www.reddit.com) - Unvetted discussion forum (follow links to primary sources instead)
