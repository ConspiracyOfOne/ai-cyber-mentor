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
- **Vault Root:** `user_files` (path to your Obsidian vault, `..` if dropped inside a vault, or leave blank/`user_files` to use gitignored `user_files/` in the workspace root)
- **Labs Folder:** `labs` (resolved under `Vault Root`; defaults to `user_files/labs` when `Vault Root` is blank)
- **Drafts Folder:** `drafts` (resolved under `Vault Root`; stores staged outputs under `01_draft/`, `02_render-pdf/`, `methodologies/`, `cheatsheets/`, and `skills/`)
- **Methodologies Folder:** `methodologies` (e.g., `00 - METHODOLOGIES` in Obsidian; resolved under `Vault Root`)
- **Cheat Sheets Base Folder:** `cheatsheets` (e.g., `01 - CHEAT SHEETS` or phase folders in Obsidian; resolved under `Vault Root`)
- **Write Mode:** `stage-then-approve` (always stage in `<Vault Root>/<Drafts Folder>/` first; write to final vault folders only after human approval)

## Blog, Write-up & Report Paths
- **Blog Posts Folder:** `` (optional; leave blank to default to `<Vault Root>/blogs`)
- **Blog Posts Subfolders:** `by-platform` (`by-platform` | `flat` | custom)
- **Blog Assets Folder:** `` (optional; leave blank to default to `<Vault Root>/blogs/assets`)
- **Blog Framework:** `standard-markdown` (or `jekyll-chirpy`, `hugo`, `astro`)
- **Reports Folder:** `` (optional; leave blank to default to `<Vault Root>/reports`)
- **Reports Organization:** `per-target-folder` (`per-target-folder` (`<slug>/`) | `by-platform` | `flat`)
- **Report Filename Pattern:** `<Target> - Findings Report.pdf`
- **Obsidian Write-ups Copy Folder:** `none` (optional secondary vault copy folder)
- **Obsidian Reports Copy Folder:** `none` (optional secondary vault copy folder)
- **Write-up / Report Write Mode:** `stage-then-approve` (always stage drafts in `<Vault Root>/<Drafts Folder>/01_draft/` and rendered files in `<Vault Root>/<Drafts Folder>/02_render-pdf/` first; publish to final blog, report, or vault folders only after human approval)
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
