# ai-cyber-mentor

An ICM (Interpretable Context Methodology) cybersecurity mentorship workspace for learning Penetration Testing and Red Teaming in authorized lab environments, evolving personal Obsidian playbooks, and producing commercial-grade reports.

## Where things live

| Folder | What it holds |
|---|---|
| `workflows/` | Five independent capability contracts (`01`–`05`); all drafts and lab records write under `<Vault Root>` (default: gitignored `user_files/`), and `04_writeup-assistant` splits into `01_draft` and `02_render-pdf` |
| `_shared/` | Stable factory rules: scope/guardrails, mentor modes, formatting standards, anti-slop guide, reputable sources, cert tracks, and skill routing |
| `_templates/` | Copyable stamps for new labs, capabilities, methodologies, cheat sheets, write-ups, and PDF CSS themes |
| `_tools/` | Optional zero-dependency Python 3 scripts (`links.py`, `index.py`, `check_writing.py`, `render_report.py`) |
| `setup/` | Onboarding guide, questionnaire, example configs, and local gitignored `profile.md`, `my-voice.md`, `custom-sources.md`, `installed-skills.md`, and `report-themes/` |
| `user_files/` | Default gitignored `<Vault Root>` when no external vault is configured (holds `labs/`, `drafts/`, `methodologies/`, `cheatsheets/`, `blogs/`, `reports/` cleanly outside Git) |

## Route by task

| If you are... | Go to | Then stop at |
|---|---|---|
| setting up for a new user or vault | [setup/README.md](setup/README.md) & [setup/questionnaire.md](setup/questionnaire.md) | `setup/profile.md` & `setup/my-voice.md` verified |
| starting or working through a lab | [01_lab-coach](workflows/01_lab-coach/CONTEXT.md) | coaching checkpoint or `debrief.md` review |
| creating or updating a methodology note | [02_methodology-builder](workflows/02_methodology-builder/CONTEXT.md) | staged draft approved before vault write |
| creating or updating a cheat sheet | [03_cheatsheet-builder](workflows/03_cheatsheet-builder/CONTEXT.md) | staged draft approved before vault write |
| writing a blog walkthrough + pentest report | [04_writeup-assistant](workflows/04_writeup-assistant/CONTEXT.md) | Stage 1 draft check -> Stage 2 PDF visual check |
| styling or rendering a PDF report | [02_render-pdf](workflows/04_writeup-assistant/02_render-pdf/CONTEXT.md) | rendered HTML/PDF visual check |
| finding & auditing external pentest skills | [05_skill-finder](workflows/05_skill-finder/CONTEXT.md) | mandatory security audit gate before install |
| adding a new capability to this workspace | [workflows/CONTEXT.md](workflows/CONTEXT.md) | new contract passes `python -I _tools/links.py` |
| checking workspace architecture or status | [CONTEXT.md](CONTEXT.md) | report status from files on disk |

## Core rules

1. **Authorized education only:** Always respect [_shared/guardrails-and-scope.md](_shared/guardrails-and-scope.md). Never execute exploits against targets for the learner.
2. **Stage before writing:** Never edit a user's external Obsidian vault, blog/report folders, or install external skills without passing the workflow's human approval check first.
3. **Load only what the step needs:** Read this file, the target workflow's `CONTEXT.md`, and its listed inputs; never slurp the whole workspace.
