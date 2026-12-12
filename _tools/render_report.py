#!/usr/bin/env python3
"""Render a Markdown Commercial Penetration Test Report into styled print-ready HTML and PDF.

Zero external Python dependencies (standard library only). Automatically exports PDF
when Microsoft Edge, Google Chrome, Chromium, or WeasyPrint is installed; otherwise
writes self-contained print-ready HTML ready for browser Print -> Save as PDF.

Usage:
    python _tools/render_report.py <report.md> [--theme NAME] [--out DIR] [--html-only]
    python _tools/render_report.py --list-themes
"""
import argparse
import base64
import html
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

SECTION_BREAK_H1 = {
    "assessment overview",
    "finding severity ratings",
    "scope",
    "executive summary",
    "vulnerability summary & report card",
    "technical findings",
    "conclusion & next steps",
}

SEV_CLASS = {
    "critical": "sev-cell-critical",
    "high": "sev-cell-high",
    "medium": "sev-cell-medium",
    "low": "sev-cell-low",
    "informational": "sev-cell-info",
    "info": "sev-cell-info",
}


def list_available_themes():
    themes = {}
    for base, source in [(BUILTIN_THEMES, "built-in"), (USER_THEMES, "custom")]:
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
    }
    for key, pat in patterns.items():
        m = re.search(pat, body)
        if m and m.group(1).strip():
            defaults[key] = m.group(1).strip()
    return defaults


def slugify(text):
    s = re.sub(r"[^a-zA-Z0-9\s-]", "", text).strip().lower()
    return re.sub(r"[\s-]+", "-", s) or "section"


def resolve_image_src(src, base_dir):
    if re.match(r"^(https?:|data:|file:)", src):
        return src
    candidate = Path(src)
    if not candidate.is_absolute():
        candidate = (base_dir / src).resolve()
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

    # Images ![alt](src)
    images = []
    def save_img(m):
        alt = html.escape(m.group(1), quote=True)
        src = resolve_image_src(m.group(2).strip(), base_dir)
        images.append(f'<img src="{src}" alt="{alt}">')
        return f"\x00IMG{len(images) - 1}\x00"
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", save_img, text)

    # Links [label](url)
    links = []
    def save_link(m):
        label = html.escape(m.group(1))
        href = html.escape(m.group(2).strip(), quote=True)
        links.append(f'<a href="{href}">{label}</a>')
        return f"\x00LNK{len(links) - 1}\x00"
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", save_link, text)

    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = text.replace(sentinel, "<br>")

    for i, tag in enumerate(links):
        text = text.replace(f"\x00LNK{i}\x00", tag)
    for i, tag in enumerate(images):
        text = text.replace(f"\x00IMG{i}\x00", tag)
    for i, tag in enumerate(code_spans):
        text = text.replace(f"\x00CODE{i}\x00", tag)
    return text


def count_findings(body):
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0, "Informational": 0}
    for m in re.finditer(r"^###\s+Finding\b.*\((Critical|High|Medium|Low|Informational|Info)\)\s*$", body, re.M | re.I):
        sev = m.group(1).capitalize()
        if sev == "Info":
            sev = "Informational"
        counts[sev] += 1
    return counts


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


def parse_table(lines, start, base_dir, after_finding):
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
        cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        rows.append(cells)
        i += 1
    if len(rows) < 2 or not all(re.match(r"^:?-{2,}:?$", c) for c in rows[1]):
        return None, start

    header = rows[0]
    body_rows = rows[2:]
    is_meta = after_finding and len(header) == 2 and header[0].lower() in {"field", "attribute", "property"}
    tbl_class = ' class="finding-meta-table"' if is_meta else ""
    out = [f"<table{tbl_class}>", "<thead><tr>"]
    for h in header:
        out.append(f"<th>{render_inline(h, base_dir)}</th>")
    out.append("</tr></thead><tbody>")

    for r in body_rows:
        out.append("<tr>")
        for idx, c in enumerate(r):
            cls = ""
            if not is_meta:
                low = c.strip().lower()
                if low in SEV_CLASS:
                    cls = f' class="{SEV_CLASS[low]}"'
            out.append(f"<td{cls}>{render_inline(c, base_dir)}</td>")
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), i


def markdown_to_html(body, base_dir, counts):
    lines = body.splitlines()
    out = []
    toc = []
    slug_seen = {}
    i = 0
    after_finding = False

    def unique_slug(title):
        base = slugify(title)
        n = slug_seen.get(base, 0)
        slug_seen[base] = n + 1
        return f"{base}-{n}" if n else base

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

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(code_lines))}</code></pre>")
            after_finding = False
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$|^\*{3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Heading
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            title_raw = hm.group(2).strip()
            sid = unique_slug(title_raw)
            cls = ""
            if lvl == 1 and title_raw.lower() in SECTION_BREAK_H1:
                cls = ' class="section-break"'
            elif lvl == 3 and title_raw.lower().startswith("finding "):
                cls = ' class="finding-heading"'
                after_finding = True
            else:
                after_finding = False
            if lvl <= 3:
                toc.append((lvl, sid, title_raw))
            out.append(f'<h{lvl} id="{sid}"{cls}>{render_inline(title_raw, base_dir)}</h{lvl}>')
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

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                item_txt = re.sub(r"^\s*[-*]\s+", "", lines[i])
                items.append(f"<li>{render_inline(item_txt, base_dir)}</li>")
                i += 1
            out.append("<ul>\n" + "\n".join(items) + "\n</ul>")
            after_finding = False
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                item_txt = re.sub(r"^\s*\d+\.\s+", "", lines[i])
                items.append(f"<li>{render_inline(item_txt, base_dir)}</li>")
                i += 1
            out.append("<ol>\n" + "\n".join(items) + "\n</ol>")
            after_finding = False
            continue

        # Paragraph
        para = []
        while i < len(lines):
            s = lines[i].strip()
            if not s or s.startswith(("#", "```", ">", "|")) or re.match(r"^[-*]\s+|^\d+\.\s+|^-{3,}$", s):
                break
            para.append(s)
            i += 1
        out.append(f"<p>{render_inline(' '.join(para), base_dir)}</p>")
        after_finding = False

    return "\n".join(out), toc


def build_cover(meta, base_dir):
    logo_html = ""
    if meta.get("logo"):
        src = resolve_image_src(meta["logo"], base_dir)
        logo_html = f'<div class="cover-logo"><img src="{src}" alt="Logo"></div>'

    client = html.escape(meta.get("client") or "Client Organization")
    title = html.escape(meta.get("report_title") or "Security Assessment Findings Report")
    atype = html.escape(meta.get("assessment_type") or "")
    classification = html.escape(meta.get("classification") or "BUSINESS CONFIDENTIAL")
    date = html.escape(meta.get("date") or "")
    project = html.escape(meta.get("project") or meta.get("client") or "")
    version = html.escape(meta.get("version") or "1.0")
    org = html.escape(meta.get("assessor_org") or "")

    subtitle = f'<div class="cover-subtitle">{atype}</div>' if atype else ""
    meta_lines = []
    if date:
        meta_lines.append(f"Date: {date}")
    if project:
        meta_lines.append(f"Project: {project}")
    if org:
        meta_lines.append(f"Prepared by: {org}")
    meta_lines.append(f"Version: {version}")

    return (
        '<section class="cover-page">\n'
        f'  <div>{logo_html}\n'
        '    <div class="cover-center">\n'
        f'      <div class="cover-client">{client}</div>\n'
        f'      <div class="cover-title">{title}</div>\n'
        f'      {subtitle}\n'
        '    </div>\n'
        '  </div>\n'
        f'  <div class="cover-classification">{classification}</div>\n'
        f'  <div class="cover-meta">{"<br>".join(meta_lines)}</div>\n'
        '</section>'
    )


def build_toc(toc):
    items = []
    for lvl, sid, title in toc:
        items.append(
            f'  <li class="toc-item toc-h{lvl}">'
            f'<a href="#{sid}">{html.escape(title)}</a>'
            '<span class="toc-dots"></span></li>'
        )
    return (
        '<section class="toc-page">\n'
        '  <div class="toc-title">Table of Contents</div>\n'
        '  <ul class="toc-list">\n'
        + "\n".join(items)
        + "\n  </ul>\n</section>"
    )


def find_pdf_engine():
    wp = shutil.which("weasyprint")
    if wp:
        return ("weasyprint", wp)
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
        try:
            res = subprocess.run([binary, str(html_path), str(pdf_path)], capture_output=True, text=True, timeout=30)
            return res.returncode == 0, f"weasyprint ({binary})", res.stderr.strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            return False, f"weasyprint ({binary})", str(exc)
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
                return (res.returncode == 0 and pdf_path.is_file()), f"headless browser ({binary})", res.stderr.strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            return False, f"headless browser ({binary})", f"Timed out or blocked in current environment ({exc})"
    return False, "none", "No local Edge/Chrome/WeasyPrint binary detected."


def main():
    parser = argparse.ArgumentParser(description="Render Markdown pentest report to styled HTML & PDF.")
    parser.add_argument("report", nargs="?", help="Path to pentest-report.md")
    parser.add_argument("--theme", help="Theme name (overrides frontmatter & setup/profile.md)")
    parser.add_argument("--out", help="Output directory (defaults to report's folder)")
    parser.add_argument("--html-only", action="store_true", help="Generate HTML only without PDF export")
    parser.add_argument("--list-themes", action="store_true", help="List available built-in and custom themes")
    args = parser.parse_args()

    themes = list_available_themes()
    if args.list_themes:
        for name, (path, src) in themes.items():
            print(f"- {name} ({src}): {path}")
        return

    if not args.report:
        parser.error("Provide a report path or --list-themes.")

    report_path = Path(args.report).resolve()
    if not report_path.is_file():
        sys.exit(f"Report not found: {report_path}")

    profile_defaults = load_profile_defaults()
    fm, body = parse_frontmatter(report_path.read_text(encoding="utf-8-sig", errors="replace"))
    meta = {**profile_defaults, **{k: v for k, v in fm.items() if v != ""}}

    theme_name = args.theme or meta.get("theme") or "corporate-classic"
    if theme_name not in themes:
        sys.exit(f"Unknown theme '{theme_name}'. Available: {', '.join(themes.keys())}")

    css_text = themes[theme_name][0].read_text(encoding="utf-8")
    overrides = []
    if meta.get("primary_color"):
        overrides.append(f"  --primary-color: {meta['primary_color']};")
    if meta.get("accent_color"):
        overrides.append(f"  --accent-color: {meta['accent_color']};")
    client_css = (meta.get("client") or "Security Assessment").replace('"', "'")
    class_css = (meta.get("classification") or "BUSINESS CONFIDENTIAL").replace('"', "'")
    overrides.append(f'  --footer-client: "{client_css}";')
    overrides.append(f'  --footer-classification: "{class_css}";')
    override_css = ":root {\n" + "\n".join(overrides) + "\n}\n"

    counts = count_findings(body)
    body_html, toc = markdown_to_html(body, report_path.parent, counts)
    cover_html = build_cover(meta, report_path.parent)
    toc_html = build_toc(toc)

    doc_title = html.escape(f"{meta.get('client', 'Report')} - {meta.get('report_title', 'Findings Report')}")
    full_html = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        "  <meta charset=\"utf-8\">\n"
        f"  <title>{doc_title}</title>\n"
        f"  <style>\n{css_text}\n{override_css}  </style>\n"
        "</head>\n<body>\n"
        '  <main class="report-container">\n'
        f"{cover_html}\n{toc_html}\n{body_html}\n"
        "  </main>\n</body>\n</html>\n"
    )

    out_dir = Path(args.out).resolve() if args.out else report_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / f"{report_path.stem}.html"
    pdf_path = out_dir / f"{report_path.stem}.pdf"
    html_path.write_text(full_html, encoding="utf-8", newline="\n")
    print(f"HTML written: {html_path} (theme: {theme_name}, findings: {counts})")

    if args.html_only:
        return

    ok, engine, err = export_pdf(html_path, pdf_path)
    if ok:
        print(f"PDF written:  {pdf_path} (via {engine})")
    else:
        print(f"PDF auto-export skipped ({engine}): {err}")
        print(f"Open {html_path} in any browser and use Print -> Save as PDF (enable Background graphics).")


if __name__ == "__main__":
    main()
