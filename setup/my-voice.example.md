---
type: voice-profile
framework: standard-markdown
---

# Personal Write-up Voice (Example — Copy to `setup/my-voice.md`)

> Copy this file to `setup/my-voice.md` or run the Style Extractor in `workflows/04_writeup-assistant/references/style-extractor.md` on 2–3 of your own posts. `setup/my-voice.md` is gitignored.

## Tone & Perspective
- **Voice:** Clear, practical, first-person technical walkthrough ("I ran...", "Next, we enumerate...").
- **Audience:** Cybersecurity learners and practitioners preparing for hands-on certifications.
- **Teaching Style:** Explain *why* each enumeration signal led to the next step—don't just dump commands. Show dead ends briefly when they teach a useful lesson.

## Frontmatter Schema (Blog Post)
```yaml
---
title: "<Platform> - <Target> Writeup"
date: YYYY-MM-DD HH:MM -0500
categories: [Writeups, <Platform>]
tags: [<Platform>, <OS/Type>, <Difficulty>, <Key Technique>]
---
```

## Section Cadence
1. **Intro & Target Card:** 2–3 sentence overview, target metadata (Platform, OS, Difficulty, Key Techniques), and high-level attack chain summary.
2. **Enumeration:** Port scans, service banners, web/AD discovery with key output snippets highlighted.
3. **Vulnerability Analysis & Foothold:** How the weakness was confirmed and exploited cleanly.
4. **Lateral Movement / Post-Exploitation (if applicable):** Credential harvesting, pivoting, or internal enumeration.
5. **Privilege Escalation:** Local enumeration signal → root/SYSTEM/DA path.
6. **Commercial Penetration Test Report:** Embedded PDF (`<embed>`) or linked companion report summarizing findings professionally.
7. **Key Takeaways / Lessons Learned:** 3–5 concise bullets (`IF → THEN` lessons or remediation highlights).

## Formatting Habits
- Wrap commands in language-tagged fenced blocks (`bash`, `powershell`, `http`, `sql`).
- Redact flags, hashes, and sensitive tokens cleanly (e.g., `[^FLAGREDACTED]`).
- Caption every screenshot concisely (`Figure N: <Tool> – <What it proves>`).
