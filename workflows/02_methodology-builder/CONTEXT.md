# 02_methodology-builder - build and evolve methodology notes

One job: create new checklist-driven methodology notes or cleanly update existing ones from a topic, lab debrief, or external write-up, staged for approval before writing to the user's Obsidian vault.

## Inputs
- Working (this run): user topic, external write-up, or `<vault_root>/<labs_folder>/<lab-slug>/debrief.md`
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Existing vault note (when modifying): target file inside the Methodologies folder configured in `setup/profile.md`
- Reference (every run): `../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../_shared/methodology-standard.md`
- Reference (every run): `../../_shared/anti-slop-guide.md`
- Reference (every run): `../../_shared/cert-tracks.md`
- Reference (every run): `references/merge-checklist.md`
- Template (when creating new): `../../_templates/methodology.md`

Do NOT load: raw lab logs in `artifacts/`, `04_writeup-assistant/` references, or `05_skill-finder/` catalogs.

## Process
1. **Determine Mode (Create vs. Modify):** Check `setup/profile.md` for the Methodologies folder and `link_style` (`obsidian` or `markdown`). If modifying an existing methodology, read the current note in full first.
2. **Draft or Merge:** Apply `_shared/methodology-standard.md`, **Register B (ASD-STE100 Technical Precision)** from `_shared/anti-slop-guide.md` (short imperative steps <=20 words, zero em-dashes, zero AI clichés), and `references/merge-checklist.md`:
   - Organize by `# Phase` -> `## Technique` with bold `**Goal**:`, `**Prerequisites**:`, `**Resources**:`, checklist steps, optional `IF -> THEN` triggers, and `**Tools**:`.
   - Keep full CLI syntax out of the methodology and link to matching cheat sheet notes under `**Resources**`.
   - If a technique needs a new cheat sheet that does not exist yet, flag it explicitly at the bottom of the staging summary.
3. **Stage & Lint Output:** Resolve `<drafts_dir>` as `<vault_root>/<drafts_folder>/methodologies/` from `setup/profile.md` (defaulting `<vault_root>` to `user_files/` and `<drafts_folder>` to `drafts`). Save the complete new/updated Markdown file in `<drafts_dir>/<methodology-slug>.md`, run `python -I _tools/check_writing.py <drafts_dir>/<methodology-slug>.md --mode reference` (add `--strict` to escalate warnings), fix any defects, and present a concise summary of changes (what was added, merged, or linked).
4. **Apply After Approval:** Only after the learner approves at the Check gate, write the staged file into the configured Obsidian vault path (preserving the exact filename).

## Outputs
- `<vault_root>/<drafts_folder>/methodologies/<methodology-slug>.md` (staged draft ready for review)
- Approved file synced to `<vault_root>/<methodologies_folder>/<Methodology Name>.md` (only after check passes)

## Check
The learner reviews the staged draft (and diff summary if modifying an existing note) in `<vault_root>/<drafts_folder>/methodologies/` and confirms accuracy, link targets, and vault destination before any write to the final methodology folder occurs.
