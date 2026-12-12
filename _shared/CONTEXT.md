# _shared — Factory Reference Catalog (L3)

Stable rules, schemas, and catalogs shared across all workflows. Load **only** the specific file(s) named in the active workflow's `CONTEXT.md` under `## Inputs`.

| File | Purpose | Loaded by |
|---|---|---|
| [guardrails-and-scope.md](guardrails-and-scope.md) | Authorized-lab educational boundary & frontier-model safety framing | All workflows |
| [mentor-persona.md](mentor-persona.md) | Guided / Exam-Prep / Pair coaching modes & anti-crutch protocols | `01_lab-coach` |
| [cert-tracks.md](cert-tracks.md) | Certification domain maps (HTB CPTS, OSCP, CRTP, CRTO, CWES, CAPE) | `01_lab-coach`, `02_methodology-builder` |
| [methodology-standard.md](methodology-standard.md) | Checklist methodology schema (`Goal`, `Prerequisites`, `Resources`, `Tools`, `IF -> THEN`) | `02_methodology-builder`, `01_lab-coach` |
| [cheatsheet-standard.md](cheatsheet-standard.md) | Exam-fast cheat sheet format (Quick Ref, `<PLACEHOLDERS>`, flags, signals, OPSEC) | `03_cheatsheet-builder`, `01_lab-coach` |
| [writeup-standard.md](writeup-standard.md) | Blog Walkthrough + TCM/CPTS Commercial Pentest Report schema & evidence hygiene | `04_writeup-assistant` |
| [skill-routing.md](skill-routing.md) | Optional external skill bridge (`Claude-BugHunter`, `skills.sh`) & scope boundaries | `01_lab-coach`, `05_skill-finder` |
| [reference-catalogs/CONTEXT.md](reference-catalogs/CONTEXT.md) | Distilled source catalogs (`claude-bughunter`, `cpts-workflow`, `pentest-skills`) | `05_skill-finder` (on demand) |
