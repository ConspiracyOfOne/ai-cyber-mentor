---
title: "<Platform> - <Target Name> Writeup"
date: YYYY-MM-DD 12:00 -0500
categories: [Writeups, <Platform>]
tags: [<Platform>, <OS>, <Difficulty>, Pentest Report, <Key Technique>]
pin: false
image:
  path: "/assets/ctf/<slug>/img/<cover>.png"
---

<2–3 sentence overview of the lab target, simulated scenario, and core attack path.>

Lab Link: `<Platform URL>`<br>
Difficulty: <span style="color: #ef9c03"> **Medium** </span><br>
Focus Areas: `<e.g., Web Enumeration, IDOR, Active Directory, Privilege Escalation>`<br>

---

## Reconnaissance & Enumeration

<Explain initial scanning/discovery steps and highlight the exact signals that guided your next move.>

```bash
nmap -sC -sV -p- <TARGET_IP> -oA nmap/full
```

![Enumeration Output](/assets/ctf/<slug>/img/enum.png)
*Figure 1: Initial service enumeration.*

## Vulnerability Analysis & Foothold

<Walk through how you verified the vulnerability and achieved initial access.>

## Lateral Movement / Post-Exploitation

<Document credential discovery, internal pivoting, or host enumeration (remove if standalone box).>

## Privilege Escalation

<Document local enumeration clue -> root / SYSTEM / Domain Admin.>

## Commercial Penetration Test Report

> If the embedded PDF report does not render in your browser, download it [here](/assets/ctf/<slug>/files/<Target> - Findings Report.pdf).
{: .prompt-info }

<embed src="/assets/ctf/<slug>/files/<Target> - Findings Report.pdf" width="100%" height="850" type="application/pdf">

## Key Takeaways & Lessons Learned

- `<Lesson 1: methodology or signal takeaway>`
- `<Lesson 2: defensive / remediation insight>`
