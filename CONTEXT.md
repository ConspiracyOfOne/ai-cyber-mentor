# ai-cyber-mentor — Workspace Context (L1)

This workspace uses an **Umbrella ICM (Interpretable Context Methodology)** architecture combining three primitives:

1. **Independent Workflows (`workflows/`):** Five modular capabilities that share one factory (`_shared/`) and run independently or in sequence from a lab debrief.
2. **Lab Record Library (`labs/`):** One stamped folder per lab (`_templates/lab-record/`), tracking state on disk via `CONTEXT.md` frontmatter (`status: active | debriefed | archived`). Rebuild `labs/_index.md` with `python -I _tools/index.py labs`.
3. **Personal Playbook Factory (`_shared/` + `setup/`):** Stable standards live in `_shared/`; personal paths, branding, and voice live in gitignored `setup/profile.md` and `setup/my-voice.md`.

## Typical Learning Loop

```text
labs/<slug>/ (01_lab-coach)
   ├──▶ debrief.md proposes TTPs   ──▶ 02_methodology-builder ──▶ [Approve] ──▶ Obsidian Vault
   ├──▶ debrief.md proposes cmds   ──▶ 03_cheatsheet-builder  ──▶ [Approve] ──▶ Obsidian Vault
   └──▶ notes + artifacts/         ──▶ 04_writeup-assistant (01_draft -> 02_render-pdf)
                                                              ──▶ Walkthrough + Styled PDF Report
```

Any workflow (`02`, `03`, `04`, `05`) can also be invoked standalone from a topic, study note, or external write-up without a lab record.

## Dual-Zone Linking Invariant

- **Inside the ICM engine** (`AGENTS.md`, `CONTEXT.md`, `workflows/`, `_shared/`, `setup/`): use standard relative Markdown links (`[label]({path}.md)`) so `python -I _tools/links.py` validates every link and contract input.
- **Inside generated Obsidian vault notes** (methodologies and cheat sheets): use Obsidian wikilinks (`[[Note Name]]`) and YAML frontmatter as configured in `setup/profile.md` (toggle `link_style: markdown` for non-Obsidian users).

## Model & Tooling Portability

- Entry pointers: `AGENTS.md` (Codex CLI, OpenCode, Antigravity), `CLAUDE.md` (Claude Code), `GEMINI.md` (Gemini CLI), `.github/copilot-instructions.md` (GitHub Copilot).
- Scripts in `_tools/` use Python 3 standard library only and remain optional; every workflow can be followed manually in pure Markdown.

## Quick Health Checks

- Verify links and contract inputs: `python -I _tools/links.py`
- Rebuild lab index: `python -I _tools/index.py labs`
- See workflow contracts & extension recipe: [workflows/CONTEXT.md](workflows/CONTEXT.md)
- See shared factory catalog: [_shared/CONTEXT.md](_shared/CONTEXT.md)
