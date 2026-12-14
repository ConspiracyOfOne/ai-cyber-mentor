# 03_cheatsheet-builder - build and evolve exam-fast cheat sheets

One job: create new cheat sheets or refine existing ones from a topic, lab debrief, or write-up using the exam-fast cheat sheet standard, staged for approval before writing to the user's Obsidian vault.

## Inputs
- Working (this run): user topic, tool/technique notes, external write-up, or `<vault_root>/<labs_folder>/<lab-slug>/debrief.md`
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Existing vault note (when modifying): target file inside the Cheat Sheets folder configured in `setup/profile.md`
- Reference (every run): `../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../_shared/cheatsheet-standard.md`
- Reference (every run): `../../_shared/anti-slop-guide.md`
- Reference (every run): `references/placeholder-conventions.md`
- Template (when creating new): `../../_templates/cheatsheet.md`

Do NOT load: `04_writeup-assistant/` references, `05_skill-finder/` catalogs, or unrelated vault files.

## Process
1. **Determine Mode (Create vs. Modify):** Check `setup/profile.md` for `Cheat Sheets Base Folder` and `link_style`. If the user organizes cheat sheets across phase folders (e.g., `02 - INFORMATION GATHERING`, `03 - EXPLOITATION`), select the matching phase folder for the topic and confirm it at the Check gate. If updating an existing cheat sheet, read it completely first.
2. **Draft or Enrich:** Apply `_shared/cheatsheet-standard.md`, **Register B (ASD-STE100 Technical Precision)** from `_shared/anti-slop-guide.md` (short imperative steps, consistent terms, zero em-dashes or AI filler), and `references/placeholder-conventions.md`:
   - Include YAML frontmatter with `type: cheatsheet`, `category`, `methodology` backlink, `tags`, and `updated`.
   - Write `# Overview` (concept, When to Use, Prerequisites), `# Quick Reference` (top 3-5 one-liners table), `# Cheat Sheet` grouped logically (`Passive`/`Active` or `Linux`/`Windows`), and `# Troubleshooting & OPSEC` where helpful.
   - Parameterize every command with `<UPPER_SNAKE_PLACEHOLDERS>`, explain non-obvious flags, and state the expected signal/output.
3. **Stage & Lint Output:** Resolve `<drafts_dir>` as `<vault_root>/<drafts_folder>/cheatsheets/` from `setup/profile.md` (defaulting `<vault_root>` to `user_files/` and `<drafts_folder>` to `drafts`). Save the complete draft to `<drafts_dir>/<cheatsheet-slug>.md`, run `python -I _tools/check_writing.py <drafts_dir>/<cheatsheet-slug>.md --mode reference` (add `--strict` to escalate warnings), fix any defects, and present a brief summary of additions and any parent methodology file that should link to it under `**Resources**`.
4. **Apply After Approval:** Only after the learner approves at the Check gate, write the staged file into the configured Obsidian vault path.

## Outputs
- `<vault_root>/<drafts_folder>/cheatsheets/<cheatsheet-slug>.md` (staged cheat sheet draft)
- Approved file synced to `<vault_root>/<cheatsheet_or_phase_folder>/<Cheat Sheet Name>.md` (only after check passes)

## Check
The learner reviews the staged draft in `<vault_root>/<drafts_folder>/cheatsheets/` to verify command accuracy, placeholder clarity, vault destination folder, and parent methodology backlink before writing to the final cheat sheet folder.
