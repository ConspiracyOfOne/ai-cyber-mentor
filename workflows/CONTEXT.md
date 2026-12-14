# Workflows - Modular Capabilities Catalog

Each numbered folder below is an independent ICM capability sharing the `_shared/` factory.

| Workflow | One Job | Primary Outputs |
|---|---|---|
| [01_lab-coach](01_lab-coach/CONTEXT.md) | Guide authorized lab work (Guided / Exam-Prep / Pair) and produce a structured post-lab debrief | `<vault_root>/<labs_folder>/<slug>/notes.md`, `debrief.md` |
| [02_methodology-builder](02_methodology-builder/CONTEXT.md) | Create or update checklist-driven methodology notes (Register B anti-slop lint + safe vault sync) | Staged & linted methodology `.md` + diff -> approved vault note |
| [03_cheatsheet-builder](03_cheatsheet-builder/CONTEXT.md) | Create or update exam-fast cheat sheets (Register B anti-slop lint + safe vault sync) | Staged & linted cheat sheet `.md` + diff -> approved vault note |
| [04_writeup-assistant](04_writeup-assistant/CONTEXT.md) | Convert lab notes/artifacts into an anti-slop Blog Walkthrough + Commercial Pentest Report + Styled PDF | `walkthrough.md`, `pentest-report.md`, `.html`, `.pdf`, `qa/<stem>-contact-sheet.png` |
| [05_skill-finder](05_skill-finder/CONTEXT.md) | Discover, security-audit, install, and register external pentest agent skills | Audit report -> installed skill + gitignored `setup/installed-skills.md` row |

## How to Add a New Capability

Adding a 6th (or Nth) capability takes four steps:
1. Copy `_templates/capability/` to `workflows/NN_<kebab-name>/` (next available number, e.g., `06_exam-grader/`).
2. Edit `workflows/NN_<kebab-name>/CONTEXT.md` to declare its exact Inputs, Process, Outputs, and Check gate (stay under ~8,000 tokens total context).
3. Add one routing row to [AGENTS.md](../AGENTS.md) and one row to the table above.
4. Run `python -I _tools/links.py` to confirm every link and contract input resolves cleanly.
