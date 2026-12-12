# Methodology Note Standard

Modeled faithfully on the learner's proven checklist-driven methodology format (e.g., `Active Directory Pentesting.md`), with light standardization so notes stay consistent, scannable during timed exams, and automatically linked to cheat sheets.

## Structure & Sections

1. **Optional YAML Frontmatter** (recommended for Obsidian Dataview & search):
   ```yaml
   ---
   type: methodology
   domain: <e.g., Active Directory | Web Application | Linux Privesc | Internal Network>
   tags:
     - Methodology
     - <CertTrack>
     - <Domain>
   updated: YYYY-MM-DD
   ---
   ```
2. **Optional Visual Mindmap Embed** (Obsidian mode only, if one exists):
   `![[<Domain>_Mindmap.excalidraw|800]]`
3. **Top-Level Phases (`# Phase Name` followed by `---`)**
   Examples: `# Information Gathering`, `# Vulnerability Assessment`, `# Exploitation`, `# Post-Exploitation`, `# Privilege Escalation`, `# Lateral Movement`.
4. **Technique / Sub-Phase Blocks (`## Technique Name`)**
   Every `##` block follows this consistent order:
   - **`**Goal**:`** One concise sentence stating the concrete objective.
   - **`- [ ] **Prerequisites**:`** Required access, info, or prior phase output (indented `- [ ]` sub-items).
   - **`- [ ] **Resources**:`** Links to matching Cheat Sheet notes (use `[[Cheat Sheet Name]]` in Obsidian mode, or `[Cheat Sheet Name]({relative/path}.md)` in Markdown mode).
   - **Actionable Checklist Steps (`- [ ] ...`):** Ordered, concrete checks, decision branches, and **what signals to look for** (ports, permissions, headers, error patterns).
   - **Optional Triage Cues (`- [ ] **IF -> THEN Triggers**:`):** Compact rules harvested from lab debriefs (e.g., `- [ ] **IF** SMB signing is disabled and multiple hosts exist **THEN** check NTLM relay targets`).
   - **`- [ ] **Tools**:`** Categorized by OS (`Linux` / `Windows`) when relevant, or a clean flat checklist of preferred tools.

## Editing & Consistency Rules
- **Keep methodologies strategic, not command-heavy:** Full copy-paste commands belong in the linked **Cheat Sheet** note under `**Resources**`, not duplicated inline here (ICM "one home per fact").
- **Consistent Labels:** Always bold `**Goal**:`, `**Prerequisites**:`, `**Resources**:`, and `**Tools**:`; use `- [ ]` consistently (avoid mixing `* [ ]` and `- [ ]`).
- **Auto-Link Discipline:** When modifying a methodology after a lab, verify whether each new technique has a corresponding cheat sheet. If it exists, link it under `**Resources**`; if not, add a `- [ ] TODO: Create [[<Topic>]] cheat sheet` proposal in the handoff note.
- **Anti-Slop & ASD-STE100 Precision:** Follow **Register B** of [`anti-slop-guide.md`](anti-slop-guide.md) (short imperative checklist steps <=20 words, consistent terminology, zero em-dashes or AI filler) and run `python -I _tools/check_writing.py <staged-note.md> --mode reference` before requesting vault write approval.
- **Preserve User Content:** When modifying an existing methodology note, merge cleanly and never silently delete user-authored checklists, custom embeds, or domain notes.
