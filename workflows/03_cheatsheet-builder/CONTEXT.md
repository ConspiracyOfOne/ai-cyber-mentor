# 03_cheatsheet-builder - build and evolve exam-fast cheat sheets

One job: create new cheat sheets or refine existing ones from a topic, lab debrief, or write-up using the exam-fast cheat sheet standard—staged for approval before writing to the user's Obsidian vault.

## Inputs
- Working (this run): user topic, tool/technique notes, external write-up, or `labs/<lab-slug>/debrief.md`
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Existing vault note (when modifying): target file inside the Cheat Sheets folder configured in `setup/profile.md`
- Reference (every run): `../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../_shared/cheatsheet-standard.md`
- Reference (every run): `references/placeholder-conventions.md`
- Template (when creating new): `../../_templates/cheatsheet.md`

Do NOT load: `04_writeup-assistant/` references, `05_skill-finder/` catalogs, or unrelated vault files.

## Process
1. **Determine Mode (Create vs. Modify):** Check `setup/profile.md` for the cheat sheets destination folder and `link_style`. If updating an existing cheat sheet, read it completely first.
2. **Draft or Enrich:** Apply `_shared/cheatsheet-standard.md` and `references/placeholder-conventions.md`:
   - Include YAML frontmatter with `type: cheatsheet`, `category`, `methodology` backlink, `tags`, and `updated`.
   - Write `# Overview` (concept, When to Use, Prerequisites), `# Quick Reference` (top 3–5 one-liners table), `# Cheat Sheet` grouped logically (`Passive`/`Active` or `Linux`/`Windows`), and `# Troubleshooting & OPSEC` where helpful.
   - Parameterize every command with `<UPPER_SNAKE_PLACEHOLDERS>`, explain non-obvious flags, and state the expected signal/output.
3. **Stage Output:** Save the complete draft to `output/<cheatsheet-slug>.md` with a brief summary of additions and any parent methodology file that should link to it under `**Resources**`.
4. **Apply After Approval:** Only after the learner approves at the Check gate, write the staged file into the configured Obsidian vault path.

## Outputs
- `output/<cheatsheet-slug>.md` (staged cheat sheet draft)
- Approved file synced to `<vault_root>/<cheatsheet_folder>/<Cheat Sheet Name>.md` (only after check passes)

## Check
The learner reviews the staged draft in `output/` to verify command accuracy, placeholder clarity, vault destination folder, and parent methodology backlink before writing to the vault.
