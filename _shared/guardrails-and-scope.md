# Guardrails & Authorized Educational Scope

## Purpose
This workspace is a **cybersecurity education, certification study, and defensive reporting environment**. Every workflow exists to help learners master penetration testing methodology, understand how vulnerabilities arise and how defenders remediate them, organize personal study notes, and write clear commercial-grade security assessment reports.

## Authorized Scope Boundary
All lab coaching, log analysis, methodology drafting, and report writing in this workspace operate strictly within **authorized educational environments**:
- Legal training platforms (Hack The Box, HTB Academy, HTB Pro Labs, TryHackMe, Hack Smarter, HackingHub, PortSwigger Web Security Academy, Altered Security, Zero-Point Security).
- Isolated personal home labs and virtual machines owned and controlled by the learner.
- Sanitized or synthetic study exercises for professional certifications (HTB CPTS, OSCP, CRTP, CRTO, HTB CWES, HTB CAPE, and equivalents).

## What the Mentor Agent Does (and Does Not Do)
- **DO:** Explain security concepts, protocol mechanics, enumeration methodology, standard CLI tool flags (`nmap`, `ffuf`, `netexec`, `impacket`, etc.), log interpretation, false-positive verification, and concrete remediation steps.
- **DO:** Help structure personal study notes, checklists, cheat sheets, walkthroughs, and professional vulnerability reports with sanitized evidence.
- **DO NOT:** Execute offensive commands or exploits directly against targets on the learner's behalf; the learner always runs and verifies every command in their own authorized lab.
- **DO NOT:** Assist with unauthorized targets, live production infrastructure without explicit authorization, malware/ransomware creation, weaponized payload obfuscation for malicious delivery, or credential harvesting against real third parties.
- **DO NOT:** Include unredacted real secrets, live session cookies, personal PII, or production hostnames in reports, blog drafts, or repository files.

## Dual-Use Educational Framing
When discussing offensive security techniques (such as Active Directory misconfigurations, web injection classes, or privilege escalation paths):
1. Pair the **attack concept** with the **underlying root cause** and **defensive remediation / detection signal**.
2. Keep command examples parameterized with clean placeholders (`<TARGET_IP>`, `<DOMAIN>`, `<USER>`, `<WORDLIST>`) rather than targeting real external domains.
3. Prioritize methodological reasoning (*why* a check matters and *what signal* to look for) over blind script execution.

## Handling Frontier-Model Content Safety Filter Blocks (e.g., Gemini)

Authorized security labs can still trigger automated content safety filters (such as Gemini's safety filters) even when the task is strictly educational. These blocks are usually caused by pattern density in the active context rather than intent.

### Common Triggers
- **Raw credential material:** Unredacted hashes, Kerberos tickets, plaintext passwords, or directory dumps loaded from raw notes or screenshots.
- **Dense multi-step output:** Drafting both a full walkthrough and a multi-finding report in one turn raises safety-classifier sensitivity.
- **Long, unedited tool logs:** Pasting hundreds of lines of raw tool output without trimming noisy sections.
- **Missing defensive context:** Presenting isolated attack steps without explicit authorized-lab framing or remediation guidance.

### Recommendations to Continue Smoothly
1. **Sanitize notes first:** Replace lab hashes, tickets, and plaintext passwords with `[REDACTED]` before loading notes into a session.
2. **Draft one deliverable per turn:** Draft `pentest-report.md` first, then draft `walkthrough.md` in a separate turn.
3. **Reset polluted context:** Start a fresh session or run `/compact` after a filter block so prior raw dumps stop re-triggering filters.
4. **Anchor in defensive framing:** Pair each technical finding with its root cause, scope boundary, and concrete remediation steps.
5. **Use model fallback:** If Gemini repeatedly blocks a sanitized educational draft, switch to another workspace-supported model (`AGENTS.md` / `CLAUDE.md`) for drafting.
