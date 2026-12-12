#!/usr/bin/env python3
"""Anti-slop, evidence hygiene, and copy-paste drift linter for security writing.

Zero external Python dependencies (standard library only). Enforces rules from
`_shared/anti-slop-guide.md`, `_shared/writeup-standard.md`, and
`_shared/reputable-sources.md`.

Exit codes:
    0 - No FAIL findings (WARNs may be present unless --strict is set)
    1 - One or more FAIL findings (or WARNs under --strict)

Usage:
    python _tools/check_writing.py <file.md> [--mode walkthrough|report|reference] [--strict]
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCES = ROOT / "_shared" / "reputable-sources.md"
DEFAULT_CUSTOM_SOURCES = ROOT / "setup" / "custom-sources.md"

# Hard-fail patterns in prose (outside code blocks and inline code)
SPECULATIVE_REPORT_PATTERNS = [
    (re.compile(r"\bcould potentially\b", re.I), "Speculative phrasing ('could potentially'); state proven impact only."),
    (re.compile(r"\bmight potentially\b", re.I), "Speculative phrasing ('might potentially'); state proven impact only."),
    (re.compile(r"\bmay potentially\b", re.I), "Speculative phrasing ('may potentially'); state proven impact only."),
    (re.compile(r"\bcould allow an attacker\b", re.I), "Speculative impact ('could allow an attacker'); use proven wording ('allowed the assessor to') or document under Test Boundary."),
    (re.compile(r"\bmight allow an attacker\b", re.I), "Speculative impact ('might allow an attacker'); state proven impact only."),
    (re.compile(r"\bin theory\b|\btheoretically\b", re.I), "Speculative phrasing ('in theory'/'theoretically'); document untested paths under Test Boundary."),
]

CHATBOT_META_PATTERNS = [
    (re.compile(r"\bcertainly!", re.I), "Chatbot meta-opener ('Certainly!')."),
    (re.compile(r"\bgreat question!", re.I), "Chatbot meta-opener ('Great question!')."),
    (re.compile(r"\blet'?s break this down step by step\b", re.I), "Chatbot meta-commentary ('Let's break this down step by step')."),
    (re.compile(r"\bas an ai\b", re.I), "Chatbot leakage ('As an AI')."),
    (re.compile(r"\bi hope this helps!", re.I), "Chatbot sign-off ('I hope this helps!')."),
    (re.compile(r"utm_source=|:contentReference\[", re.I), "AI tool URL tracking or citation artifact."),
]

PLACEHOLDER_PATTERNS = [
    (re.compile(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER)\b"), "Leftover placeholder token (TODO/TBD/FIXME/PLACEHOLDER)."),
    (re.compile(r"\[INSERT\b[^\]]*\]", re.I), "Leftover '[INSERT ...]' placeholder."),
    (re.compile(r"\[VERIFY-SOURCE\]"), "Unresolved '[VERIFY-SOURCE]' citation marker; verify URL live before finalizing."),
]

ANGLE_PLACEHOLDER_RE = re.compile(
    r"<(?:Target|Client|Project|Platform|Finding|Your|Assessor|Org|Start Date|End Date|Date|Tool|Weakness|Category|URL|TARGET_IP|SLUG|Lesson|Observed|Systemic|Concrete|Clear|Summary|One-line)[^>]{0,60}>",
    re.I,
)
FM_ANGLE_PLACEHOLDER_RE = re.compile(r"<[A-Za-z][^>\r\n]{0,60}>")
FM_DATE_PLACEHOLDER_RE = re.compile(r"\bYYYY-MM-DD\b")

UNREDACTED_FLAG_RE = re.compile(r"\b(?:HTB|THM|HSM|CTF|FLAG)\{[^}\r\n]{4,}\}")

# Soft-warn AI style tells
TIER1A_WORDS = [
    "delve", "delves", "delved", "delving",
    "tapestry", "pivotal", "paramount", "testament", "beacon",
    "unleash", "unleashes", "unleashed", "revolutionize", "revolutionizes",
    "game-changer", "multifaceted", "embark", "embarks", "embarking",
    "landscape",
]
TIER1A_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in TIER1A_WORDS) + r")\b", re.I)
REALM_RE = re.compile(r"\brealm\b", re.I)
REALM_TECH_CONTEXT_RE = re.compile(r"\b(?:kerberos|krb5|kdc|tgt|tgs|domain|ldap|active directory|ntlm|spn|fqdn|http|auth)\b", re.I)

TIER1B_PHRASES = [
    (re.compile(r"\bin order to\b", re.I), "Wordy filler ('in order to'); prefer 'to'."),
    (re.compile(r"\bdue to the fact that\b", re.I), "Wordy filler ('due to the fact that'); prefer 'because'."),
    (re.compile(r"\bit is important to note\b", re.I), "Throat-clearing ('it is important to note'); state the fact directly."),
    (re.compile(r"\bit is worth noting\b|\bworth noting that\b", re.I), "Throat-clearing ('it is worth noting'); state the fact directly."),
    (re.compile(r"\bneedless to say\b", re.I), "Filler phrase ('needless to say'); cut it."),
    (re.compile(r"\bat its core\b", re.I), "AI framing cliché ('at its core'); cut it."),
    (re.compile(r"\bmake no mistake\b", re.I), "AI framing cliché ('make no mistake'); cut it."),
    (re.compile(r"\bhere'?s the thing\b", re.I), "AI opener cliché ('here's the thing'); cut it."),
    (re.compile(r"\blet that sink in\b", re.I), "AI dramatic cliché ('let that sink in'); cut it."),
    (re.compile(r"\bin today'?s\b", re.I), "AI cliché opener ('in today's ...'); cut it."),
    (re.compile(r"\bserves as a (?:stark )?reminder\b", re.I), "Importance inflation ('serves as a reminder'); state concrete risk."),
    (re.compile(r"\bunderscores the (?:critical |crucial )?importance\b", re.I), "Importance inflation ('underscores the importance'); state concrete risk."),
    (re.compile(r"\butilize(?:s|d|ing)?\b", re.I), "Pompous verb ('utilize'); prefer 'use'."),
    (re.compile(r"\bleverage(?:s|d|ing)?\b", re.I), "Overused AI verb ('leverage'); prefer 'use' or 'abuse'."),
]

STRUCTURAL_TELLS = [
    (
        re.compile(r"\bit(?:'s| is) not (?:just |merely |simply |only )[^.!?]{3,60}[,;:]\s*it(?:'s| is)\b", re.I),
        "Negative parallelism ('It is not just X, it is Y'); state the point directly.",
    ),
    (
        re.compile(r"\bnot just [^.!?]{2,40},\s*but (?:also )?", re.I),
        "Binary contrast ('not just X, but Y'); simplify to a direct statement.",
    ),
    (
        re.compile(r"^\s*(?:Overall|In conclusion|In summary|Ultimately|To summarize),", re.I),
        "Compulsive summary opener; cut the transition and state the takeaway directly.",
    ),
]

TIER2_WATCH = {
    "comprehensive", "robust", "seamless", "seamlessly", "streamline", "streamlined",
    "enhance", "enhances", "enhanced", "elevate", "nuanced", "holistic",
    "actionable", "cutting-edge", "dynamic", "imperative",
    "notably", "furthermore", "moreover", "additionally",
}
TIER2_RE = re.compile(r"\b(" + "|".join(sorted(TIER2_WATCH)) + r")\b", re.I)

IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
USER_FLAG_RE = re.compile(r"(?:^|[\s`'\"(])(?:-u|--user(?:name)?)\s+['\"`]?([A-Za-z0-9._\\@$-]+)['\"`]?")
URL_RE = re.compile(r"https?://[^\s\)\]>\"']+")
FOOTNOTE_RE = re.compile(r"\[\^[A-Za-z0-9_-]+\]")


def strip_yaml_comment(value):
    in_single = False
    in_double = False
    for idx, ch in enumerate(value):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double and (idx == 0 or value[idx - 1].isspace()):
            return value[:idx].strip()
    return value.strip()


def parse_frontmatter(text):
    meta = {}
    fm_lines = []
    body_start_line = 1
    if text.startswith("---"):
        lines = text.splitlines()
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                for fm_idx in range(1, idx):
                    raw_line = lines[fm_idx]
                    fm_lines.append((fm_idx + 1, raw_line))
                    cleaned = strip_yaml_comment(raw_line.strip())
                    m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", cleaned)
                    if m:
                        meta[m.group(1).strip()] = m.group(2).strip().strip("\"'")
                body_start_line = idx + 2
                return meta, fm_lines, lines[idx + 1:], body_start_line
    return meta, fm_lines, text.splitlines(), 1


def detect_mode(path, meta):
    ftype = meta.get("type", "").lower()
    name = path.name.lower()
    if ftype == "pentest-report" or re.search(r"(?:pentest|findings)[\s_-]+report", name):
        return "report"
    if ftype in {"methodology", "cheatsheet"}:
        return "reference"
    return "walkthrough"


def strip_inline_code_and_urls(line):
    cleaned = re.sub(r"`[^`]*`", " ", line)
    cleaned = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", cleaned)
    cleaned = URL_RE.sub(" ", cleaned)
    return cleaned


def parse_url_rule(url):
    try:
        parsed = urlparse(url)
    except ValueError:
        return "", ""
    host = (parsed.hostname or "").lower().strip(".")
    if host.startswith("www."):
        host = host[4:]
    path = (parsed.path or "").rstrip("/").lower()
    return host, path


def normalize_host(url):
    host, _ = parse_url_rule(url)
    return host


def _parse_sources_file(sources_path):
    allowed = set()
    blocked = set()  # set of (host, path_prefix) tuples
    if not sources_path or not sources_path.is_file():
        return allowed, blocked
    text = sources_path.read_text(encoding="utf-8-sig", errors="replace")
    # Strip HTML comments so example snippets aren't parsed
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    section = None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            low = s.lower()
            if "tier 1" in low or "tier 2" in low or "custom" in low:
                section = "allowed"
            elif "excluded" in low or "blocklist" in low:
                section = "blocked"
            else:
                section = None
            continue
        if section in {"allowed", "blocked"}:
            for url in URL_RE.findall(s):
                host, path = parse_url_rule(url)
                if not host:
                    continue
                if section == "allowed":
                    allowed.add(host)
                else:
                    blocked.add((host, path))
    return allowed, blocked


def load_sources_registry(sources_path, custom_sources_path=None):
    allowed, blocked = _parse_sources_file(sources_path)
    if custom_sources_path and custom_sources_path.is_file():
        c_allowed, c_blocked = _parse_sources_file(custom_sources_path)
        allowed.update(c_allowed)
        # Allow a user's explicit custom allowlist entry to override a domain-wide blocklist rule
        blocked = {rule for rule in blocked if not (rule[1] == "" and rule[0] in c_allowed)}
        blocked.update(c_blocked)
    return allowed, blocked


def host_matches(host, domain_set):
    for d in domain_set:
        if host == d or host.endswith("." + d):
            return True
    return False


def url_matches_blocklist(url, blocked_rules):
    host, path = parse_url_rule(url)
    if not host:
        return False
    for b_host, b_path in blocked_rules:
        if host == b_host or host.endswith("." + b_host):
            if not b_path:
                return True
            if path == b_path or path.startswith(b_path + "/"):
                return True
    return False


def split_sentences(text):
    # Remove Markdown formatting markers for word counting
    clean = re.sub(r"[*_~#]+", "", text)
    clean = re.sub(r"\s+", " ", clean).strip()
    if not clean:
        return []
    # Avoid splitting on common abbreviations or decimals
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", clean)
    return [p.strip() for p in parts if p.strip()]


def word_count(text):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'_-]*", text))


def valid_ipv4(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    try:
        nums = [int(p) for p in parts]
    except ValueError:
        return False
    if any(n < 0 or n > 255 for n in nums):
        return False
    if ip in {"127.0.0.1", "0.0.0.0", "255.255.255.255"}:
        return False
    return True


def check_document(path, mode, sources_path, target_ip=None, custom_sources_path=None):
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    meta, fm_lines, lines, start_lineno = parse_frontmatter(raw)
    if not mode:
        mode = detect_mode(path, meta)

    allowed_domains, blocked_rules = load_sources_registry(sources_path, custom_sources_path)
    findings = []  # list of (severity, lineno, category, message)

    # Check YAML frontmatter for unredacted flags and unfilled template placeholders
    for fm_lineno, fm_raw in fm_lines:
        for fm_flag in UNREDACTED_FLAG_RE.finditer(fm_raw):
            val = fm_flag.group(0)
            if not re.search(r"\bREDACTED\b|\bEXAMPLE\b|\.\.\.", val, re.I):
                findings.append(("FAIL", fm_lineno, "unredacted-flag", f"Possible unredacted flag found in frontmatter: '{val}'."))
        cleaned_fm = strip_yaml_comment(fm_raw.strip())
        if not cleaned_fm:
            continue
        for pat, msg in PLACEHOLDER_PATTERNS:
            if pat.search(cleaned_fm):
                findings.append(("FAIL", fm_lineno, "placeholder", f"Frontmatter: {msg}"))
        if mode in {"walkthrough", "report"}:
            am = FM_ANGLE_PLACEHOLDER_RE.search(cleaned_fm)
            if am:
                findings.append(("FAIL", fm_lineno, "placeholder", f"Unfilled frontmatter placeholder '{am.group(0)}'."))
            dm = FM_DATE_PLACEHOLDER_RE.search(cleaned_fm)
            if dm:
                findings.append(("FAIL", fm_lineno, "placeholder", "Unfilled frontmatter date placeholder 'YYYY-MM-DD'."))

    in_code = False
    code_fence = ""
    current_code_lines = []
    last_code_block = None  # (start_line, text)

    in_breakdown = False
    breakdown_cmd_ips = set()
    breakdown_cmd_users = set()

    in_references = False
    in_remediation = False

    para_lines = []
    para_start = start_lineno

    def flush_paragraph():
        nonlocal para_lines
        if not para_lines:
            return
        para_text = " ".join(para_lines)
        clean_para = strip_inline_code_and_urls(para_text)

        # Tier 2 cluster watch words (2+ distinct or total hits in same paragraph)
        t2_hits = [m.group(1).lower() for m in TIER2_RE.finditer(clean_para)]
        if len(t2_hits) >= 2:
            uniq = ", ".join(sorted(set(t2_hits)))
            findings.append((
                "WARN",
                para_start,
                "ai-cluster",
                f"Cluster of {len(t2_hits)} AI watch words in one paragraph ({uniq}).",
            ))

        # ASD-STE100 descriptive sentence length check (report mode only)
        if mode == "report":
            for sent in split_sentences(clean_para):
                wc = word_count(sent)
                if wc > 25:
                    snippet = sent[:70] + ("..." if len(sent) > 70 else "")
                    findings.append((
                        "WARN",
                        para_start,
                        "ste100-length",
                        f"Descriptive sentence has {wc} words (ASD-STE100 target <=25): \"{snippet}\"",
                    ))
        para_lines = []

    for offset, line in enumerate(lines):
        lineno = start_lineno + offset
        stripped = line.strip()

        # Check unredacted flags EVERYWHERE (including inside code blocks)
        for fm in UNREDACTED_FLAG_RE.finditer(line):
            val = fm.group(0)
            if not re.search(r"\bREDACTED\b|\bEXAMPLE\b|\.\.\.", val, re.I):
                findings.append(("FAIL", lineno, "unredacted-flag", f"Possible unredacted flag found: '{val}'."))

        # Track fenced code blocks
        fence_m = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence_m:
            flush_paragraph()
            if not in_code:
                in_code = True
                code_fence = fence_m.group(1)[0]
                current_code_lines = []
                in_breakdown = False
            elif stripped[0] == code_fence:
                in_code = False
                last_code_block = (lineno, "\n".join(current_code_lines))
                current_code_lines = []
            continue

        if in_code:
            current_code_lines.append(line)
            continue

        # Blank line ends paragraph and Command Breakdown block
        if not stripped:
            flush_paragraph()
            if in_breakdown and offset > 0 and lines[offset - 1].strip().startswith("-"):
                in_breakdown = False
            continue

        # HTML comment or Chirpy attribute line like {: .prompt-info } or <link ...>
        if stripped.startswith("<!--") or stripped.startswith("{:") or stripped.startswith("<link "):
            flush_paragraph()
            continue

        # Track sections
        if stripped.startswith("#"):
            flush_paragraph()
            in_breakdown = False
            low_h = stripped.lstrip("#").strip().lower()
            if re.match(r"^##\s+", stripped):
                in_references = ("reference" in low_h)
            if re.match(r"^#{3,4}\s+", stripped):
                in_remediation = ("remediation" in low_h or "recommendation" in low_h)
            elif re.match(r"^#{1,2}\s+", stripped):
                in_remediation = False

        # Detect start of Command Breakdown block
        if re.match(r"^(?:Command Breakdown|Breakdown of the command):$", stripped, re.I):
            flush_paragraph()
            in_breakdown = True
            breakdown_cmd_ips = set()
            breakdown_cmd_users = set()
            if last_code_block:
                cmd_text = last_code_block[1]
                breakdown_cmd_ips = {ip for ip in IPV4_RE.findall(cmd_text) if valid_ipv4(ip)}
                breakdown_cmd_users = {u.lower() for u in USER_FLAG_RE.findall(cmd_text)}
            continue

        # Command Breakdown drift & brevity checks
        if in_breakdown and re.match(r"^[-*]\s+", stripped):
            bullet_ips = {ip for ip in IPV4_RE.findall(stripped) if valid_ipv4(ip)}
            for bip in sorted(bullet_ips):
                if breakdown_cmd_ips:
                    if bip not in breakdown_cmd_ips:
                        extra = f" and differs from --target-ip '{target_ip}'" if target_ip and bip != target_ip else ""
                        findings.append((
                            "WARN",
                            lineno,
                            "copy-paste-drift",
                            f"IP '{bip}' in Command Breakdown does not appear in preceding command ({', '.join(sorted(breakdown_cmd_ips))}){extra}.",
                        ))
                elif target_ip and bip != target_ip:
                    findings.append((
                        "WARN",
                        lineno,
                        "copy-paste-drift",
                        f"IP '{bip}' in Command Breakdown differs from --target-ip '{target_ip}'.",
                    ))
            bullet_users = {u.lower() for u in USER_FLAG_RE.findall(stripped)}
            if breakdown_cmd_users and bullet_users:
                for bu in sorted(bullet_users):
                    if bu not in breakdown_cmd_users:
                        findings.append((
                            "WARN",
                            lineno,
                            "copy-paste-drift",
                            f"Username '{bu}' in Command Breakdown differs from preceding command ({', '.join(sorted(breakdown_cmd_users))}).",
                        ))

            # Procedural bullet brevity (ASD-STE100 <=20 words in explanation portion)
            expl = re.sub(r"^[-*]\s+`[^`]+`\s*:\s*", "", stripped)
            expl_clean = strip_inline_code_and_urls(expl)
            wc = word_count(expl_clean)
            if wc > 20:
                findings.append((
                    "WARN",
                    lineno,
                    "ste100-length",
                    f"Command Breakdown bullet has {wc} words (ASD-STE100 procedural target <=20).",
                ))
        elif in_breakdown and not re.match(r"^[-*]\s+", stripped):
            in_breakdown = False

        # Check source domains in References (and blocklisted links anywhere in walkthrough)
        if mode == "walkthrough":
            for url in URL_RE.findall(line):
                host = normalize_host(url)
                if not host:
                    continue
                if blocked_rules and url_matches_blocklist(url, blocked_rules):
                    findings.append((
                        "FAIL",
                        lineno,
                        "blocked-source",
                        f"Blocklisted source '{host}' ({url}); replace with a Tier 1/Tier 2 source from _shared/reputable-sources.md.",
                    ))
                elif in_references and allowed_domains and not host_matches(host, allowed_domains):
                    findings.append((
                        "WARN",
                        lineno,
                        "unlisted-source",
                        f"Domain '{host}' in References is not listed in _shared/reputable-sources.md (or setup/custom-sources.md); verify reputability or add it.",
                    ))

            # Footnote syntax check (avoid [^1] in walkthroughs unless the marker is a redaction tag)
            for fn in FOOTNOTE_RE.findall(strip_inline_code_and_urls(line)):
                if "REDACTED" not in fn.upper():
                    findings.append((
                        "WARN",
                        lineno,
                        "footnote-style",
                        f"Markdown footnote '{fn}' found; walkthrough style prefers inline links + ## References.",
                    ))

        # Strip inline code and URLs for prose checks
        prose = strip_inline_code_and_urls(line)

        # Hard FAIL: Em-dash
        if "\u2014" in prose:
            findings.append(("FAIL", lineno, "em-dash", "Em-dash ('—') found; replace with comma, colon, parentheses, or split sentence."))

        # Hard FAIL: Placeholders
        for pat, msg in PLACEHOLDER_PATTERNS:
            if pat.search(prose):
                findings.append(("FAIL", lineno, "placeholder", msg))

        if mode in {"walkthrough", "report"}:
            # Check raw line without inline code for template placeholders like <Target Name>
            no_code = re.sub(r"`[^`]*`", "", line)
            am = ANGLE_PLACEHOLDER_RE.search(no_code)
            if am:
                findings.append(("FAIL", lineno, "placeholder", f"Unfilled template placeholder '{am.group(0)}'."))

        # Hard FAIL: Speculative report language
        if mode == "report":
            for pat, msg in SPECULATIVE_REPORT_PATTERNS:
                if pat.search(prose):
                    findings.append(("FAIL", lineno, "speculative-report", msg))

        # Hard FAIL: Chatbot leakage / meta-openers
        for pat, msg in CHATBOT_META_PATTERNS:
            if pat.search(prose):
                findings.append(("FAIL", lineno, "chatbot-leak", msg))

        # Soft WARN: Tier 1A AI frequency markers
        for m in TIER1A_RE.finditer(prose):
            findings.append(("WARN", lineno, "ai-vocab", f"AI frequency marker '{m.group(1)}'; replace with plainer concrete wording."))
        if REALM_RE.search(prose) and not REALM_TECH_CONTEXT_RE.search(line):
            findings.append(("WARN", lineno, "ai-vocab", "Abstract AI word 'realm' (outside Kerberos/auth context); use 'environment' or 'scope'."))

        # Soft WARN: Tier 1B phrases
        for pat, msg in TIER1B_PHRASES:
            if pat.search(prose):
                findings.append(("WARN", lineno, "ai-phrase", msg))

        # Soft WARN: Structural tells
        for pat, msg in STRUCTURAL_TELLS:
            if pat.search(prose):
                findings.append(("WARN", lineno, "ai-structure", msg))

        # Soft WARN: Procedural list item length in Remediation or Reference notes
        if (in_remediation and mode == "report") or mode == "reference":
            if re.match(r"^(?:[-*]|\d+\.)\s+", stripped):
                item_clean = re.sub(r"^(?:[-*]|\d+\.)\s+", "", prose)
                wc = word_count(item_clean)
                if wc > 20:
                    findings.append((
                        "WARN",
                        lineno,
                        "ste100-length",
                        f"Procedural step has {wc} words (ASD-STE100 target <=20); split into shorter steps.",
                    ))

        # Accumulate narrative paragraph lines (exclude headings, tables, lists, images, hr)
        is_structural = (
            stripped.startswith(("#", "|", ">", "![", "<embed", "<div"))
            or re.match(r"^(?:[-*]|\d+\.)\s+", stripped)
            or re.match(r"^-{3,}$|^\*{3,}$", stripped)
            or re.match(r"^_[^_]+_$", stripped)
        )
        if is_structural:
            flush_paragraph()
        else:
            if not para_lines:
                para_start = lineno
            para_lines.append(stripped)

    flush_paragraph()
    return mode, findings


def main():
    parser = argparse.ArgumentParser(description="Check security drafts for AI slop, evidence hygiene, and copy-paste drift.")
    parser.add_argument("files", nargs="+", help="Markdown file(s) to check")
    parser.add_argument("--mode", choices=["walkthrough", "report", "reference"], help="Override auto-detected mode")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as failures")
    parser.add_argument("--target-ip", help="Expected target IP for extra Command Breakdown drift checking")
    parser.add_argument("--sources", default=None, help="Path to reputable-sources.md (defaults to _shared/reputable-sources.md)")
    parser.add_argument("--custom-sources", default=None, help="Optional local overlay sources file (defaults to setup/custom-sources.md when using default --sources)")
    args = parser.parse_args()

    sources_path = Path(args.sources) if args.sources else DEFAULT_SOURCES
    if args.custom_sources is not None:
        custom_sources_path = Path(args.custom_sources) if args.custom_sources else None
    else:
        custom_sources_path = DEFAULT_CUSTOM_SOURCES if args.sources is None else None
    total_fail = 0
    total_warn = 0

    for f in args.files:
        p = Path(f)
        if not p.is_file():
            print(f"[FAIL] File not found: {p}")
            total_fail += 1
            continue

        detected_mode, findings = check_document(p, args.mode, sources_path, args.target_ip, custom_sources_path)
        fails = [x for x in findings if x[0] == "FAIL"]
        warns = [x for x in findings if x[0] == "WARN"]
        total_fail += len(fails)
        total_warn += len(warns)

        status = "PASS" if not fails and (not args.strict or not warns) else "FAIL"
        print(f"=== {p} (mode: {detected_mode}) -> {status} ({len(fails)} FAIL, {len(warns)} WARN) ===")
        for sev, lineno, cat, msg in sorted(findings, key=lambda x: (0 if x[0] == "FAIL" else 1, x[1])):
            print(f"  [{sev}] L{lineno} ({cat}): {msg}")

    if total_fail > 0 or (args.strict and total_warn > 0):
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
