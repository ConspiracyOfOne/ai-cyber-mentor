# Onboarding Questionnaire

Use this questionnaire during AI-assisted setup (or answer manually when filling `setup/profile.md` and `setup/my-voice.md`).

## 1. Vault & Note Integration
1. Where is your Obsidian vault (or Markdown notes folder) located on disk? (Or type `none` to stage everything locally in `workflows/*/output/`.)
2. Which subfolder holds your **Methodologies** (e.g., `00 - METHODOLOGIES`)?
3. Which subfolder(s) hold your **Cheat Sheets** (e.g., `02 - INFORMATION GATHERING`, `Cheat Sheets/`, or categorized by pentest phase)?
4. Which link format should generated vault notes use: `obsidian` (`[[Note Name]]`) or `markdown` (`[Note Name]({path}.md)`)?

## 2. Learning Goals & Coaching Preferences
5. Which certification track(s) are you targeting right now? (`HTB CPTS`, `OSCP`, `CRTP`, `CRTO`, `HTB CWES`, `HTB CAPE`, or custom)
6. What should your default Lab Coach mode be? (`guided` recommended, `exam-prep`, or `pair`)
7. What OS/tooling do you primarily run in labs? (e.g., Kali Linux + Caido/Burp + NetExec + Ligolo-ng)

## 3. Blog & Commercial Pentest Report Branding
8. Do you publish walkthroughs to a blog (e.g., Jekyll Chirpy, Hugo, Astro, Medium, or local Markdown)? If you have 2–3 existing posts on disk, share their folder path so the agent can extract your voice into `setup/my-voice.md`.
9. What branding should appear on your Commercial Pentest Reports?
   - Assessor / Company Name & Short Acronym
   - Contact Name, Title & Email
   - Default Classification Label (e.g., `BUSINESS CONFIDENTIAL` or `TRAINING LAB REPORT`)
   - Default PDF Theme (`corporate-classic`, `executive-modern`, `minimal-print`, or custom)
   - Optional Brand Logo path & Accent Color hex code

## 4. Optional External Skills
10. Do you already have `Claude-BugHunter` or `skills.sh` pentest skills installed? If not, would you like to configure them later via `workflows/05_skill-finder/CONTEXT.md`?

## Output Contract
Once answered:
- Write answers into gitignored `setup/profile.md` (copied from `setup/profile.example.md`).
- Write writing voice into gitignored `setup/my-voice.md` (copied from `setup/my-voice.example.md` or extracted from user's sample posts).
- Run `python -I _tools/links.py` to confirm workspace integrity.
