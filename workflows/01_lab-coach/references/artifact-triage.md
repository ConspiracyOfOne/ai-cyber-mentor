# Artifact Triage Guide (Lab Coach)

Use this checklist whenever the learner shares terminal output, scan files, HTTP captures, BloodHound graphs, error messages, or screenshots from `<vault_root>/<labs_folder>/<lab-slug>/artifacts/` (default: `user_files/labs/<lab-slug>/artifacts/`).

## 1. Extract High-Signal Facts First
Before suggesting any next step, summarize 3–5 concrete signals observed in the artifact:
- **Network / Port Scans (`nmap`, `rustscan`):** Open ports, exact service versions, OS/TTL hints, domain/FQDN names, SMB signing/SMBv1 status, Kerberos/LDAP presence.
- **Web / HTTP Outputs (`ffuf`, `httpx`, Burp/Caido, curl, screenshots):** Status codes + response lengths, redirects, `Server`/`X-Powered-By` headers, cookies/JWTs, hidden JS routes, error stack traces, auth boundaries.
- **Credentials / Shares / AD (`netexec`, `smbclient`, `bloodhound`, `certipy`):** Access levels (null/guest/user), writable shares, SPNs, AS-REP roastable accounts, outbound ACL/DACL edges, vulnerable AD CS templates, delegation flags.
- **Local Enumeration (`id`, `sudo -l`, `whoami /all`, `winPEAS`/`linPEAS`):** Group memberships, special privileges (`SeImpersonatePrivilege`, `SeBackupPrivilege`), writable services/timers/scripts, internal-only listening ports, dual-homed NICs (pivot opportunities).
- **Errors & Blocked Payloads:** Distinguish network/firewall blocks, auth failures, WAF/input filters, syntax errors, and missing prerequisites (e.g., clock skew, missing `/etc/hosts` entry).

## 2. Form Ranked Next Steps
For every suggestion, provide:
1. **Hypothesis:** What specific question this test answers.
2. **Why This Step First:** Signal-to-noise ratio, speed, and OPSEC/lockout safety.
3. **Command & Flag Breakdown** *(per active coaching mode: immediate in `pair`, on request or new tool in `guided`, L3 only in `exam-prep`)*.
4. **Expected Signal:** Exactly what output confirms a win vs. tells you to pivot elsewhere.
