#!/usr/bin/env python3
"""Render a Markdown Commercial Penetration Test Report into styled print-ready HTML and PDF.

Zero external Python dependencies by default (standard library only). Automatically exports
PDF when WeasyPrint, Microsoft Edge, Google Chrome, or Chromium is installed; otherwise
writes self-contained print-ready HTML ready for browser Print -> Save as PDF.

Progressive enhancements when optional packages are installed:
- `pypdf`: Automatic 2-3 pass Table of Contents page-number resolution under Edge/Chrome.
- `PyMuPDF` (`fitz`) + `Pillow` (`PIL`): 4-column visual QA contact-sheet PNG export.

Usage:
    python _tools/render_report.py <report.md> [--theme NAME] [--out DIR] [--html-only] [--qa] [--no-qa]
    python _tools/render_report.py --list-themes
"""
import argparse
import base64
import html
import math
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
BUILTIN_THEMES = ROOT / "_templates" / "report-themes"
USER_THEMES = ROOT / "setup" / "report-themes"

DEFAULT_THEME = "executive-modern"
TALL_CODE_LINES = 20

SECTION_BREAK_H1 = {
    "technical findings",
    "conclusion",
    "conclusion & next steps",
}


def is_section_break_h1(title_raw):
    low = title_raw.strip().lower()
    if low in SECTION_BREAK_H1:
        return True
    for prefix in SECTION_BREAK_H1:
        if re.match(rf"^{re.escape(prefix)}(?:\s*[,:&/\-]|$)", low):
            return True
    return False


def sanitize_hex_color(value, default):
    if value and re.match(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", value.strip()):
        return value.strip()
    return default


def lighten_hex_color(hex_color, ratio=0.58):
    """Blend a hex color toward white for high-contrast soft accents on dark backgrounds."""
    c = sanitize_hex_color(hex_color, "")
    if not c:
        return ""
    raw = c[1:]
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    r, g, b = int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)
    lr = round(r + (255 - r) * ratio)
    lg = round(g + (255 - g) * ratio)
    lb = round(b + (255 - b) * ratio)
    return f"#{lr:02x}{lg:02x}{lb:02x}"

SEV_CLASS = {
    "critical": "sev-cell-critical",
    "high": "sev-cell-high",
    "medium": "sev-cell-medium",
    "low": "sev-cell-low",
    "informational": "sev-cell-info",
    "info": "sev-cell-info",
}

SEV_RANK = {
    "Critical": 0,
    "High": 1,
    "Medium": 2,
    "Low": 3,
    "Informational": 4,
}

# Neutral base defaults placed BEFORE theme CSS so new structural hooks stay
# invisible/transparent in existing themes (executive-modern, corporate-classic,
# minimal-print, custom themes) while executive-dark styles them richly.
BASE_COMPAT_CSS = """
.cover-eyebrow,
.cover-accent-rule,
.cover-props,
.cover-bg-pattern,
.exec-sidebar,
.finding-sev-badge,
.code-frame-bar {
  display: none;
}
.exec-layout { display: block; }
.cover-bottom { display: flex; flex-direction: column; }
.finding-card { margin: 0; padding: 0; border: none; background: transparent; }
.finding-card.sev-critical { --finding-sev-color: var(--sev-critical); }
.finding-card.sev-high     { --finding-sev-color: var(--sev-high); }
.finding-card.sev-medium   { --finding-sev-color: var(--sev-medium); }
.finding-card.sev-low      { --finding-sev-color: var(--sev-low); }
.finding-card.sev-info     { --finding-sev-color: var(--sev-info); }
.finding-card.finding-first { page-break-before: auto; break-before: auto; }
.finding-card.finding-next  { page-break-before: always; break-before: page; }
.finding-card-header { display: block; }
.report-section { page-break-inside: avoid; break-inside: avoid; }
.report-section.section-page-break { page-break-before: always; break-before: page; page-break-inside: avoid; break-inside: avoid; }
.report-section.section-flow { page-break-before: always; break-before: page; page-break-inside: auto; break-inside: auto; }
.report-section.section-technical-findings { page-break-before: always; break-before: page; page-break-inside: auto; break-inside: auto; }
.finding-subsection { page-break-inside: avoid; break-inside: avoid; }
.finding-subsection.finding-evidence-tall { page-break-before: always; break-before: page; page-break-inside: auto; break-inside: auto; }
.evidence-step { page-break-inside: avoid; break-inside: avoid; }
.list-lead { page-break-after: avoid; break-after: avoid; }
.code-frame { margin: 0; }
thead th { white-space: nowrap; overflow-wrap: normal; }
td[class^="sev-cell-"] { white-space: nowrap; overflow-wrap: normal; min-width: 6rem; vertical-align: middle; }
table.summary-table { table-layout: fixed; }
table.summary-table col.col-finding { width: 34%; }
table.summary-table col.col-severity { width: 15%; }
table.summary-table col.col-recommendation { width: 51%; }
table.severity-scale-table { table-layout: fixed; }
table.severity-scale-table col.col-scale-sev { width: 17%; }
table.severity-scale-table col.col-scale-cvss { width: 19%; }
table.severity-scale-table col.col-scale-def { width: 64%; }
.toc-link {
  display: flex;
  align-items: baseline;
  width: 100%;
  color: inherit;
  text-decoration: none;
}
.toc-label {
  flex-shrink: 1;
}
.toc-page-num {
  flex-shrink: 0;
  font-variant-numeric: tabular-nums;
  margin-left: 0.35rem;
}
.toc-page-num:empty { display: none; }
.toc-page:not(.toc-explicit) .toc-item a::after {
  content: target-counter(attr(href), page);
  flex-shrink: 0;
  font-variant-numeric: tabular-nums;
  margin-left: 0.35rem;
}
.toc-page.toc-explicit .toc-item a::after {
  content: none;
}
""".strip()


def list_available_themes(custom_themes_dir=None):
    user_dir = USER_THEMES
    if custom_themes_dir:
        cand = Path(custom_themes_dir)
        user_dir = cand if cand.is_absolute() else (ROOT / cand).resolve()
    themes = {}
    for base, source in [(BUILTIN_THEMES, "built-in"), (user_dir, "custom")]:
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            if d.is_dir() and not d.name.startswith("_") and (d / "style.css").is_file():
                themes[d.name] = (d / "style.css", source)
    return themes


def parse_frontmatter(text):
    meta = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            raw = text[3:end]
            body = text[end + 4:].lstrip("\r\n")
            for line in raw.splitlines():
                m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line.strip())
                if m:
                    k = m.group(1).strip()
                    v = m.group(2).strip()
                    qm = re.match(r'^(?:"([^"]*)"|\'([^\']*)\')(?:\s+#.*)?$', v)
                    if qm:
                        v = qm.group(1) if qm.group(1) is not None else qm.group(2)
                    else:
                        v = re.split(r"\s+#", v, maxsplit=1)[0].strip()
                    meta[k] = v
    return meta, body


def load_profile_defaults():
    profile = ROOT / "setup" / "profile.md"
    if not profile.is_file():
        return {}
    text = profile.read_text(encoding="utf-8-sig", errors="replace")
    fm, body = parse_frontmatter(text)
    defaults = {}
    if fm.get("default_pdf_theme"):
        defaults["theme"] = fm["default_pdf_theme"]
    if fm.get("default_page_size"):
        defaults["page_size"] = fm["default_page_size"]
    patterns = {
        "assessor_org": r"\*\*Organization / Brand Name:\*\*\s*`([^`]*)`",
        "assessor_acronym": r"\*\*Short Acronym:\*\*\s*`([^`]*)`",
        "assessor_name": r"\*\*Assessor Name:\*\*\s*`([^`]*)`",
        "assessor_title": r"\*\*Assessor Title:\*\*\s*`([^`]*)`",
        "assessor_email": r"\*\*Contact Email:\*\*\s*`([^`]*)`",
        "classification": r"\*\*Classification Banner:\*\*\s*`([^`]*)`",
        "logo": r"\*\*Logo Path \(optional\):\*\*\s*`([^`]*)`",
        "primary_color": r"\*\*Primary Color Override \(optional\):\*\*\s*`([^`]*)`",
        "accent_color": r"\*\*Accent Color Override \(optional\):\*\*\s*`([^`]*)`",
        "custom_themes_dir": r"\*\*Custom Report Themes Folder:\*\*\s*`([^`]*)`",
    }
    for key, pat in patterns.items():
        m = re.search(pat, body)
        if m and m.group(1).strip():
            defaults[key] = m.group(1).strip()
    return defaults


def slugify(text):
    s = re.sub(r"[^a-zA-Z0-9\s-]", "", text).strip().lower()
    return re.sub(r"[\s-]+", "-", s) or "section"


def resolve_image_src(src, base_dir, fallback_dir=None):
    if re.match(r"^(https?:|data:|file:)", src):
        return src
    candidate = Path(src)
    if not candidate.is_absolute():
        first = (base_dir / src).resolve()
        if first.is_file():
            candidate = first
        elif fallback_dir is not None:
            alt = (fallback_dir / src).resolve()
            candidate = alt if alt.is_file() else first
        else:
            candidate = first
    if candidate.is_file():
        try:
            mime, _ = mimetypes.guess_type(str(candidate))
            mime = mime or "image/png"
            data = base64.b64encode(candidate.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{data}"
        except OSError:
            return candidate.as_uri()
    return html.escape(src, quote=True)


def render_inline(text, base_dir):
    # Preserve explicit <br> tags safely before escaping
    sentinel = "\x00BR\x00"
    text = re.sub(r"<br\s*/?>", sentinel, text, flags=re.I)

    # Extract inline code spans first so markdown syntax inside code is untouched
    code_spans = []
    def save_code(m):
        code_spans.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(code_spans) - 1}\x00"
    text = re.sub(r"`([^`]+)`", save_code, text)

    # Images ![alt](src) (supports balanced parentheses in filenames)
    images = []
    def save_img(m):
        alt = html.escape(m.group(1), quote=True)
        src = resolve_image_src(m.group(2).strip(), base_dir)
        images.append(f'<img src="{src}" alt="{alt}">')
        return f"\x00IMG{len(images) - 1}\x00"
    text = re.sub(r"!\[([^\]]*)\]\(([^)\n]+(?:\([^)\n]*\)[^)\n]*)*)\)", save_img, text)

    # Links [label](url) (supports balanced parentheses in URLs)
    links = []
    def save_link(m):
        label = html.escape(m.group(1))
        href = html.escape(m.group(2).strip(), quote=True)
        links.append(f'<a href="{href}">{label}</a>')
        return f"\x00LNK{len(links) - 1}\x00"
    text = re.sub(r"\[([^\]]+)\]\(([^)\n]+(?:\([^)\n]*\)[^)\n]*)*)\)", save_link, text)

    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"(?<![A-Za-z0-9_])_([^_\n]+?)_(?![A-Za-z0-9_])", r"<em>\1</em>", text)
    text = text.replace(sentinel, "<br>")

    for i, tag in enumerate(links):
        text = text.replace(f"\x00LNK{i}\x00", tag)
    for i, tag in enumerate(images):
        text = text.replace(f"\x00IMG{i}\x00", tag)
    for i, tag in enumerate(code_spans):
        text = text.replace(f"\x00CODE{i}\x00", tag)
    return text


def parse_finding_severity(title):
    m = re.search(r"\((Critical|High|Medium|Low|Informational|Info)\)\s*$", title, re.I)
    if not m:
        return "Informational"
    sev = m.group(1).capitalize()
    return "Informational" if sev == "Info" else sev


def strip_markdown_plain(text):
    s = re.sub(r"`([^`]+)`", r"\1", text)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[*_~]+", "", s)
    return re.sub(r"\s+", " ", s).strip()


def first_sentence(text):
    plain = strip_markdown_plain(text)
    if not plain:
        return ""
    m = re.match(r"^(.+?[.!?])(?:\s+|$)", plain)
    sent = m.group(1).strip() if m else plain
    if len(sent) > 190:
        sent = sent[:187].rstrip() + "..."
    return sent


def extract_findings_summary(body):
    """Count findings by severity and extract top recommendations from Remediation sections."""
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0, "Informational": 0}
    recs = []  # list of (rank, severity, first_sentence)
    lines = body.splitlines()
    current_sev = None
    in_remediation = False
    captured_rec = False

    for line in lines:
        s = line.strip()
        hm = re.match(r"^(#{1,6})\s+(.*)$", s)
        if hm:
            lvl = len(hm.group(1))
            title = hm.group(2).strip()
            if lvl == 3 and title.lower().startswith("finding "):
                current_sev = parse_finding_severity(title)
                counts[current_sev] += 1
                in_remediation = False
                captured_rec = False
            elif lvl == 4 and current_sev and ("remediation" in title.lower() or "recommendation" in title.lower()):
                in_remediation = True
            elif lvl <= 4:
                in_remediation = False
                if lvl <= 2:
                    current_sev = None
            continue

        if in_remediation and current_sev and not captured_rec and s:
            if s.startswith("```") or s.startswith("![") or s.startswith("|"):
                continue
            cleaned = re.sub(r"^(?:[-*]|\d+\.)\s+", "", s)
            sent = first_sentence(cleaned)
            if sent and not sent.startswith("<"):
                if current_sev != "Informational":
                    recs.append((SEV_RANK.get(current_sev, 9), current_sev, sent))
                captured_rec = True

    recs.sort(key=lambda x: x[0])
    top_recs = [r[2] for r in recs[:4]]
    return counts, top_recs


def build_exec_sidebar(meta, counts, top_recs):
    total = sum(counts.values())
    org = html.escape(meta.get("assessor_acronym") or meta.get("assessor_org") or "Assessment")
    noun = "finding" if total == 1 else "findings"

    breakdown_parts = []
    for label in ("Critical", "High", "Medium", "Low", "Informational"):
        n = counts[label]
        if n > 0:
            short = "INFO" if label == "Informational" else label.upper()
            breakdown_parts.append(f'<span class="exec-pill exec-pill-{label.lower()}">{n} {short}</span>')
    breakdown_html = (
        "\n".join(breakdown_parts)
        if breakdown_parts
        else '<span class="exec-pill exec-pill-info">0 FINDINGS</span>'
    )

    recs_html = ""
    if top_recs:
        items = "\n".join(f"      <li>{html.escape(r)}</li>" for r in top_recs)
        recs_html = (
            '    <div class="exec-recs">\n'
            '      <div class="exec-recs-title">Top Recommendations</div>\n'
            f'      <ul>\n{items}\n      </ul>\n'
            '    </div>\n'
        )

    return (
        '  <aside class="exec-sidebar">\n'
        '    <div class="exec-stat">\n'
        '      <div class="exec-stat-eyebrow">' + org + ' identified</div>\n'
        f'      <div class="exec-stat-number">{total} {noun}</div>\n'
        f'      <div class="exec-stat-breakdown">{breakdown_html}</div>\n'
        '    </div>\n'
        f'{recs_html}'
        '  </aside>'
    )


def build_kpi_bar(counts):
    return (
        '<table class="kpi-bar">\n'
        '  <tr class="kpi-counts">\n'
        f'    <td class="kpi-critical">{counts["Critical"]}</td>\n'
        f'    <td class="kpi-high">{counts["High"]}</td>\n'
        f'    <td class="kpi-medium">{counts["Medium"]}</td>\n'
        f'    <td class="kpi-low">{counts["Low"]}</td>\n'
        f'    <td class="kpi-info">{counts["Informational"]}</td>\n'
        '  </tr>\n'
        '  <tr class="kpi-labels">\n'
        '    <td>Critical</td><td>High</td><td>Medium</td><td>Low</td><td>Informational</td>\n'
        '  </tr>\n'
        '</table>'
    )


def split_table_row(line):
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith(r"\|"):
        inner = inner[:-1]
    cells = re.split(r"(?<!\\)\|", inner)
    return [c.replace(r"\|", "|").strip() for c in cells]


def parse_table(lines, start, base_dir, after_finding):
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
        rows.append(split_table_row(lines[i]))
        i += 1
    if len(rows) < 2 or not all(re.match(r"^:?-{2,}:?$", c) for c in rows[1]):
        return None, start

    header = rows[0]
    body_rows = rows[2:]
    header_low = [h.strip().lower() for h in header]
    is_meta = after_finding and len(header) == 2 and header_low[0] in {"field", "attribute", "property"}
    is_summary = (not is_meta) and len(header) == 3 and header_low[1] in {"severity", "risk", "rating"}
    is_sev_scale = (not is_meta) and len(header) == 3 and header_low[0] == "severity" and "cvss" in header_low[1]

    if is_meta:
        tbl_class = ' class="finding-meta-table"'
    elif is_summary:
        tbl_class = ' class="summary-table"'
    elif is_sev_scale:
        tbl_class = ' class="severity-scale-table"'
    else:
        tbl_class = ""

    out = [f"<table{tbl_class}>"]
    if is_summary:
        out.append('<colgroup><col class="col-finding"><col class="col-severity"><col class="col-recommendation"></colgroup>')
    elif is_sev_scale:
        out.append('<colgroup><col class="col-scale-sev"><col class="col-scale-cvss"><col class="col-scale-def"></colgroup>')
    out.append("<thead><tr>")
    for h in header:
        out.append(f"<th>{render_inline(h, base_dir)}</th>")
    out.append("</tr></thead><tbody>")

    for r in body_rows:
        out.append("<tr>")
        for c in r:
            cls = ""
            if not is_meta:
                low = c.strip().lower()
                if low in SEV_CLASS:
                    cls = f' class="{SEV_CLASS[low]}"'
            out.append(f"<td{cls}>{render_inline(c, base_dir)}</td>")
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), i


STANDALONE_IMG_RE = re.compile(r"^!\[([^\]]*)\]\(([^)\n]+(?:\([^)\n]*\)[^)\n]*)*)\)$")
STANDALONE_CAPTION_RE = re.compile(r"^(?:\*([^*]+)\*|_([^_]+)_)$")
LIST_ITEM_RE = re.compile(r"^(\s*)(?:([-*])|(\d+)\.)\s+(.*)$")
STANDALONE_BOLD_LEAD_RE = re.compile(r"^\*\*[^*]+:?\*\*$")
FINDING_TRAILING_SEV_RE = re.compile(r"^(.*?)(\s*\((?:Critical|High|Medium|Low|Informational|Info)\))\s*$", re.I)


def parse_list(lines, start, base_dir):
    """Parse nested unordered/ordered Markdown lists preserving indentation hierarchy and <ol start>."""
    first_m = LIST_ITEM_RE.match(lines[start])
    if not first_m:
        return "", start

    def _build(idx, base_indent):
        m0 = LIST_ITEM_RE.match(lines[idx])
        tag = "ul" if m0.group(2) else "ol"
        if tag == "ol" and m0.group(3) and int(m0.group(3)) != 1:
            parts = [f'<ol start="{int(m0.group(3))}">']
        else:
            parts = [f"<{tag}>"]
        i = idx
        while i < len(lines):
            m = LIST_ITEM_RE.match(lines[i])
            if not m:
                break
            indent = len(m.group(1).replace("\t", "    "))
            cur_tag = "ul" if m.group(2) else "ol"
            if indent < base_indent:
                break
            if indent > base_indent:
                # Orphan deeper indent; attach to previous item if possible
                nested_html, i = _build(i, indent)
                if len(parts) > 1 and parts[-1].endswith("</li>"):
                    parts[-1] = parts[-1][:-5] + "\n" + nested_html + "\n</li>"
                else:
                    parts.append(f"<li>{nested_html}</li>")
                continue
            if cur_tag != tag:
                break
            item_html = render_inline(m.group(4), base_dir)
            i += 1
            # Check for nested sublist immediately following
            while i < len(lines):
                nm = LIST_ITEM_RE.match(lines[i])
                if not nm:
                    break
                n_indent = len(nm.group(1).replace("\t", "    "))
                if n_indent > base_indent:
                    nested_html, i = _build(i, n_indent)
                    item_html += "\n" + nested_html
                else:
                    break
            parts.append(f"<li>{item_html}</li>")
        parts.append(f"</{tag}>")
        return "\n".join(parts), i

    return _build(start, len(first_m.group(1).replace("\t", "    ")))


def render_finding_title(title_raw, base_dir):
    m = FINDING_TRAILING_SEV_RE.match(title_raw)
    if m:
        main_part = render_inline(m.group(1).rstrip(), base_dir)
        sev_part = html.escape(m.group(2))
        return f'{main_part}<span class="finding-title-sev">{sev_part}</span>'
    return render_inline(title_raw, base_dir)


def _estimate_section_is_tall(lines, start_idx):
    """Estimate if an H1 section exceeds a single page so long sections start fresh and flow."""
    non_empty = 0
    in_fence = False
    for idx in range(start_idx, len(lines)):
        s = lines[idx].strip()
        if s.startswith("```"):
            in_fence = not in_fence
            non_empty += 1
            continue
        if not in_fence and re.match(r"^#\s+", s):
            break
        if s:
            non_empty += 1
    return non_empty > 34


def _estimate_evidence_is_tall(lines, start_idx):
    """Estimate if an Evidence subsection will not fit below a finding metadata table."""
    code_lines = 0
    images = 0
    steps = 0
    non_empty = 0
    in_fence = False
    for idx in range(start_idx, len(lines)):
        s = lines[idx].strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            code_lines += 1
            continue
        if re.match(r"^#{1,4}\s+", s):
            break
        if not s:
            continue
        non_empty += 1
        if STANDALONE_IMG_RE.match(s):
            images += 1
        elif re.match(r"^\d+\.\s+", s):
            steps += 1
    return images >= 1 or steps >= 3 or code_lines > 16 or non_empty > 24


def markdown_to_html(body, base_dir, meta, counts, top_recs):
    lines = body.splitlines()
    out = []
    toc = []
    slug_seen = {}
    i = 0
    after_finding = False
    in_section = False
    in_finding_card = False
    in_finding_subsection = False
    in_evidence_subsection = False
    in_evidence_step = False
    in_exec_summary = False
    findings_since_header = 0

    def unique_slug(title):
        base = slugify(title)
        n = slug_seen.get(base, 0)
        slug_seen[base] = n + 1
        return f"{base}-{n}" if n else base

    def close_evidence_step():
        nonlocal in_evidence_step
        if in_evidence_step:
            out.append("</div>")
            in_evidence_step = False

    def close_finding_subsection():
        nonlocal in_finding_subsection, in_evidence_subsection
        close_evidence_step()
        if in_finding_subsection:
            out.append("</div>")
            in_finding_subsection = False
            in_evidence_subsection = False

    def close_finding():
        nonlocal in_finding_card
        close_finding_subsection()
        if in_finding_card:
            out.append("</article>")
            in_finding_card = False

    def close_exec():
        nonlocal in_exec_summary
        if in_exec_summary:
            out.append("  </div>")
            out.append("</div>")
            in_exec_summary = False

    def close_section():
        nonlocal in_section
        close_finding()
        close_exec()
        if in_section:
            out.append("</section>")
            in_section = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped == "<!-- AUTO_KPI_BAR -->":
            out.append(build_kpi_bar(counts))
            i += 1
            continue

        # Strip non-KPI HTML comments cleanly instead of escaping them as visible text
        if stripped.startswith("<!--"):
            if "-->" in stripped:
                i += 1
            else:
                i += 1
                while i < len(lines) and "-->" not in lines[i]:
                    i += 1
                if i < len(lines):
                    i += 1
            continue

        # Fenced code block (wrapped in dark terminal frame hooks for executive-dark)
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
            tall_cls = " tall" if len(code_lines) > TALL_CODE_LINES else ""
            lang_label = html.escape((lang or "OUTPUT").upper())
            out.append(
                f'<div class="code-frame{tall_cls}">\n'
                f'  <div class="code-frame-bar">'
                f'<span class="code-dots"><i></i><i></i><i></i></span>'
                f'<span class="code-lang">{lang_label}</span>'
                f'</div>\n'
                f'  <pre><code{cls}>{html.escape(chr(10).join(code_lines))}</code></pre>\n'
                f'</div>'
            )
            after_finding = False
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$|^\*{3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Heading (H1-H6)
        hm = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            title_raw = hm.group(2).strip()
            sid = unique_slug(title_raw)
            low_title = title_raw.lower()

            if lvl == 1:
                close_section()
                findings_since_header = 0
                if low_title.startswith("technical findings"):
                    sec_cls = "report-section section-technical-findings"
                elif is_section_break_h1(title_raw):
                    sec_cls = "report-section section-page-break"
                elif _estimate_section_is_tall(lines, i + 1):
                    sec_cls = "report-section section-flow"
                else:
                    sec_cls = "report-section"
                out.append(f'<section class="{sec_cls}">')
                in_section = True
            elif lvl == 2:
                close_finding()
                findings_since_header = 0
            elif lvl == 3 and low_title.startswith("finding "):
                close_finding()
            elif lvl == 4 and in_finding_card:
                close_finding_subsection()

            if lvl <= 3:
                toc.append((lvl, sid, title_raw))

            if lvl == 3 and low_title.startswith("finding "):
                sev = parse_finding_severity(title_raw)
                sev_slug = "info" if sev == "Informational" else sev.lower()
                pos_cls = "finding-first" if findings_since_header == 0 else "finding-next"
                findings_since_header += 1
                out.append(f'<article class="finding-card {pos_cls} sev-{sev_slug}">')
                out.append('  <header class="finding-card-header">')
                out.append(f'    <h3 id="{sid}" class="finding-heading">{render_finding_title(title_raw, base_dir)}</h3>')
                out.append(f'    <span class="finding-sev-badge sev-badge-{sev_slug}">{sev.upper()}</span>')
                out.append('  </header>')
                in_finding_card = True
                after_finding = True
                i += 1
                continue

            if lvl == 4 and in_finding_card:
                if "evidence" in low_title or "reproduce" in low_title:
                    tall_ev = _estimate_evidence_is_tall(lines, i + 1)
                    ev_cls = "finding-subsection finding-evidence finding-evidence-tall" if tall_ev else "finding-subsection finding-evidence"
                    out.append(f'<div class="{ev_cls}">')
                    in_finding_subsection = True
                    in_evidence_subsection = True
                elif "remediation" in low_title or "recommendation" in low_title:
                    out.append('<div class="finding-subsection finding-remediation">')
                    in_finding_subsection = True
                    in_evidence_subsection = False
                else:
                    out.append('<div class="finding-subsection">')
                    in_finding_subsection = True
                    in_evidence_subsection = False
                out.append(f'<h4 id="{sid}">{render_inline(title_raw, base_dir)}</h4>')
                after_finding = False
                i += 1
                continue

            cls = ' class="section-break"' if (lvl == 1 and is_section_break_h1(title_raw)) else ""
            out.append(f'<h{lvl} id="{sid}"{cls}>{render_inline(title_raw, base_dir)}</h{lvl}>')

            if lvl == 1 and low_title == "executive summary":
                out.append('<div class="exec-layout">')
                out.append(build_exec_sidebar(meta, counts, top_recs))
                out.append('  <div class="exec-prose">')
                in_exec_summary = True

            after_finding = False
            i += 1
            continue

        # Table
        if stripped.startswith("|") and stripped.endswith("|"):
            tbl_html, next_i = parse_table(lines, i, base_dir, after_finding)
            if tbl_html is not None:
                out.append(tbl_html)
                after_finding = False
                i = next_i
                continue

        # Blockquote
        if stripped.startswith(">"):
            bq = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq.append(lines[i].strip()[1:].lstrip())
                i += 1
            out.append(f"<blockquote><p>{render_inline(' '.join(bq), base_dir)}</p></blockquote>")
            after_finding = False
            continue

        # Standalone image (optionally followed by an italic caption line) -> semantic <figure>
        img_m = STANDALONE_IMG_RE.match(stripped)
        if img_m:
            alt = html.escape(img_m.group(1), quote=True)
            src = resolve_image_src(img_m.group(2).strip(), base_dir)
            caption_html = ""
            next_idx = i + 1
            if next_idx < len(lines) and not lines[next_idx].strip():
                probe_idx = next_idx + 1
            else:
                probe_idx = next_idx
            if probe_idx < len(lines):
                cap_m = STANDALONE_CAPTION_RE.match(lines[probe_idx].strip())
                if cap_m:
                    cap_text = cap_m.group(1) if cap_m.group(1) is not None else cap_m.group(2)
                    caption_html = f"\n  <figcaption>{render_inline(cap_text, base_dir)}</figcaption>"
                    i = probe_idx + 1
                else:
                    i += 1
            else:
                i += 1
            out.append(f'<figure>\n  <img src="{src}" alt="{alt}">{caption_html}\n</figure>')
            after_finding = False
            continue

        # Unordered or ordered list (with nested sublist support)
        if re.match(r"^[-*]\s+|^\d+\.\s+", stripped):
            is_ordered_step = in_evidence_subsection and bool(re.match(r"^\d+\.\s+", stripped))
            if is_ordered_step:
                close_evidence_step()
                out.append('<div class="evidence-step">')
                in_evidence_step = True
            list_html, i = parse_list(lines, i, base_dir)
            out.append(list_html)
            after_finding = False
            continue

        # Paragraph
        para = []
        while i < len(lines):
            s = lines[i].strip()
            if (
                not s
                or s.startswith(("#", "```", ">", "|", "<!--"))
                or STANDALONE_IMG_RE.match(s)
                or re.match(r"^[-*]\s+|^\d+\.\s+|^-{3,}$|^\*{3,}$", s)
            ):
                break
            para.append(s)
            i += 1
        para_text = " ".join(para)
        p_cls = ' class="list-lead"' if STANDALONE_BOLD_LEAD_RE.match(para_text.strip()) else ""
        out.append(f"<p{p_cls}>{render_inline(para_text, base_dir)}</p>")
        after_finding = False

    close_section()
    return "\n".join(out), toc


def build_cover(meta, base_dir):
    logo_html = ""
    if meta.get("logo"):
        src = resolve_image_src(meta["logo"], base_dir, fallback_dir=ROOT)
        logo_html = f'<div class="cover-logo"><img src="{src}" alt="Logo"></div>'

    client = html.escape(meta.get("client") or "Client Organization")
    title = html.escape(meta.get("report_title") or "Security Assessment Findings Report")
    atype = html.escape(meta.get("assessment_type") or "Penetration Testing Assessment")
    classification = html.escape(meta.get("classification") or "BUSINESS CONFIDENTIAL")
    date = html.escape(meta.get("date") or "")
    project = html.escape(meta.get("project") or meta.get("client") or "")
    version = html.escape(meta.get("version") or "1.0")
    org = html.escape(meta.get("assessor_org") or "")
    assessor = html.escape(meta.get("assessor_name") or "")

    subtitle = f'<div class="cover-subtitle">{atype}</div>' if atype else ""

    # Legacy cover-meta (used by executive-modern, corporate-classic, minimal-print)
    meta_lines = []
    if date:
        meta_lines.append(f"Date: {date}")
    if project:
        meta_lines.append(f"Project: {project}")
    if org:
        meta_lines.append(f"Prepared by: {org}")
    meta_lines.append(f"Version: {version}")

    # Structured cover property grid (used by executive-dark)
    prop_pairs = [("Prepared for", client)]
    if org:
        prop_pairs.append(("Prepared by", org))
    if assessor:
        prop_pairs.append(("Assessor", assessor))
    if project and project != client:
        prop_pairs.append(("Engagement", project))
    if date:
        prop_pairs.append(("Report date", date))
    prop_pairs.append(("Version", version))

    props_items = "\n".join(
        f'    <div class="cover-prop"><span class="k">{html.escape(k)}</span><span class="v">{v}</span></div>'
        for k, v in prop_pairs
    )

    # Subtle crisp geometric SVG mesh overlay tinted to active primary/accent overrides
    svg_primary = sanitize_hex_color(meta.get("primary_color"), "#0f172a")
    svg_accent = sanitize_hex_color(meta.get("accent_color"), "#4f46e5")
    bg_svg = (
        '<div class="cover-bg-pattern" aria-hidden="true">'
        '<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="0 0 800 1050" preserveAspectRatio="xMidYMid slice">'
        '<defs>'
        '<pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">'
        '<path d="M 48 0 L 0 0 0 48" fill="none" stroke="rgba(148,163,184,0.11)" stroke-width="1"/>'
        '</pattern>'
        '<radialGradient id="glow" cx="82%" cy="18%" r="60%">'
        f'<stop offset="0%" stop-color="{svg_accent}" stop-opacity="0.34"/>'
        f'<stop offset="55%" stop-color="{svg_accent}" stop-opacity="0.12"/>'
        f'<stop offset="100%" stop-color="{svg_primary}" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
        '<rect width="800" height="1050" fill="url(#grid)"/>'
        '<rect width="800" height="1050" fill="url(#glow)"/>'
        f'<polygon points="520,0 800,0 800,340" fill="{svg_accent}" fill-opacity="0.14"/>'
        f'<polygon points="620,1050 800,760 800,1050" fill="{svg_accent}" fill-opacity="0.10"/>'
        f'<line x1="0" y1="760" x2="800" y2="540" stroke="{svg_accent}" stroke-opacity="0.22" stroke-width="1.2"/>'
        '</svg>'
        '</div>'
    )

    return (
        '<section class="cover-page">\n'
        f'  {bg_svg}\n'
        f'  <div class="cover-top">{logo_html}\n'
        '    <div class="cover-center">\n'
        '      <div class="cover-eyebrow">Penetration Testing Report</div>\n'
        f'      <div class="cover-client">{client}</div>\n'
        f'      <div class="cover-title">{title}</div>\n'
        '      <hr class="cover-accent-rule">\n'
        f'      {subtitle}\n'
        '    </div>\n'
        '  </div>\n'
        '  <div class="cover-bottom">\n'
        f'    <div class="cover-classification">{classification}</div>\n'
        f'    <div class="cover-props">\n{props_items}\n    </div>\n'
        f'    <div class="cover-meta">{"<br>".join(meta_lines)}</div>\n'
        '  </div>\n'
        '</section>'
    )


def build_toc(toc, page_map=None):
    page_map = page_map or {}
    items = []
    for lvl, sid, title in toc:
        pnum = str(page_map.get(sid, ""))
        clean_label = html.escape(strip_markdown_plain(title))
        items.append(
            f'  <li class="toc-item toc-h{lvl}">'
            f'<a class="toc-link" href="#{sid}">'
            f'<span class="toc-label">{clean_label}</span>'
            '<span class="toc-dots"></span>'
            f'<span class="toc-page-num">{pnum}</span>'
            '</a></li>'
        )
    explicit_cls = " toc-explicit" if page_map else ""
    return (
        f'<section class="toc-page{explicit_cls}">\n'
        '  <div class="toc-title">Table of Contents</div>\n'
        '  <ul class="toc-list">\n'
        + "\n".join(items)
        + "\n  </ul>\n</section>"
    )


def build_full_html(doc_title, css_text, override_css, cover_html, toc_html, body_html):
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        "  <meta charset=\"utf-8\">\n"
        f"  <title>{doc_title}</title>\n"
        f"  <style>\n{BASE_COMPAT_CSS}\n{css_text}\n{override_css}  </style>\n"
        "</head>\n<body>\n"
        '  <main class="report-container">\n'
        f"{cover_html}\n{toc_html}\n{body_html}\n"
        "  </main>\n</body>\n</html>\n"
    )


def find_pdf_engine():
    wp = shutil.which("weasyprint")
    if wp:
        return ("weasyprint", [wp])
    try:
        import importlib.util
        if importlib.util.find_spec("weasyprint") is not None:
            return ("weasyprint", [sys.executable, "-m", "weasyprint"])
    except Exception:
        pass
    candidates = [
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for c in candidates:
        if c and Path(c).is_file():
            return ("browser", c)
    return (None, None)


def export_pdf(html_path, pdf_path):
    engine, binary = find_pdf_engine()
    if engine == "weasyprint":
        cmd = [*binary, str(html_path), str(pdf_path)]
        label = f"weasyprint ({' '.join(binary)})"
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return res.returncode == 0, "weasyprint", label, res.stderr.strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            return False, "weasyprint", label, str(exc)
    if engine == "browser":
        uri = html_path.resolve().as_uri()
        try:
            with tempfile.TemporaryDirectory(prefix="acm-pdf-") as tmpdir:
                cmd = [
                    binary,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-first-run",
                    "--disable-extensions",
                    "--no-pdf-header-footer",
                    f"--user-data-dir={tmpdir}",
                    f"--print-to-pdf={pdf_path.resolve()}",
                    uri,
                ]
                res = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
                if res.returncode != 0 or not pdf_path.is_file():
                    cmd[1] = "--headless"
                    res = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
                return (res.returncode == 0 and pdf_path.is_file()), "browser", f"headless browser ({binary})", res.stderr.strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            return False, "browser", f"headless browser ({binary})", f"Timed out or blocked in current environment ({exc})"
    return False, "none", "none", "No local Edge/Chrome/WeasyPrint binary detected."


def _normalize_pdf_text(text):
    """Normalize extracted PDF text so hyphenated line wraps (e.g. AS-\\nREP) match cleanly."""
    t = re.sub(r"-\s*\r?\n\s*", "-", text)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"-\s+", "-", t)
    return t.lower().strip()


def locate_toc_pages(pdf_path, toc):
    """Optional progressive enhancement using pypdf to resolve exact TOC page numbers."""
    try:
        from pypdf import PdfReader
    except ImportError:
        return None

    reader = PdfReader(str(pdf_path))
    page_texts = []
    for idx, page in enumerate(reader.pages):
        raw = page.extract_text() or ""
        page_texts.append((idx + 1, _normalize_pdf_text(raw)))

    # Skip cover (page 1) and TOC page(s) (usually page 2) when searching headings
    start_page = 3 if len(page_texts) >= 3 else 1
    # Detect if TOC spans more than 1 page by looking for first non-TOC heading page
    first_h1 = next((t for lvl, _, t in toc if lvl == 1), None)
    if first_h1:
        needle = _normalize_pdf_text(strip_markdown_plain(first_h1))
        for pno, txt in page_texts[1:]:
            if "table of contents" not in txt and needle in txt:
                start_page = pno
                break

    page_map = {}
    search_cursor = start_page
    for _, sid, title in toc:
        plain = strip_markdown_plain(title)
        needles = [_normalize_pdf_text(plain)]
        # Themes with badge pills (e.g. executive-dark) hide trailing "(Critical)" in the <h3>
        m_sev = FINDING_TRAILING_SEV_RE.match(plain)
        if m_sev:
            stripped_sev = _normalize_pdf_text(m_sev.group(1))
            if stripped_sev and stripped_sev not in needles:
                needles.append(stripped_sev)
        found = None
        for pno, txt in page_texts:
            if pno < search_cursor:
                continue
            if any(n in txt for n in needles):
                found = pno
                break
        if found is None:
            for pno, txt in page_texts:
                if pno >= start_page and any(n in txt for n in needles):
                    found = pno
                    break
        if found is not None:
            page_map[sid] = found
            search_cursor = found
    return page_map


def generate_qa_contact_sheet(pdf_path, out_dir, stem):
    """Optional progressive enhancement using PyMuPDF + Pillow to build a 4-column visual QA grid."""
    try:
        import fitz  # PyMuPDF
        from PIL import Image, ImageDraw
    except ImportError:
        return None, "Optional QA packages not installed (install with: pip install pymupdf pillow)."

    qa_dir = out_dir / "qa"
    qa_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    imgs = []
    try:
        mat = fitz.Matrix(0.9, 0.9)
        for idx, page in enumerate(doc, start=1):
            pix = page.get_pixmap(matrix=mat, alpha=False)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            imgs.append((idx, img))
    finally:
        doc.close()

    if not imgs:
        return None, "PDF had 0 pages."

    cols = min(4, len(imgs))
    rows = math.ceil(len(imgs) / cols)
    pad = 24
    label_h = 28
    cell_w = max(im.width for _, im in imgs)
    cell_h = max(im.height for _, im in imgs)

    sheet_w = cols * cell_w + (cols + 1) * pad
    sheet_h = rows * (cell_h + label_h) + (rows + 1) * pad
    sheet = Image.new("RGB", (sheet_w, sheet_h), (226, 232, 240))
    draw = ImageDraw.Draw(sheet)

    for idx, (pno, im) in enumerate(imgs):
        r = idx // cols
        c = idx % cols
        x = pad + c * (cell_w + pad)
        y = pad + r * (cell_h + label_h + pad)
        sheet.paste(im, (x, y))
        draw.rectangle([x - 1, y - 1, x + im.width, y + im.height], outline=(100, 116, 139), width=1)
        draw.text((x + 4, y + im.height + 6), f"Page {pno}", fill=(15, 23, 42))

    out_png = qa_dir / f"{stem}-contact-sheet.png"
    sheet.save(str(out_png), format="PNG")
    return out_png, f"{len(imgs)} page(s) rasterized"


def main():
    parser = argparse.ArgumentParser(description="Render Markdown pentest report to styled HTML & PDF.")
    parser.add_argument("report", nargs="?", help="Path to pentest-report.md")
    parser.add_argument("--theme", help="Theme name (overrides frontmatter & setup/profile.md)")
    parser.add_argument("--out", help="Output directory (defaults to report's folder)")
    parser.add_argument("--html-only", action="store_true", help="Generate HTML only without PDF export")
    parser.add_argument("--qa", action="store_true", help="Explicitly request 4-column visual QA contact-sheet PNG (auto-enabled when PyMuPDF+Pillow exist)")
    parser.add_argument("--no-qa", action="store_true", help="Skip visual QA contact-sheet generation")
    parser.add_argument("--list-themes", action="store_true", help="List available built-in and custom themes")
    args = parser.parse_args()

    profile_defaults = load_profile_defaults()
    themes = list_available_themes(profile_defaults.get("custom_themes_dir"))
    if args.list_themes:
        for name, (path, src) in themes.items():
            default_mark = " [default]" if name == DEFAULT_THEME else ""
            print(f"- {name} ({src}){default_mark}: {path}")
        return

    if not args.report:
        parser.error("Provide a report path or --list-themes.")

    report_path = Path(args.report).resolve()
    if not report_path.is_file():
        sys.exit(f"Report not found: {report_path}")

    fm, body = parse_frontmatter(report_path.read_text(encoding="utf-8-sig", errors="replace"))
    meta = {**profile_defaults, **{k: v for k, v in fm.items() if v != ""}}

    theme_name = args.theme or meta.get("theme") or DEFAULT_THEME
    if theme_name not in themes:
        sys.exit(f"Unknown theme '{theme_name}'. Available: {', '.join(themes.keys())}")

    page_size = (meta.get("page_size") or "letter").strip().lower()
    if page_size not in {"letter", "a4"}:
        page_size = "letter"
    page_w, page_h = ("210mm", "297mm") if page_size == "a4" else ("8.5in", "11in")
    page_size_css = "A4" if page_size == "a4" else "letter"

    css_text = themes[theme_name][0].read_text(encoding="utf-8")
    overrides = [
        f"  --page-w: {page_w};",
        f"  --page-h: {page_h};",
    ]
    if meta.get("primary_color"):
        overrides.append(f"  --primary-color: {meta['primary_color']};")
    if meta.get("accent_color"):
        overrides.append(f"  --accent-color: {meta['accent_color']};")
        soft_accent = lighten_hex_color(meta["accent_color"], ratio=0.58)
        if soft_accent:
            overrides.append(f"  --accent-soft: {soft_accent};")
    client_css = (meta.get("client") or "Security Assessment").replace('"', "'")
    class_css = (meta.get("classification") or "BUSINESS CONFIDENTIAL").replace('"', "'")
    title_css = (meta.get("report_title") or "Security Assessment Findings Report").replace('"', "'")
    org_css = (meta.get("assessor_org") or meta.get("client") or "Security Assessment").replace('"', "'")
    page_vars = [
        f'  --footer-client: "{client_css}";',
        f'  --footer-classification: "{class_css}";',
        f'  --header-title: "{title_css}";',
        f'  --footer-org: "{org_css}";',
    ]
    overrides.extend(page_vars)
    override_css = (
        ":root {\n" + "\n".join(overrides) + "\n}\n"
        "@page {\n"
        f"  size: {page_size_css};\n"
        + "\n".join(page_vars)
        + "\n}\n"
        f"@page cover {{ size: {page_size_css}; }}\n"
    )

    counts, top_recs = extract_findings_summary(body)
    body_html, toc = markdown_to_html(body, report_path.parent, meta, counts, top_recs)
    cover_html = build_cover(meta, report_path.parent)
    toc_html = build_toc(toc)

    doc_title = html.escape(f"{meta.get('client', 'Report')} - {meta.get('report_title', 'Findings Report')}")
    full_html = build_full_html(doc_title, css_text, override_css, cover_html, toc_html, body_html)

    out_dir = Path(args.out).resolve() if args.out else report_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / f"{report_path.stem}.html"
    pdf_path = out_dir / f"{report_path.stem}.pdf"
    html_path.write_text(full_html, encoding="utf-8", newline="\n")
    print(f"HTML written: {html_path} (theme: {theme_name}, page_size: {page_size}, findings: {counts})")

    if args.html_only:
        return

    ok, eng_kind, engine_label, err = export_pdf(html_path, pdf_path)
    if not ok:
        print(f"PDF auto-export skipped ({engine_label}): {err}")
        print(f"Open {html_path} in any browser and use Print -> Save as PDF (enable Background graphics).")
        return

    # Progressive enhancement: 2-3 pass TOC page number resolution under Edge/Chrome when pypdf exists
    toc_passes = 1
    if eng_kind == "browser" and toc:
        prev_map = None
        for _ in range(2):
            page_map = locate_toc_pages(pdf_path, toc)
            if not page_map or page_map == prev_map:
                break
            prev_map = page_map
            toc_html = build_toc(toc, page_map=page_map)
            full_html = build_full_html(doc_title, css_text, override_css, cover_html, toc_html, body_html)
            html_path.write_text(full_html, encoding="utf-8", newline="\n")
            ok2, _, _, _ = export_pdf(html_path, pdf_path)
            if not ok2:
                break
            toc_passes += 1

    pass_note = f", TOC resolved in {toc_passes} passes" if toc_passes > 1 else ""
    print(f"PDF written:  {pdf_path} (via {engine_label}{pass_note})")

    # Progressive enhancement: Visual QA 4-column contact sheet when PyMuPDF + Pillow exist
    if not args.no_qa:
        qa_png, qa_msg = generate_qa_contact_sheet(pdf_path, out_dir, report_path.stem)
        if qa_png:
            print(f"QA sheet:     {qa_png} ({qa_msg})")
        elif args.qa:
            print(f"QA skipped:   {qa_msg}")


if __name__ == "__main__":
    main()
