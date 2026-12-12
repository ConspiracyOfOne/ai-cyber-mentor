# _shared - Factory Reference Catalog (L3)

Stable rules, schemas, and catalogs shared across all workflows. Load **only** the specific file(s) named in the active workflow's `CONTEXT.md` under `## Inputs`.

| File | Purpose | Loaded by |
|---|---|---|
| [guardrails-and-scope.md](guardrails-and-scope.md) | Authorized-lab educational boundary & frontier-model safety framing | All workflows |
| [mentor-persona.md](mentor-persona.md) | Guided / Exam-Prep / Pair coaching modes & anti-crutch protocols | `01_lab-coach` |
| [cert-tracks.md](cert-tracks.md) | Certification domain maps (HTB CPTS, OSCP, CRTP, CRTO, CWES, CAPE) | `01_lab-coach`, `02_methodology-builder` |
| [methodology-standard.md](methodology-standard.md) | Checklist methodology schema (`Goal`, `Prerequisites`, `Resources`, `Tools`, `IF -> THEN`) | `02_methodology-builder` |
| [cheatsheet-standard.md](cheatsheet-standard.md) | Exam-fast cheat sheet format (Quick Ref, `<PLACEHOLDERS>`, flags, signals, OPSEC) | `03_cheatsheet-builder` |
| [writeup-standard.md](writeup-standard.md) | Blog Walkthrough (Command Breakdowns, online research) + TCM/CPTS Commercial Pentest Report schema & evidence hygiene | `04_writeup-assistant` (`01_draft`, `02_render-pdf`) |
| [anti-slop-guide.md](anti-slop-guide.md) | Dual-register anti-AI writing rules (Humanizer/Stop-Slop/Avoid-AI-Writing + ASD-STE100) & 2-pass rubric | `04_writeup-assistant/01_draft`, `02_methodology-builder`, `03_cheatsheet-builder` |
| [reputable-sources.md](reputable-sources.md) | Tier 1 / Tier 2 curated security research source registry & blocklist (auto-merged with optional gitignored `setup/custom-sources.md`) | `04_writeup-assistant/01_draft` (walkthrough phase, reusable) |
| [skill-routing.md](skill-routing.md) | Optional external skill bridge (`Claude-BugHunter`, `skills.sh`) & scope boundaries (paired with optional gitignored `setup/installed-skills.md`) | `01_lab-coach`, `05_skill-finder` |
| [reference-catalogs/CONTEXT.md](reference-catalogs/CONTEXT.md) | Distilled source catalogs (`pentest-skills`, `claude-bughunter`, optional `cpts-bughunter-study-workflow`) | `05_skill-finder` (`pentest-skills`, `claude-bughunter`; study workflow on demand) |
