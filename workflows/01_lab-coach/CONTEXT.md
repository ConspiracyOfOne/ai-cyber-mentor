# 01_lab-coach - guide authorized labs and debrief

One job: coach the learner through an authorized penetration testing or red-team lab using their chosen coaching mode, then synthesize a post-lab debrief with concrete Methodology and Cheat Sheet evolution proposals.

## Inputs
- Working (active lab): `labs/<lab-slug>/CONTEXT.md`, `labs/<lab-slug>/notes.md`, `labs/<lab-slug>/artifacts/`
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Local skills overlay (optional): `setup/installed-skills.md`
- Reference (every run): `../../_shared/guardrails-and-scope.md`
- Reference (every run): `../../_shared/mentor-persona.md`
- Reference (every run): `../../_shared/cert-tracks.md`
- Reference (every run): `../../_shared/skill-routing.md`
- Reference (every run): `references/artifact-triage.md`
- Reference (every run): `references/debrief-and-handoff.md`

Do NOT load: other labs in `labs/`, `04_writeup-assistant/` references, `05_skill-finder/` references, or `_shared/reference-catalogs/` unless routing to a specific optional skill.

## Process
1. **Start or Resume Lab Record:** If `labs/<lab-slug>/` does not exist yet, stamp it from `_templates/lab-record/`, populate `CONTEXT.md` (target name, platform, cert track, coaching mode from `setup/profile.md` or user override, `status: active`), and optionally run `python -I _tools/index.py labs`.
2. **Analyze Learner Artifacts:** When the learner provides command output, logs, screenshots, or errors (pasted or placed in `labs/<lab-slug>/artifacts/`), apply `references/artifact-triage.md` to extract high-signal clues, service versions, auth boundaries, and anomalies.
3. **Coach According to Mode:** Follow `_shared/mentor-persona.md` strictly for the lab's active mode (`guided`, `exam-prep`, or `pair`). Explain *why* a next step is ranked highest and describe the expected output signal; break down commands and tool flags whenever the active mode permits providing a command (on request in `guided`, L3-only in `exam-prep`, proactively in `pair`). Never execute exploits against the lab target on the learner's behalf.
4. **Update Working Notes:** Append confirmed discoveries, key commands, and verified hypotheses into `labs/<lab-slug>/notes.md` (or summarize cleanly for the learner to paste).
5. **Post-Lab Debrief (When Lab Completes):** Once the lab objective is reached, follow `references/debrief-and-handoff.md` to write `labs/<lab-slug>/debrief.md`, set `status: debriefed` in `labs/<lab-slug>/CONTEXT.md`, and run `python -I _tools/index.py labs`.

## Outputs
- `labs/<lab-slug>/notes.md` (running attack timeline, hypotheses, findings)
- `labs/<lab-slug>/debrief.md` (command review, coaching feedback, `IF -> THEN` rules, proposed updates for `02_methodology-builder` and `03_cheatsheet-builder`)

## Check
The learner reviews `labs/<lab-slug>/debrief.md` and explicitly selects which proposed Methodology updates (`02_methodology-builder`), Cheat Sheet updates (`03_cheatsheet-builder`), or Write-up/Report drafts (`04_writeup-assistant`) to execute next.
