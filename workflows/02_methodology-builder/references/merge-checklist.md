# Methodology Merge & Cross-Link Checklist

Follow these rules whenever modifying an existing Obsidian methodology note:

1. **Zero Silent Deletions:** Never remove existing checklist items, custom embeds (`![[...excalidraw]]`), or personal callouts unless the learner explicitly asks to prune or deduplicate them.
2. **Insert in Execution Order:** Place new techniques under the natural phase (`Information Gathering`, `Vulnerability Assessment`, `Exploitation`, `Post-Exploitation`, `Privilege Escalation`, `Lateral Movement`, `Persistence`) rather than appending everything at the bottom.
3. **Normalize Lightly, Respect Style:** Keep the learner's exact heading hierarchy and `- [ ]` task syntax; standardize inconsistent bolding (`**Goal**:`, `**Prerequisites**:`, `**Resources**:`, `**Tools**:`) only in touched sections or when requested.
4. **Verify Cheat Sheet Links:**
   - When `link_style: obsidian`, format links as `[[Note Name]]` (or `[[Folder/Note Name#Heading|Alias]]` when referencing a specific section).
   - When `link_style: markdown`, format links as relative paths `[Note Name]({../path/to/note}.md)`.
   - Check whether linked cheat sheets exist in the configured vault; list missing ones under **Suggested Follow-Up for `03_cheatsheet-builder`**.
5. **Verify Register B & Lint Before Approval:** Confirm new/edited checklist steps follow **Register B (ASD-STE100)** from `../../../_shared/anti-slop-guide.md` (<=20-word imperative steps, zero em-dashes or AI filler) and pass `python -I _tools/check_writing.py workflows/02_methodology-builder/output/<methodology-slug>.md --mode reference`.
6. **Present a Clean Diff Summary:** Before asking for vault write approval, list:
   - Sections added / modified
   - New `IF -> THEN` rules added
   - New or missing cheat sheet links
   - Linter status (`PASS` / any warnings reviewed)
