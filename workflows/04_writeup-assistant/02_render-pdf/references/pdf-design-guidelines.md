# Modern Commercial Pentest Report PDF Design Guidelines

Design and print-engineering reference for `02_render-pdf` and custom report themes. Synthesizes Matthew Butterick's *Practical Typography* and tier-one offensive security reporting practices (SysReptor, Bishop Fox, NetSPI, TCM Security).

---

## 1. Visual Hierarchy & Dual-Audience Layout

A commercial pentest report serves two distinct readers in one document:
- **Executives (Cover, TOC, Executive Summary, Vulnerability Summary):** Need immediate risk posture, finding counts, business impact, and top remediation priorities within 60 seconds.
- **Engineers (Scope, Technical Findings, Evidence, Remediation):** Need exact hosts/URLs/parameters, reproducible steps, clear test boundaries, and concrete hardening instructions.

### Structural Anatomy
1. **Cover Page (Full-Bleed or Clean Editorial):** Zero page chrome (suppress headers/footers via `@page :first` or `@page cover`), high visual contrast, clear title hierarchy, client/assessor metadata grid, and unmistakable classification banner.
2. **Standalone Table of Contents:** Dedicated page (`break-after: page`), indented hierarchy (H1/H2/H3), dotted leaders, and right-aligned tabular page numbers (`font-variant-numeric: tabular-nums`).
3. **Executive Summary:** Pair concise narrative prose (left ~62%) with an executive sidebar (right ~38%) highlighting total findings, severity breakdown pills, and auto-extracted top remediation actions (implemented in `executive-dark`).
4. **Vulnerability Summary & Report Card:** Visual 5-tier KPI bar plus a clean summary table mapping every Finding ID to its severity and one-line fix.
5. **Clean Finding Headers & Metadata:** Each technical finding starts with a severity-colored left accent bar on its title header (Critical red, High orange, Medium amber, Low green, Informational blue), a single clean severity indicator (no duplicate `(Critical)` + `[CRITICAL]` redundancy), a compact 2-column metadata grid including `CVSS Score`, `Severity Rationale`, `Test Boundary`, `System`, and hyperlinked `References`, followed by combined-terminal evidence and remediation.

---

## 2. Typography & Readability Standards

- **Font Pairing (Max 2 Families + Monospace):**
  - Headings & UI: Clean geometric/neo-grotesque sans-serif (`Inter`, `Segoe UI`, `Liberation Sans`, `system-ui`). Avoid legacy defaults (`Arial`, `Times New Roman`) in modern themes.
  - Code & Terminal Output: High-differentiation monospace (`JetBrains Mono`, `Cascadia Code`, `Consolas`, `Liberation Mono`).
  - Keep themes zero-dependency by leaning on crisp local/system font stacks so offline headless Chromium and WeasyPrint render reliably without network fetches.
- **Type Scale & Leading (Print):**
  - Body text: **`9.5pt` to `10.5pt`** with **`1.45` to `1.55`** line-height (145% to 155% leading gives dense technical text room to breathe).
  - H1 (Sections): **`16pt` to `18pt`** bold with clear bottom rule.
  - H2 (Subsections): **`12pt` to `13.5pt`** bold.
  - H3 (Findings): **`11pt` to `12.5pt`** bold.
  - H4 (Sub-labels like Evidence / Remediation): **`8.5pt` to `10pt`** uppercase tracked or bold muted.
  - Code / HTTP captures: **`8pt` to `8.5pt`** with **`1.4`** line-height.
- **Measure (Line Length) & Alignment:**
  - Target **45 to 90 characters per line** by keeping side margins at **`0.68in` to `0.85in`** (`18mm` to `22mm`).
  - Always **left-align** body text in technical reports; never use full justification (`text-align: justify`), which creates uneven whitespace gaps around technical tokens and URLs.
- **Tabular Numerals:** Set `font-variant-numeric: tabular-nums` on KPI counts, page numbers, CVSS scores, and TOC numbers so columns align cleanly.

---

## 3. Color System, Contrast & Severity Semantics

- **Brand Restraint:** Limit core chrome to **one primary neutral** (e.g., slate `#0f172a`), **one brand accent** (e.g., indigo `#4f46e5`), and neutral surface tints (`#ffffff`, `#f8fafc`, `#eef2ff`). Reserve bright semantic colors strictly for severity indicators.
- **Accessible Text Contrast:** Never print body text in pale gray on white. Use deep charcoal/slate (`#1e293b` or `#1a1a1a`) for body copy and muted slate (`#64748b`) strictly for captions, metadata labels, and running headers/footers.
- **Consistent 5-Tier Hazard Palette (`executive-modern` / `executive-dark`):**
  - **Critical:** `#b91c1c` (deep red)
  - **High:** `#ea580c` (burnt orange)
  - **Medium:** `#d97706` (amber)
  - **Low:** `#15803d` (forest green)
  - **Informational:** `#2563eb` (cobalt blue)
- **Print Color Fidelity:** Always declare `-webkit-print-color-adjust: exact; print-color-adjust: exact;` on `body` so dark covers, severity badges, and terminal frames survive PDF export.

---

## 4. Print CSS & Pagination Engineering

Poor pagination ruins otherwise strong technical reports. Apply these rules to every theme:

1. **Page Geometry & Chrome (`@page`):**
   - Explicitly declare page size (`letter` or `A4`) and margins (`0.75in` to `0.9in`).
   - Place subtle `7.5pt` to `8pt` running headers (`@top-left` title, `@top-right` classification) and running footers (`@bottom-left` org/client, `@bottom-right` `Page counter(page) of counter(pages)`).
   - Always suppress running headers/footers on cover pages (`@page cover` or `@page :first`).
2. **Prevent Stranded Headings & Split Rows:**
   - Headings: `break-after: avoid; page-break-after: avoid;`
   - Tables: `page-break-inside: auto;`, `thead { display: table-header-group; }` (repeats header row across page breaks), `tr { break-inside: avoid; }`.
   - Paragraphs & list items: `orphans: 3; widows: 3;`.
3. **Smart Section & Finding Pagination (Avoid Half-Empty Pages & Stranded Splits):**
   - **Front-matter sections** (`Assessment Overview`, `Finding Severity Ratings`, `Scope`, `Executive Summary`, `Vulnerability Summary`, `Conclusion`) flow naturally inside `section.report-section { break-inside: avoid; }` containers so a section stays on the current page when it fits and moves intact to the next page when it doesn't (Cover and TOC remain standalone pages).
   - **Technical Findings** starts on a fresh page with **Finding 1 directly beneath the section H1/H2** (never creating a blank divider page); subsequent findings (`Finding 2..N`) start on fresh pages.
   - **Finding Subsections:** Wrap `Evidence / Steps to Reproduce` and `Remediation` in `break-inside: avoid` so the whole subsection moves to the next page if it does not fit beneath the metadata table, with per-step `.evidence-step { break-inside: avoid; }` fallback when an Evidence section spans more than one full page.
4. **Constrained Images & Captions:**
   - Cap image heights (`max-height: 4.5in` to `5.2in`; `max-width: 100%`) so oversized screenshots cannot trigger Chromium print-shrink bugs or break full-bleed cover geometry.
   - Keep captions attached to their images (`figcaption, p > em:only-child { break-before: avoid; }`).
5. **Safe Text Wrapping & Summary Table Widths:**
   - Apply `white-space: pre-wrap; word-break: break-word;` on `<pre>` blocks and keep `thead th` plus `.sev-cell-*` cells `white-space: nowrap` (with sensible summary-table column widths) so `Severity` never breaks mid-word (`Sever` / `ity`), while long URLs, JWTs, and payloads still wrap safely inside body cells.
6. **Combined Terminal Blocks & `<SNIP>` Truncation (Never Shrink Typography):**
   - Place each command (`$ <command>`) and its output in **one combined fenced code block** so command and output never separate across pages.
   - If a finding or table splits awkwardly, tighten prose, trim noisy terminal lines with `<SNIP>` on its own line, or split an overly tall screenshot instead of shrinking body font sizes below `9.5pt`.

---

## 5. Stage 2 Visual QA Checklist (Mandatory Before Delivery)

Inspect the rendered PDF (and the 4-column QA contact sheet in `qa/<stem>-contact-sheet.png` when generated) against every check:

- [ ] **Cover page:** Fills page 1 cleanly with zero overflow onto a blank page 2; title, client, metadata, and classification are crisp and legible.
- [ ] **TOC:** Every section and finding appears with accurate hierarchy (and verified page numbers when WeasyPrint or `pypdf` 2-pass resolution ran).
- [ ] **Executive Summary & KPI Bar:** Finding counts match the Technical Findings section exactly; top recommendations sidebar (in `executive-dark`) is concise and actionable.
- [ ] **Tables & Wrapping:** Zero clipped URLs, payloads, or mid-word column header wraps (e.g., `Severity` stays on one line); multi-page tables repeat their `<thead>` cleanly.
- [ ] **Evidence, Links & Code Frames:** Every screenshot is sharp, properly redacted (Obfuscation Gate passed), captioned, and within page margins; commands and outputs share a single terminal block using `<SNIP>` for omitted output; finding references are visibly underlined clickable links; every finding title carries a severity-colored left bar.
- [ ] **Pagination Hygiene:** Zero blank divider pages (Finding 1 appears immediately beneath `# Technical Findings`), zero stranded headings or orphaned `Evidence` splits at page bottoms, and clean running headers/footers on every content page.
