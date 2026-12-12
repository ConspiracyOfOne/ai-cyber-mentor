# HTB CPTS Study Workflow with Claude-BugHunter

A practical study workflow for incorporating `Claude-BugHunter/` and AI coaching into your **Hack The Box CPTS (Certified Penetration Testing Specialist)** preparation without building AI crutches that hurt you on the 10-day exam.

> **Related guide:** See [claude-bughunter-pentest-skills.md](claude-bughunter-pentest-skills.md) for the full categorized reference of all 74 curated skills.

---

## 1. Core Study Philosophy & Exam-Readiness Guardrails

On the CPTS exam, you have 10 days to compromise an enterprise-like network and deliver a commercial-grade penetration test report, **with no AI autopilot**. Your goal here is to use the AI + `Claude-BugHunter` skills as a **Socratic coach and methodology partner**, not a solver.

### The 5 Anti-Crutch Rules
1. **20-Minute Struggle Timer:** Never ask the AI for a hint until you have actively enumerated, read errors, and tested hypotheses for at least 20 minutes on your own.
2. **You Run Every Command:** Never let the agent run exploits against your lab box for you. Ask for concepts, flag explanations, or tiered hints, then type and execute the commands yourself.
3. **Tiered Hints Only (L1 → L2 → L3):**
   - **Level 1 (Nudge):** "Which service, endpoint, or behavior am I overlooking?"
   - **Level 2 (Concept/Direction):** "What vulnerability class or technique should I research here?"
   - **Level 3 (Command Breakdown):** "Show me the syntax for tool X and explain each flag so I can adapt it."
4. **Always State Your Hypothesis First:** Before asking for help, tell the AI what you already tried and *why* you thought it would work. That lets it debug your **methodology**, not just the box.
5. **Pre-Exam Weaning Protocol (Final 2–3 Weeks Before CPTS):**
   - **Week -3:** Only allow AI during **Post-Box Debriefs** (zero hints during active labs).
   - **Week -2:** Complete 2–3 multi-host labs (e.g., HTB Pro Labs / CPTS-style networks) **100% solo** using only your personal Obsidian/Markdown playbook.
   - **Week -1:** Run a timed mock engagement + write a full report in SysReptor/Markdown from scratch, using the AI only as a final **report quality reviewer** (checking clarity, completeness, and evidence hygiene).

### Scope Boundary: Where `Claude-BugHunter` Helps vs. Where It Doesn't
| CPTS Domain | `Claude-BugHunter` Coverage | How to Study It |
|---|---|---|
| **External Recon & Web Info Gathering** | **Strong** (`web2-recon`, `osint-methodology`, `hunt-source-leak`) | Pair HTB Academy modules with repo skills + Socratic prompts. |
| **Web Apps, APIs, Auth & Injection** | **Strong** (58 `hunt-*` skills) | Use repo skills for real-world bypasses, edge cases, and chaining. |
| **Exploit Proof & Validation** | **Strong** (`exploit-completion`, `triage-validation`, `evidence-hygiene`) | Use to build rock-solid PoC discipline. |
| **Reporting & Deliverables** | **Strong** (`redteam-report-template`, `report-writing`, `evidence-hygiene`) | Use to polish CPTS commercial-grade report writing. |
| **Linux/Windows Privesc, Pivoting, Internal AD** | **Out of Repo Scope** (intentional design boundary) | Rely on HTB Academy modules + your own notes; use general Socratic prompts (Phases 4 & 5 below). |

---

## 2. Session Opener Prompt (Paste at the Start of Every Lab Session)

Paste this once at the start of a chat so the AI stays locked into Socratic CPTS coaching mode:

```text
I am studying for the HTB CPTS exam on a legal lab environment. Act as my Socratic pentesting coach and methodology partner.

Rules for this session:
1. NEVER give me the full exploit path or solve the box for me.
2. When I am stuck, give ONLY a Level 1 nudge (a question or area to inspect) unless I explicitly ask for Level 2 (concept/technique) or Level 3 (command syntax with flag-by-flag explanation).
3. Always ask what my current hypothesis is if I haven't stated one.
4. When relevant to web/external/reporting phases, reference patterns from the Claude-BugHunter skills so I learn real-world methodology, not just CTF tricks.
5. Whenever you explain a command, break down every flag and tell me what signal in the output matters.
```

---

## 3. Phase-by-Phase Engagement Workflow & Prompt Library

### Phase 1: Information Gathering & Reconnaissance
- **When to use:** Starting a new target, after your initial `nmap` / `ffuf` / `whatweb` / `httpx` pass, or when your surface feels thin.
- **Claude-BugHunter skills:** `web2-recon`, `osint-methodology`, `recon-scope-triage`, `hunt-source-leak`, `hunt-ntlm-info`.

**Prompts:**
- **Reviewing your initial recon (no spoilers):**
  > "Using `web2-recon` and `bb-methodology`, review my initial recon output below (`nmap` + `httpx` + vhost/dir scan). Don't tell me what the vulnerability is; just tell me: (1) what enumeration steps I missed, (2) which 2–3 surfaces I should inspect first and why, and (3) what signals I should look for next."
- **Learning a recon tool's flags:**
  > "From `web2-recon`, explain this command flag-by-flag: `katana -d 3 -jc -kf all -silent`. When should I use it on a CPTS web target vs. `ffuf`, and what noise should I filter out?"
- **JS & source artifact review:**
  > "Using `hunt-source-leak` and `hunt-spa-api`, I found these JS files and response headers. Walk me through a structured checklist for mining endpoints, hidden parameters, and secrets manually."

---

### Phase 2: Vulnerability Assessment & Attack Surface Mapping
- **When to use:** After recon, before firing random payloads, when you need to prioritize endpoints and form testable hypotheses.
- **Claude-BugHunter skills:** `bb-methodology`, `redteam-mindset`, `hunt-spa-api`, `hunt-shadow-api`, `hunt-tls-network`.

**Prompts:**
- **Hypothesis generation (Pre-Exploit):**
  > "Here is the app's tech stack, endpoints, and parameters I mapped: [paste summary]. Using `bb-methodology`, help me rank the top 3 vulnerability classes to test first. Ask me leading questions so I build the test plan myself."
- **Tech-stack fingerprinting → attack surface:**
  > "I identified the target is running [Next.js / Laravel / Spring Boot / ASP.NET / SharePoint / GraphQL]. Based on the matching `hunt-*` skill, give me a 5-point inspection checklist of framework-specific misconfigurations to check manually."
- **Avoiding tunnel vision:**
  > "I've been focused on [endpoint X] for 30 minutes with no progress. Using `redteam-mindset`, challenge my assumptions: what other parts of the attack surface am I ignoring?"

---

### Phase 3: Web & External Exploitation
- **When to use:** You have a suspected vulnerability (SQLi, LFI, SSTI, File Upload, IDOR, Auth Bypass, Command Injection, XXE, SSRF, Deserialization) and want to test/confirm it cleanly.
- **Claude-BugHunter skills:** `hunt-sqli`, `hunt-lfi`, `hunt-file-upload`, `hunt-ssti`, `hunt-idor`, `hunt-xss`, `hunt-xxe`, `hunt-ssrf`, `hunt-rce`, `hunt-auth-bypass`, `hunt-jwt-crypto`, `exploit-completion`.

**Prompts:**
- **Confirming a suspicion (Level 1 / Level 2):**
  > "I suspect [SQLi / LFI / SSTI / IDOR] on `[endpoint/param]` because of this behavior: [describe status code / error / diff]. Using `hunt-<class>`, give me a Level 1 nudge on how to confirm whether this is a real bug or a false positive."
- **Debugging a blocked/failing payload (without getting spoon-fed):**
  > "My payload `[payload]` returned `[status/response]`. Using `exploit-completion` and `hunt-<class>`, help me diagnose *why* it failed (filter, encoding, redirect, context) and suggest 2 diagnostic probes I should send next to learn what the parser is doing."
- **Understanding an exploit chain:**
  > "I confirmed [LFI / File Upload / SSRF / IDOR]. Don't give me the exact exploit for this box, but using `hunt-<class>` explain conceptually what conditions are required to escalate this into RCE or account takeover, and how I can check if those conditions exist here."

---

### Phase 4: Post-Exploitation & Privilege Escalation *(Outside Claude-BugHunter Scope)*
- **When to use:** You have a foothold (web shell / low-priv SSH / WinRM) and are enumerating local Linux or Windows privilege escalation.
- **Repo boundary note:** `Claude-BugHunter` intentionally excludes local privesc. Use general Socratic coaching paired with your HTB Academy *Linux/Windows Privilege Escalation* notes.

**Prompts:**
- **Structured local enum review:**
  > "I have a low-priv [Linux/Windows] shell. Here is my manual enumeration output (`id`, `sudo -l`, SUIDs, cron, services / `whoami /all`, privileges, unquoted paths). Don't point straight to the privesc; highlight 3 anomalies I should investigate and ask me why each could be risky."
- **Understanding a Windows/Linux privilege conceptually:**
  > "Explain conceptually *why* [SeImpersonatePrivilege / writable systemd unit / PATH hijacking / capabilities] leads to privilege escalation, what preconditions must hold, and how I verify those preconditions manually."

---

### Phase 5: Lateral Movement, Pivoting & Active Directory *(Outside Claude-BugHunter Scope)*
- **When to use:** Mapping internal subnets, setting up SOCKS/Chisel/Ligolo-ng tunnels, or enumerating/attacking Active Directory (BloodHound, Kerberoasting, ACL abuse, AD CS, relaying).
- **Repo boundary note:** `Claude-BugHunter` intentionally excludes internal AD and lateral movement. Use general Socratic coaching paired with your HTB Academy *Pivoting, Tunneling, and Port Forwarding* and *Active Directory Enumeration & Attacks* notes.

**Prompts:**
- **Pivoting mental model:**
  > "Here is my network topology: [Attacker IP → Pivot Host dual-homed IPs → Internal Subnet]. Walk me through the exact traffic flow for [Ligolo-ng / Chisel / SSH dynamic port forwarding] and quiz me on which side runs the listener vs. agent before I run any command."
- **AD attack-path reasoning:**
  > "From BloodHound / NetExec / Certipy, I found these relationships: [list user/group/ACL/template findings]. Don't tell me the attack command; help me trace the shortest privilege path and explain *why* each edge grants control."
- **Credential reuse discipline:**
  > "I recovered [NTLM hash / cleartext creds / Kerberos ticket / SSH key]. Give me a systematic checklist of where and how to test reuse across an internal Windows/Linux network without causing account lockouts."

---

### Phase 6: Proof of Concept & Validation
- **When to use:** You think you found a bug or finished a chain, and want to verify impact cleanly before documenting it.
- **Claude-BugHunter skills:** `exploit-completion`, `triage-validation`, `evidence-hygiene`.

**Prompts:**
- **Validating impact & eliminating false positives:**
  > "Run my finding through `triage-validation`'s 7-Question Gate and `exploit-completion`. Here is my request, response, and claimed impact: [paste]. Be strict: tell me what proof is missing to make this indisputable."
- **Evidence hygiene check:**
  > "Using `evidence-hygiene`, review my PoC steps and screenshot plan. Am I missing any required context (exact URL, command, timestamp, diff, or redacted sensitive data)?"

---

### Phase 7: Commercial-Grade Reporting (CPTS Exam Core Skill)
- **When to use:** After completing a box, Pro Lab, or CPTS practice engagement, turning raw notes into a client-ready report.
- **Claude-BugHunter skills:** `redteam-report-template`, `report-writing`, `evidence-hygiene`.

**Prompts:**
- **Draft critique (best for learning):**
  > "Act as a strict HTB CPTS exam grader using `redteam-report-template` and `report-writing`. Critique my finding write-up below for: (1) vague language ('could potentially'), (2) reproducibility of steps, (3) business impact clarity, (4) CVSS 3.1 justification, and (5) actionable remediation."
- **Executive summary & attack-chain narrative:**
  > "Here is the sequence of vulnerabilities I chained from external foothold to Domain Admin: [bullet list]. Help me structure a crisp Executive Summary and Attack Chain Walkthrough suitable for both non-technical executives and technical defenders."

---

## 4. The Methodology-Improvement Loop

Use this 3-step loop on **every** HTB Academy skill assessment or box so your personal playbook gets sharper each week:

```text
1. PRE-BOX HYPOTHESIS  ──▶  2. TIERED-HINT LAB WORK  ──▶  3. POST-BOX DEBRIEF
   (Write 3 guesses           (20-min timer, L1→L2→L3        (Extract new IF→THEN rules
    after initial enum)        only when genuinely stuck)     into Obsidian/Markdown notes)
```

### Step 1: Pre-Box Hypothesis Checklist (5 minutes)
Before launching exploits, write down in your notes:
- What services / web stacks are exposed?
- What are my **top 3 hypotheses** ranked by likelihood?
- What is the **single fastest test** to confirm or kill Hypothesis #1?

### Step 2: Stuck Protocol (When > 20 Minutes With No Progress)
Ask yourself before prompting:
1. Did I check **all** ports (full TCP `-p-` + top UDP)?
2. Did I check vhosts, subdomains, JS files, comments, cookies, and response headers?
3. Did I actually read the full error/response body and follow redirects (`exploit-completion`)?
4. If still stuck → use a **Level 1 Nudge** prompt.

### Step 3: Post-Box Debrief Prompt (10–15 minutes after rooting)
Run this prompt after every completed box/lab:

```text
I just finished [Box/Lab Name]. Here is what I did, where I got stuck, and what the actual solution path was:
- Recon findings: [...]
- Where I got stuck & for how long: [...]
- What I missed / wrong assumption: [...]
- Actual exploit chain: [...]

Using `bb-methodology` and `redteam-mindset`, help me do a Post-Box Debrief:
1. Identify the exact blind spot in my methodology (not just the tool I forgot).
2. Convert that blind spot into 1–3 concise `IF <signal> THEN <check>` rules I can paste into my Obsidian/Markdown pentest playbook.
3. Point me to any matching `Claude-BugHunter` skill(s) I should read to deepen my understanding of this vulnerability class.
```

---

## 5. CPTS Academy Module → Claude-BugHunter Skill Mapping

| HTB CPTS Academy Module | Matching `Claude-BugHunter` Skills | Study Notes |
|---|---|---|
| **Penetration Testing Process** | `bb-methodology`, `redteam-mindset` | Compare structured pentest phases with non-linear hunting. |
| **Information Gathering - Web Edition** | `web2-recon`, `osint-methodology`, `hunt-source-leak`, `hunt-subdomain` | Learn modern CLI pipelines (`httpx`, `katana`, `gau`, JS mining). |
| **Footprinting** | `hunt-tls-network`, `hunt-ntlm-info`, `recon-scope-triage` | Great for DNS/TLS/NTLM info disclosure; use HTB notes for SMB/SNMP/SMTP/NFS. |
| **Attacking Web Apps with Ffuf** | `web2-recon`, `hunt-spa-api`, `hunt-shadow-api` | Extends fuzzing into hidden API routes and legacy versions. |
| **Login Brute Forcing** | `hunt-brute-force`, `hunt-captcha-bypass`, `hunt-forgot-password` | Covers rate-limit bypasses, lockouts, and user enumeration. |
| **SQL Injection Fundamentals** | `hunt-sqli`, `hunt-nosqli` | Bridges classic SQLi into modern ORM, GraphQL, and NoSQLi. |
| **Cross-Site Scripting (XSS)** | `hunt-xss`, `hunt-dom`, `hunt-html-injection` | Adds DOM clobbering, filter bypasses, and impact escalation. |
| **File Inclusion** | `hunt-lfi` | Deep coverage of PHP wrappers, filter chains, and log poisoning. |
| **File Upload Attacks** | `hunt-file-upload` | Polyglots, magic bytes, double extensions, SVG XSS, DOCX XXE. |
| **Command Injections** | `hunt-rce`, `hunt-ssti` | Covers OS command injection + template-engine RCE. |
| **Web Attacks (HTTP Verb, IDOR, XXE)** | `hunt-api-misconfig`, `hunt-idor`, `hunt-xxe`, `hunt-csrf` | Direct 1-to-1 match with CPTS Web Attacks module. |
| **Attacking Common Applications** | `hunt-laravel`, `hunt-springboot`, `hunt-aspnet`, `hunt-sharepoint`, `hunt-nextjs`, `hunt-nodejs` | Real-world framework & CMS attack patterns. |
| **Broken Authentication / Sessions / SSO** | `hunt-auth-bypass`, `hunt-session`, `hunt-jwt-crypto`, `hunt-oauth`, `hunt-saml`, `hunt-mfa-bypass` | Strong prep for modern auth & token-based apps. |
| **Documentation & Reporting** | `redteam-report-template`, `report-writing`, `evidence-hygiene`, `triage-validation` | Directly strengthens CPTS commercial-grade report quality. |
| **Pivoting, Linux/Win Privesc, Internal AD, Password Attacks** | *Out of Repo Scope* | Use HTB Academy modules + your own cheat sheets + Phase 4/5 Socratic prompts. |

---

## 6. CPTS Commercial-Grade Reporting Checklist

Use this checklist (combining `redteam-report-template`, `evidence-hygiene`, and `triage-validation`) when writing practice reports and your final CPTS exam report:

- [ ] **Executive Summary:** Clear, non-technical summary of overall risk posture, key business impacts, and high-level strategic recommendations.
- [ ] **Attack Chain Walkthrough:** End-to-end narrative (or diagram) connecting initial foothold → internal pivot → privilege escalation → Domain Admin / objective, showing *how* individual findings chained together.
- [ ] **Exact Scope & Targets:** Every finding lists exact affected host(s), IP(s), port(s), URL(s), and parameter(s).
- [ ] **No Speculative Language:** Replace *"could potentially allow"* with *"allows an attacker to [proven action], as demonstrated below."*
- [ ] **Reproducible Step-by-Step PoC:** Include exact commands, HTTP requests/responses, and payloads so another pentester can reproduce the finding without guessing.
- [ ] **Clean Evidence & Screenshots:** Every screenshot is legible, cropped to relevant output, clearly captioned, and directly tied to a numbered step (with sensitive/irrelevant noise redacted where appropriate).
- [ ] **Accurate Severity & CVSS 3.1:** Severity reflects *proven* impact in the target's context, with a valid CVSS vector.
- [ ] **Actionable Remediation:** Concrete short-term fixes and long-term architectural hardening (not generic "sanitize input" one-liners).
- [ ] **Flags & Proof Logged (Exam Requirement):** Every required flag/proof is captured cleanly in both your notes and the report's walkthrough/appendix.

---

## 7. Ready-to-Use Templates (Copy Into Obsidian / Notes)

### A. Post-Box Debrief & Playbook Update Template

```markdown
# Debrief: <Target / Module Name>
- **Date:** YYYY-MM-DD
- **Difficulty / Type:** Easy / Medium / Hard | Web / Linux / Windows / AD
- **Mode:** Solo / Tiered Hints (Max Level Used: L1 / L2 / L3)
- **Time Spent:** Xh Ym

## 1. Initial Hypotheses (Before Exploiting)
1. ...
2. ...
3. ...

## 2. Actual Attack Chain
`Recon` → `Foothold` → `User` → `Pivot (if any)` → `Root / DA`

## 3. Friction Points (Where I Got Stuck)
- **Phase:**
- **Time Lost:**
- **Wrong Assumption:**
- **Signal I Missed:**

## 4. New Playbook Rules (`IF → THEN`)
- **IF** I see `<signal / header / error / service>`, **THEN** I will check `<specific test / command>`.
- **IF** `<payload / tool>` fails with `<symptom>`, **THEN** I will verify `<condition>`.

## 5. Skills & Notes Updated
- [ ] Read / reviewed `Claude-BugHunter` skill: `<skill-name>`
- [ ] Added command/checklist to personal playbook: `<note-link>`
- [ ] Practiced writing 1 clean finding section for this box
```

---

### B. Box / Lab Progress Tracker Table

```markdown
| Date | Target / Lab | Focus Area | Mode (Solo / L1 / L2 / L3) | Phase Stuck | Root Cause (Blind Spot) | Playbook Rule / Skill Updated |
|---|---|---|---|---|---|---|
| YYYY-MM-DD | ExampleBox | Web / LFI → Privesc | L1 | Exploitation | Missed PHP filter wrapper on `.php` include | Read `hunt-lfi`; added `php://filter` check to Web LFI note |
| YYYY-MM-DD | | | | | | |
```
