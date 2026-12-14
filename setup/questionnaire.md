# Onboarding Questionnaire

Use this questionnaire during AI-assisted setup (or answer manually when filling `setup/profile.md` and `setup/my-voice.md`).

## 1. Vault & Note Integration
1. Where is your Obsidian vault (or Markdown notes folder) located on disk? (Leave blank or type `none` to default `Vault Root` to gitignored `user_files/` at the workspace root, which will store all personal `labs/`, `drafts/`, `methodologies/`, `cheatsheets/`, `blogs/`, and `reports/` cleanly outside Git.)
2. Which subfolder under `Vault Root` should hold **Labs** (default: `labs`) and staged **Drafts** (default: `drafts`, with `01_draft/`, `02_render-pdf/`, `methodologies/`, `cheatsheets/`, `skills/`)?
3. Which subfolder holds your **Methodologies** (default: `methodologies`, or e.g. `00 - METHODOLOGIES`) and **Cheat Sheets** (default: `cheatsheets`, or e.g. `01 - CHEAT SHEETS` / phase folders)?
4. Which link format should generated vault notes use: `obsidian` (`[[Note Name]]`) or `markdown` (`[Note Name]({path}.md)`)?

## 2. Learning Goals & Coaching Preferences
5. Which certification track(s) are you targeting right now? (`HTB CPTS`, `OSCP`, `CRTP`, `CRTO`, `HTB CWES`, `HTB CAPE`, or custom)
6. What should your default Lab Coach mode be? (`guided` recommended, `exam-prep`, or `pair`)
7. What OS/tooling do you primarily run in labs? (e.g., Kali Linux + Caido/Burp + NetExec + Ligolo-ng)

## 3. Blog, Delivery Paths, Sources & Commercial Pentest Report Branding
8. Do you publish walkthroughs to a blog (e.g., `standard-markdown`, `jekyll-chirpy`, `hugo`, `astro`)?
   - Share your optional **Blog Posts Folder**, **Blog Posts Subfolders** (`by-platform` | `flat` | custom), and **Blog Assets Folder** (leave blank to default to `<Vault Root>/blogs` and `<Vault Root>/blogs/assets`).
   - Share your optional **Reports Folder** (leave blank to default to `<Vault Root>/reports`), **Reports Organization** (`per-target-folder` | `by-platform` | `flat`), **Report Filename Pattern** (e.g., `<Target> - Findings Report.pdf`), and any secondary **Obsidian Write-ups / Reports Copy Folders** (or `none`). All external copies stay `stage-then-approve`.
   - If you have 3 to 6 existing posts on disk, share their folder path so the agent can extract your voice into `setup/my-voice.md` via [`workflows/04_writeup-assistant/references/style-extractor.md`](../workflows/04_writeup-assistant/references/style-extractor.md).
9. What branding and PDF defaults should appear on your Commercial Pentest Reports?
   - Assessor / Company Name & Short Acronym
   - Contact Name, Title & Email
   - Default Classification Label (e.g., `BUSINESS CONFIDENTIAL` or `TRAINING LAB REPORT`)
   - Default PDF Theme (`executive-modern` [default], `executive-dark`, `corporate-classic`, `minimal-print`, or custom in `setup/report-themes/`)
   - Default Page Size (`letter` [default] or `a4`)
   - Default Deliverable Mode (`paired`, `walkthrough-only`, or `standalone-report`)
   - Optional Brand Logo path & Primary/Accent Color hex overrides (e.g., `#0f172a` / `#4f46e5`)
10. *(Optional)* Do you want to add personal trusted security domains or extra exclusions to gitignored `setup/custom-sources.md` (copied from `setup/custom-sources.example.md`, auto-merged on top of [`_shared/reputable-sources.md`](../_shared/reputable-sources.md)), or install optional PDF enhancements (`pip install -r requirements-optional.txt`) for Edge/Chrome 2-pass TOC page numbers and 4-column visual QA contact sheets?

## 4. Optional External Skills
11. Do you already have `Claude-BugHunter` or `skills.sh` pentest skills installed? If not, would you like to configure them later via [`workflows/05_skill-finder/CONTEXT.md`](../workflows/05_skill-finder/CONTEXT.md)?

## Output Contract
Once answered:
- Write answers into gitignored `setup/profile.md` (copied from `setup/profile.example.md`). If the user left `Vault Root` blank or entered `none`, set `Vault Root` to `user_files` (gitignored workspace default).
- Write writing voice into gitignored `setup/my-voice.md` (copied from `setup/my-voice.example.md` or extracted from the user's sample posts).
- *(Optional)* Copy `setup/custom-sources.example.md` -> `setup/custom-sources.md` and `setup/installed-skills.example.md` -> `setup/installed-skills.md` if customizing domains or external skills.
- Run `python -I _tools/links.py` to confirm workspace integrity.
