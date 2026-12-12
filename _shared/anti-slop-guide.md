# Anti-Slop & Technical Writing Craft Guide

Distilled from seven writing-quality frameworks (`avoid-ai-writing`, `unslop`, `humanizer`, `stop-slop`, `Wikipedia:Signs_of_AI_writing`, `aircraft-manual-anti-slop`, and `ASD-STE100`) and tailored for offensive security documentation.

Use this guide to strip synthetic LLM prose while preserving authentic technical voice, factual precision, and readability.

---

## 1. Dual-Register Architecture

Apply different mechanical constraints depending on the deliverable so blog walkthroughs stay human and approachable while commercial reports and reference notes stay crisp and unambiguous.

| Register | Applies To | Core Standard |
|---|---|---|
| **Register A: Walkthrough Prose** | Blog walkthrough narrative (`walkthrough.md`), intro summaries, lessons learned | Full anti-slop pattern bans + natural varied sentence rhythm + personal voice from `setup/my-voice.md` |
| **Register B: Technical Precision (ASD-STE100)** | Pentest reports (`pentest-report.md`), remediations, command breakdowns, methodology notes (`02_methodology-builder`), cheat sheets (`03_cheatsheet-builder`) | All Register A bans + strict ASD-STE100 sentence caps, active/imperative voice, one-word-one-meaning, proven facts only |

---

## 2. Universal Anti-Slop Pattern Bans (All Registers)

### A. Hard Defects (Fix Immediately on Sight)
- **No em-dashes (`—`):** Replace with commas, parentheses, colons, or two shorter sentences.
- **No chatbot leakage or meta-openers:** Never write *"Certainly!"*, *"Great question!"*, *"Let's break this down step by step"*, *"In this section, we will explore..."*, *"I hope this helps!"* (Note: a brief natural closing sign-off in a personal blog is allowed only when explicitly defined in `setup/my-voice.md`).
- **No leftover placeholders or AI artifacts:** Never leave `TODO`, `TBD`, `PLACEHOLDER`, `[INSERT ...]`, unreplaced `<TARGET_IP>` placeholders in finalized lab write-ups, or `utm_source` / automated citation tags.
- **No speculative impact in reports:** Never write *"could potentially allow"*, *"might enable an attacker to"*, or *"in theory"*. State only what was demonstrated, and document untested paths under `Test Boundary`.

### B. Structural & Rhetorical AI Tells
Eliminate these synthetic patterns drawn from `Wikipedia:Signs_of_AI_writing`, `humanizer`, `stop-slop`, and `unslop`:

1. **Negative Parallelisms / Telegraphed Reversals:**
   - Avoid: *"It's not just a misconfiguration; it's a complete breakdown of trust."* / *"Not because X. Because Y."*
   - Fix: State what it actually is directly.
2. **Compulsive Rule of Three (Triplets):**
   - Avoid forcing every sentence into three adjectives or three abstract nouns (*"fast, scalable, and resilient"*, *"visibility, clarity, and control"*).
   - Fix: Use one concrete fact or the exact number of items that actually exist.
3. **Throat-Clearing & Filler Openers:**
   - Cut: *"Here's the thing:"*, *"It is important to note that"*, *"It is worth noting that"*, *"Needless to say"*, *"At its core"*, *"Fundamentally"*, *"Make no mistake"*, *"In today's evolving threat landscape"*.
   - Fix: Delete the opener and start with the factual claim.
4. **Importance & Symbolism Inflation:**
   - Cut: *"This represents a pivotal turning point"*, *"serves as a stark reminder"*, *"underscores the critical importance of"*.
   - Fix: Name the concrete consequence (e.g., *"Any authenticated domain user can request a Domain Admin certificate."*).
5. **False Ranges:**
   - Avoid fake spectrums (*"from simple misconfigurations to full-scale enterprise breaches"*).
   - Fix: Name the exact scope observed.
6. **False Agency & Hidden Actors:**
   - Avoid inanimate objects doing human verbs (*"the scan reveals a decision emerging"*, *"mistakes were made"*).
   - Fix: Name the actor (*"Nmap reported port 445 open"*, *"We ran Certipy"*, *"The application stores passwords in plaintext"*).
7. **Synonym Cycling:**
   - Do not rotate synonyms for the same object to sound varied (*"the target host" -> "the victim machine" -> "the compromised endpoint" -> "the remote server"* in one paragraph). Pick one clear term and keep it.
8. **Compulsive Section Summaries:**
   - Avoid wrapping every paragraph with *"Overall,"*, *"In summary,"*, or *"Ultimately,"* to restate what the reader just read.
9. **Metronomic Rhythm (Register A only):**
   - AI prose clusters every sentence around 15 to 25 words. In walkthrough prose, mix short direct observations (5 to 10 words) with longer explanatory sentences when explaining a mechanism.
10. **Formatting Overkill:**
    - Do not bold every third word or add gratuitous emoji headers. Follow the exact formatting habits in `setup/my-voice.md` or `_shared/writeup-standard.md`.

---

## 3. Tiered Word Replacement Table

Adapted from `avoid-ai-writing` and `ASD-STE100` for security writing:

### Tier 1A: Always Replace (Strong AI Frequency Markers)
| Avoid | Use Instead |
|---|---|
| delve / delve into | inspect, examine, check, dig into |
| tapestry / landscape / realm | environment, network, scope, surface |
| pivotal / paramount / crucial | key, main, primary (or state why it matters) |
| testament / beacon | proof, evidence, sign |
| underscore / highlight (abstract) | show, confirm, prove |
| foster / cultivate / bolster | build, support, strengthen, harden |
| unleash / revolutionize / game-changer | enable, change (state concrete effect) |
| intricate / multifaceted | complex, multi-step |
| navigate (abstract) | work through, handle, enumerate |
| embark / journey | start, run, walkthrough |

### Tier 1B: Clarity & Plain-English Edits
| Avoid | Use Instead |
|---|---|
| utilize / leverage | use, abuse (for attacks), apply |
| commence / initiate | start, run |
| facilitate | allow, enable, let |
| ascertain / determine | check, find, verify |
| in order to | to |
| due to the fact that | because |
| prior to / subsequent to | before / after |
| a multitude of / numerous | many, several (or give the exact count) |
| malicious actor / threat actor (when generic) | attacker (or specific role: authenticated user) |
| robust / seamless / comprehensive | name the exact property or control |

### Tier 2: Cluster Watch Words
Normal in isolation, suspicious when two or more appear in the same paragraph:
`comprehensive`, `robust`, `seamless`, `streamline`, `enhance`, `elevate`, `nuanced`, `holistic`, `actionable`, `cutting-edge`, `dynamic`, `imperative`, `notably`, `furthermore`, `moreover`, `additionally`.

---

## 4. ASD-STE100 Rules (Register B: Reports, Remediations, Breakdowns, Methodologies, Cheat Sheets)

Adapted from `ASD-STE100` (Simplified Technical English) and `aircraft-manual-anti-slop`:

1. **Sentence Length Caps:**
   - **Procedural steps / remediation instructions / command bullets:** Aim for **20 words or fewer**.
   - **Descriptive technical sentences:** Aim for **25 words or fewer**.
   - Split multi-clause sentences into two clear statements or a numbered list.
2. **One Instruction Per Sentence:**
   - Bad: *"Disable NTLM on the server, enforce SMB signing via Group Policy, and restart the service to confirm enforcement."*
   - Good: *"1. Enforce SMB signing through Group Policy. 2. Disable NTLMv1 authentication on domain controllers. 3. Verify signing with NetExec."*
3. **One Word, One Meaning:**
   - Use one consistent technical term per concept throughout a document (for example, stick to `account` or `user`, `host` or `server`, `ticket` or `TGT`).
4. **Active Voice & Imperative Mood:**
   - Use imperative verbs for remediation and procedures (*"Remove WriteDacl permissions"*, *"Upgrade OpenSSH to the latest patched release"*).
   - Use active voice for observations (*"The application returned an HTTP 200 response with admin credentials."*).
5. **Break Noun Clusters:**
   - Avoid chains of 4+ stacked nouns (*"Active Directory Certificate Services template enrollment misconfiguration abuse"*). Rewrite cleanly (*"misconfigured AD CS certificate template enrollment"*).

---

## 5. Preservation Boundaries

Never rewrite or alter:
- Code blocks, shell commands, HTTP requests, and terminal outputs (except redacting flags/secrets and fixing verified copy-paste errors in breakdowns).
- Direct verbatim quotes from NVD, RFCs, or vendor advisories.
- Exact CVE IDs, CWE names, Windows/AD permission names (`GenericAll`, `ForceChangePassword`, `WriteDacl`), protocol names, and URLs.

---

## 6. Mandatory 2-Pass Editorial Gate & Stop-Slop Rubric

Before staging any draft in `04_writeup-assistant/01_draft` (or approving notes in `02`/`03`):

1. **Pass 1 (Draft + Self-Diagnosis):**
   - Read the full draft and ask: *"What here sounds obviously AI-generated or padded?"*
   - Run the automated linter (auto-detects mode from frontmatter/filename when `--mode` is omitted; accepts multiple files):
     ```bash
     python -I _tools/check_writing.py <draft-path> [--mode walkthrough|report|reference] [--strict] [--target-ip <IP>] [--sources <path>]
     ```
     - `--strict`: Treat soft warnings (`WARN`) as failures (`exit 1`).
     - `--target-ip <IP>`: Cross-check IPv4 addresses inside walkthrough `Command Breakdown:` blocks for copy-paste drift.
     - `--sources <path>`: Override the default `_shared/reputable-sources.md` registry path.
   - Fix every **FAIL** error and inspect every **WARN** item.
2. **Pass 2 (Targeted Reconstruction + 50-Point Rubric):**
   - Score the draft from **1 to 10** across five dimensions (`stop-slop` rubric, max 50):
     1. **Directness (1-10):** Opens with facts; zero throat-clearing or empty framing.
     2. **Rhythm (1-10):** Natural pacing (Register A) or crisp short sentences (Register B); no metronomic triplets or em-dash crutches.
     3. **Trust (1-10):** Respects the reader; explains technical concepts cleanly without condescending filler or over-explaining obvious steps.
     4. **Authenticity (1-10):** Matches `setup/my-voice.md` (walkthrough) or senior consultant tone (report); zero AI buzzwords.
     5. **Density (1-10):** Every sentence adds technical signal, context, or proof; zero padding.
   - **Pass threshold:** **35/50 or higher** (and zero dimension below 6). If below 35/50, run one targeted cleanup pass (maximum two rewrite passes so you do not over-polish or erase the author's voice).
