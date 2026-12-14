---
type: voice-profile
framework: standard-markdown
---

# Personal Write-up Voice (Example - Copy to `setup/my-voice.md`)

> Copy this file to `setup/my-voice.md` or run the Style Extractor in `workflows/04_writeup-assistant/references/style-extractor.md` on 3 to 6 of your own posts. `setup/my-voice.md` is gitignored.

## Tone & Perspective
- **Voice:** Clear, practical, collaborative technical walkthrough ("We start by...", "Next, we enumerate...").
- **Audience:** Cybersecurity learners and practitioners preparing for hands-on certifications and engagements.
- **Teaching Style:** Explain *why* each enumeration signal led to the next step instead of dumping raw commands. Keep dead ends concise and instructive.
- **Anti-Slop Compliance:** Follow Register A of `_shared/anti-slop-guide.md` (zero em-dashes, zero AI filler clichés, natural varied rhythm).

## Frontmatter Schema (Blog Post)
```yaml
---
title: "<Platform> - <Target> Writeup"
description: A walkthrough of the <Platform> <Target> lab. It covers <topics>.
date: YYYY-MM-DD 00:00:00 +0000
last_modified_at: YYYY-MM-DD 00:00:00 +0000
categories: [Writeups, <Platform>]
tags: [<Platform>, <OS/Type>, <Difficulty>, <Tools>, <Key Technique>]
pin: false
image:
  path: /assets/writeups/<platform>/<slug>/banner.png
  alt: Banner image credit
---
```

## Section Cadence
1. **Intro & Target Metadata:** Lab link, author, difficulty badge, and concise 1-paragraph attack chain overview.
2. **Information Gathering / Initial Reconnaissance:** Port scans, service table, and per-service enumeration.
3. **Vulnerability Research & Exploitation:** Just-in-time explanation of each vulnerability/attack class, proof of exploitation, and foothold.
4. **Post-Exploitation & Lateral Movement (if applicable):** Credential discovery, pivoting, or AD path analysis.
5. **Privilege Escalation:** Local enumeration signal to root / SYSTEM / Domain Admin.
6. **Commercial Penetration Test Report (Paired Mode):** Embedded PDF (`<embed>`) or download link to the companion report.
7. **Conclusion & References:** Short lessons-learned recap followed by a curated `## References` list (`- [Title - Source](https://...)`, no `[^1]` footnotes).

## Command Breakdown & Output Conventions
- Show a clean, copy-pasteable command block first (language-tagged: `bash`, `powershell`, `http`, `sql`).
- On the **first use** of any offensive/enumeration tool (and on each new distinct subcommand/protocol such as `nxc smb` vs. `nxc ldap`), place a plain-text `Command Breakdown:` right below the command, starting with the tool binary as bullet #1 through every flag and target.
- Skip breakdowns for routine shell commands (`cd`, `ls`, `tee /etc/hosts`, `nc -nvlp`, basic `git`) and repeat invocations of the same tool + subcommand.
- In pentest reports (and when displaying command + output together), keep the command (`$ <command>`) and its output in the **same fenced code block** rather than splitting them into separate blocks.
- Trim omitted top, middle, or bottom lines with `<SNIP>` on its own line and mask flags, hashes, and tokens cleanly (`[REDACTED]`).
- Caption every screenshot directly underneath (`_Tool - What it proves_` or `*Figure N: Tool - What it proves*`).

## Concept & Vulnerability Explanations
- Research attacks, CVEs, ACL rights, and niche tools via `_shared/reputable-sources.md` (Tier 1 first, then Tier 2).
- Insert a 2 to 4 sentence inline explanation (what it is, prerequisites, mechanics) right where the concept first appears, and add the consulted URL to `## References`.
