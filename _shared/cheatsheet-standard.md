# Cheat Sheet Note Standard (Exam-Fast Format)

Designed for **exam speed** (copy-paste ready in <10 seconds) while preserving the clarity and flag explanations of thorough certification playbook notes.

## Required Sections

### 1. YAML Frontmatter
```yaml
---
type: cheatsheet
category: <e.g., Reconnaissance | Enumeration | Exploitation | Pivoting | Privesc>
methodology: "[[<Parent Methodology Name>]]"   # or relative markdown link if link_style: markdown
tags:
  - CPTS
  - RedTeam
  - <TopicTag>
updated: YYYY-MM-DD
---
```

### 2. `# Overview` + `---`
- **2–4 lines max:** What the technique/tool accomplishes and how it works at a conceptual level.
- **When to Use:** Exact signal/trigger that tells you to open this cheat sheet.
- **Prerequisites:** Required access, creds, ports, or network position.

### 3. `# Quick Reference` + `---`
A compact table of the **top 3–5 most-used one-liners** for instant exam lookup:

| Goal | Tool | Command |
|---|---|---|
| Fast TCP host discovery | `fping` | `fping -asgq <TARGET_CIDR> \| tee hosts.txt` |

### 4. `# Cheat Sheet` + `---`
Organize commands into logical `##` groups (`## Passive`, `## Active`, `## From Linux`, `## From Windows`, `## Unauthenticated`, `## Authenticated`).

Each command entry (`### <Tool> - <Specific Action>`) includes:
1. **1-line purpose** explaining when to pick this variant.
2. **Fenced code block** with language tag (`bash`, `powershell`, `cmd`, `sql`, `http`) and consistent `<UPPER_SNAKE_PLACEHOLDERS>` (`<TARGET_IP>`, `<DOMAIN>`, `<USER>`, `<PASS>`, `<INTERFACE>`, `<OUTPUT>`).
3. **Key Flag Breakdown** (bullet list for non-obvious flags; skip trivial ones).
4. **Expected Signal / Output** (1 line: what proves it worked, or what common error means).

### 5. `# Troubleshooting & OPSEC` + `---` *(Optional, recommended for AD/Red Team/Pivoting)*
- Common failure modes (e.g., clock skew `KRB_AP_ERR_SKEW`, SMB signing required, AV/AMSI triggers, lockout thresholds) and exact fixes.
- Noise/detection notes (e.g., Event IDs, loud vs. quiet alternatives).

## Quality Rules
- Never leave hardcoded lab IPs/credentials in cheat sheet commands unless explicitly marked as an illustrative example; always parameterize with `<PLACEHOLDERS>`.
- Follow **Register B (ASD-STE100)** of [`anti-slop-guide.md`](anti-slop-guide.md) (<=20-word bullets, consistent technical terms, zero em-dashes or AI filler) and run `python -I _tools/check_writing.py <staged-note.md> --mode reference` before requesting vault write approval.
- When updating an existing cheat sheet, deduplicate overlapping commands and preserve the user's preferred tool choices.
- Always link back to the parent methodology note in frontmatter (`methodology:`).
