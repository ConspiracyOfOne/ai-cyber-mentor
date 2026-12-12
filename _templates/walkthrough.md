---
title: "<Platform> - <Target Name> Writeup"
description: A walkthrough of the <Platform> <Target Name> lab. It covers <key techniques>.
date: YYYY-MM-DD 00:00:00 +0000
last_modified_at: YYYY-MM-DD 00:00:00 +0000
categories: [Writeups, <Platform>]
tags: [<Platform>, <OS>, <Difficulty>, <Tool>, <Key Technique>]
pin: false
image:
  path: /assets/writeups/<platform>/<slug>/banner.png
  alt: Background photo credit
---

Lab Link: [<Platform URL>](<Platform URL>)<br>
Author: [<Author Name>](<Author URL>)<br>
Difficulty: <span style="color: #ef9c03"> **Medium** </span><br>

<Concise 1-paragraph overview of the target environment and high-level attack path.>

## Information Gathering

We start by scanning open ports and identifying running services on the target.

```bash
sudo nmap --min-rate 3000 -sVC -O -Pn <TARGET_IP> -v
```

Command Breakdown:
- `sudo nmap`: Run Nmap with elevated privileges.
- `--min-rate 3000`: Send at least 3000 packets per second to speed up the scan.
- `-sVC`: Run version detection (`-sV`) and default scripts (`-sC`).
- `-O`: Detect the target operating system.
- `-Pn`: Skip host discovery and treat the target as online.
- `<TARGET_IP>`: Target host IP address.
- `-v`: Enable verbose output.

```text
<Trimmed command output using --SNIP-- and [REDACTED] where needed>
```

| Service/Port | Application |
|---|---|
| 80/tcp | `<Web Server Version>` |

![Initial Enumeration](/assets/writeups/<platform>/<slug>/enum.png)
_Tool - Initial enumeration evidence_

## Vulnerability Research and Analysis

<When introducing a vulnerability, CVE, AD ACL right, or attack technique for the first time, research it via `_shared/reputable-sources.md` (Tier 1 -> Tier 2) and add a 2 to 4 sentence inline explanation covering what it is, prerequisites, and high-level mechanics.>

## Exploitation

<Walk through verified exploitation steps and foothold access, including a first-time `Command Breakdown:` for each new tool or subcommand.>

## Post-Exploitation

<Document credential discovery, internal enumeration, lateral movement, or Active Directory path analysis (omit if standalone host).>

## Privilege Escalation

<Document the local enumeration clue and verified steps to root / SYSTEM / Domain Admin.>

## Commercial Penetration Test Report

> If the embedded PDF report does not render in your browser, download it [here](/assets/writeups/<platform>/<slug>/<Target> - Findings Report.pdf).
{: .prompt-info }

<embed src="/assets/writeups/<platform>/<slug>/<Target> - Findings Report.pdf" width="100%" height="850" type="application/pdf">

## Conclusion

<Summarize the attack chain, key methodology takeaways, and defensive lessons in 1 concise paragraph or 3 to 5 bullets.>

## References

- [<CVE or Concept Title> - <Tier 1 / Tier 2 Source>](https://nvd.nist.gov)
