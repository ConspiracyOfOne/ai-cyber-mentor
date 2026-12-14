# ai-cyber-mentor - Workspace Context (L1)

This workspace uses an **Umbrella ICM (Interpretable Context Methodology)** architecture combining three primitives:

1. **Independent Workflows (`workflows/`):** Five modular capabilities that share one factory (`_shared/`) and run independently or in sequence from a lab debrief. All staged drafts live under `<Vault Root>/<Drafts Folder>/` (`01_draft/`, `02_render-pdf/`, `methodologies/`, `cheatsheets/`, `skills/`), leaving `workflows/` clean.
2. **User Workspace & Lab Record Library (`<Vault Root>`, default `user_files/`):** When `Vault Root` is blank in `setup/profile.md`, all personal artifacts (`labs/`, `drafts/`, `methodologies/`, `cheatsheets/`, `blogs/`, `reports/`) default to gitignored `user_files/` at the workspace root. One stamped folder per lab (`_templates/lab-record/`) tracks state via `CONTEXT.md` frontmatter (`status: active | debriefed | archived`). Rebuild `<labs_dir>/_index.md` with `python -I _tools/index.py <labs_dir>`.
3. **Personal Playbook Factory (`_shared/` + `setup/`):** Stable standards live in `_shared/`; personal paths, branding, voice, custom research sources, installed skill records, and custom themes live in gitignored `setup/profile.md`, `setup/my-voice.md`, `setup/custom-sources.md`, `setup/installed-skills.md`, and `setup/report-themes/`.

## Typical Learning Loop

```text
<Vault Root>/labs/<slug>/ (01_lab-coach)
   ├──> debrief.md proposes TTPs   ──> 02_methodology-builder ──> [Draft + Approve] ──> Vault Methodologies
   ├──> debrief.md proposes cmds   ──> 03_cheatsheet-builder  ──> [Draft + Approve] ──> Vault Cheat Sheets
   └──> notes + artifacts/         ──> 04_writeup-assistant (drafts/01_draft -> drafts/02_render-pdf)
                                                              ──> Walkthrough + Styled PDF Report
```

Any workflow (`02`, `03`, `04`, `05`) can also be invoked standalone from a topic, study note, or external write-up without a lab record.

## Dual-Zone Linking Invariant

- **Inside the ICM engine** (`AGENTS.md`, `CONTEXT.md`, `workflows/`, `_shared/`, `setup/`): use standard relative Markdown links (`[label]({path}.md)`) so `python -I _tools/links.py` validates every link and contract input.
- **Inside generated Obsidian vault notes** (methodologies and cheat sheets): use Obsidian wikilinks (`[[Note Name]]`) and YAML frontmatter as configured in `setup/profile.md` (toggle `link_style: markdown` for non-Obsidian users).

## Model & Tooling Portability

- Entry pointers: `AGENTS.md` (Codex CLI, OpenCode, Antigravity), `CLAUDE.md` (Claude Code), `GEMINI.md` (Gemini CLI), `.github/copilot-instructions.md` (GitHub Copilot).
- Scripts in `_tools/` run on Python 3 standard library only by default and remain optional; `_tools/render_report.py` progressively enables 2-3 pass TOC numbering (`pypdf`) and 4-column visual QA contact sheets (`pymupdf` + `pillow`) when those optional packages are installed (run without `-I` so user site-packages load).

## Quick Health Checks

- Verify links and contract inputs: `python -I _tools/links.py`
- Audit writing for AI slop, evidence hygiene & source domains: `python -I _tools/check_writing.py <file.md> [--mode walkthrough|report|reference] [--strict] [--target-ip <IP>]`
- Run workspace test suite: `python -I -m unittest discover -s tests -v`
- List built-in and custom PDF themes: `python _tools/render_report.py --list-themes`
- Rebuild lab index: `python -I _tools/index.py <labs_dir>` (e.g., `user_files/labs`)
- See workflow contracts & extension recipe: [workflows/CONTEXT.md](workflows/CONTEXT.md)
- See shared factory catalog: [_shared/CONTEXT.md](_shared/CONTEXT.md)
