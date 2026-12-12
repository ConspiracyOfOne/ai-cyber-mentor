---
type: user-profile
link_style: obsidian          # obsidian | markdown
default_coach_mode: guided    # guided | exam-prep | pair
default_pdf_theme: executive-modern  # executive-modern | executive-dark | corporate-classic | minimal-print | <custom>
default_page_size: letter            # letter | a4
---

# User Profile (Example - Copy to `setup/profile.md`)

> Copy this file to `setup/profile.md` and customize it. `setup/profile.md` is gitignored.

## Obsidian / Notes Paths
- **Vault Root:** `/path/to/your/ObsidianVault` (or `..` if dropped inside a vault, or `none` for local staging only)
- **Methodologies Folder:** `00 - METHODOLOGIES`
- **Cheat Sheets Base Folder:** `01 - CHEAT SHEETS` (or phase folders like `02 - INFORMATION GATHERING`, `03 - EXPLOITATION`)
- **Write Mode:** `stage-then-approve` (always draft in workflow `output/` first; write to vault only after human approval)

## Blog, Write-up & Report Paths
- **Blog Posts Folder:** `none` (or `/path/to/blog/_posts` or `/path/to/writeups`)
- **Blog Posts Subfolders:** `by-platform` (`by-platform` | `flat` | custom)
- **Blog Assets Folder:** `none` (or `/path/to/blog/assets/ctf` or `/path/to/writeups/assets`)
- **Blog Framework:** `standard-markdown` (or `jekyll-chirpy`, `hugo`, `astro`)
- **Reports Folder:** `none` (or `/path/to/reports` for final `.md`/`.html`/`.pdf` pentest reports)
- **Reports Organization:** `per-target-folder` (`per-target-folder` (`<slug>/`) | `by-platform` | `flat`)
- **Report Filename Pattern:** `<Target> - Findings Report.pdf`
- **Obsidian Write-ups Copy Folder:** `none` (optional secondary vault copy folder)
- **Obsidian Reports Copy Folder:** `none` (optional secondary vault copy folder)
- **Write-up / Report Write Mode:** `stage-then-approve` (always stage drafts and rendered files in workflow `output/` first; copy to blog, report, or vault folders only after human approval)
- **Default Deliverable Mode:** `paired` (`paired` | `walkthrough-only` | `standalone-report`)

## Learning & Certification Focus
- **Primary Cert Track:** `HTB CPTS`
- **Secondary Cert Tracks:** `OSCP`, `CRTP`, `CRTO`, `HTB CWES`, `HTB CAPE`
- **Lab Environment:** Authorized training platforms (HTB, HTB Academy, Pro Labs, TryHackMe, local home lab)
- **Preferred Toolbelt:** `nmap`, `ffuf`, `burpsuite` / `caido`, `netexec`, `impacket`, `bloodhound`, `ligolo-ng`

## Commercial Pentest Report Branding
- **Organization / Brand Name:** `Your Security Lab`
- **Short Acronym:** `YSL`
- **Assessor Name:** `Your Name`
- **Assessor Title:** `Penetration Tester`
- **Contact Email:** `you@example.com`
- **Classification Banner:** `BUSINESS CONFIDENTIAL`
- **Logo Path (optional):** ``
- **Primary Color Override (optional):** `` (e.g., `#0f172a`)
- **Accent Color Override (optional):** `` (e.g., `#4f46e5`)
- **Custom Report Themes Folder:** `setup/report-themes`

## External Skill Packs (Optional)
- **Claude-BugHunter Installed:** `false`
- **skills.sh CLI Available:** `false`
- **Notes:** Run `workflows/05_skill-finder/CONTEXT.md` anytime to discover, audit, and install relevant skills.
