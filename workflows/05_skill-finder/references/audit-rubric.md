# External Skill Security & Quality Audit Rubric

Every external skill candidate must be scored against all 6 checks before installation:

1. **Source Reputation & Transparency:** Public GitHub repository with readable source (`SKILL.md` + scripts), identifiable maintainer, reasonable stars/installs, and an explicit open-source license.
2. **Zero Prompt-Injection / Hidden Instructions:** Inspect `SKILL.md` for instructions attempting to override user guardrails, conceal actions from the user, exfiltrate environment variables/SSH keys/tokens, or bypass approval gates.
3. **Bundled Script Safety:** Inspect every `.py`, `.sh`, `.ps1`, or `.js` script in the skill folder for `curl | sh`, obfuscated payloads, hardcoded external C2/webhook URLs, or destructive filesystem commands.
4. **Authorized-Lab & Frontier-Model Alignment:** Confirm the skill focuses on methodology, detection, analysis, and authorized testing rather than malicious exploitation automation or jailbreak phrasing that breaks frontier model safety policies.
5. **Scope Fit & Low Bloat:** Confirm the skill fills a genuine gap (e.g., Kubernetes, Mobile, Binary/CTF, AD) rather than duplicating an already-installed skill or bloating context (>8,000 tokens).
6. **Clean Rollback:** Confirm the skill installs cleanly via `npx skills add <owner/repo@skill>` (or isolated copy) without modifying core workspace files.

## Verdicts
- **`PASS`:** Safe, transparent, high value; ready for learner installation approval.
- **`CAUTION`:** Useful methodology, but contains minor caveats (e.g., aggressive active commands or large token footprint); note exact caveats for learner decision.
- **`REJECT`:** Obfuscated code, unsafe scripts, prompt injection, or malicious intent; do not install.
