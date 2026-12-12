---
type: cheatsheet
category: "<Reconnaissance | Enumeration | Exploitation | Pivoting | Privilege Escalation>"
methodology: "[[<Parent Methodology Name>]]"
tags:
  - CPTS
  - RedTeam
  - <TopicTag>
updated: YYYY-MM-DD
---

# Overview
---
<2–4 sentences explaining what this technique/tool does and how it works.>

- **When to Use:** `<Observable signal or trigger that tells you to open this cheat sheet>`
- **Prerequisites:** `<Required network access, credentials, or privileges>`

# Quick Reference
---
| Goal | Tool | Command |
|---|---|---|
| `<Most common action 1>` | `<tool>` | `<tool> -flag <TARGET_IP>` |
| `<Most common action 2>` | `<tool>` | `<tool> -flag <DOMAIN>/<USER>:<PASS>@<TARGET_IP>` |

# Cheat Sheet
---
## From Linux

### <Tool> - <Specific Action>

<1-line description of when to use this command.>
```bash
<tool> -flag1 <TARGET_IP> -o <OUTPUT>
```
* `<TARGET_IP>`: Target host IP or FQDN
* `-flag1`: Explain what this non-obvious flag controls
* **Expected Signal:** `<What output confirms success vs. common failure>`

## From Windows

### <Tool> - <Specific Action>

<1-line description of when to use this command.>
```powershell
<command> -Target <TARGET_HOST>
```
* **Expected Signal:** `<What output confirms success>`

# Troubleshooting & OPSEC
---
- **Common Error (`<error string>`):** `<Root cause and exact fix>`
- **OPSEC / Noise Note:** `<Lockout risk, loud event IDs, or quieter alternative>`
