# Cheat Sheet Placeholder & Formatting Conventions

Keep placeholders identical across every cheat sheet so commands are immediately copy-pasteable during timed exams:

| Concept | Standard Placeholder |
|---|---|
| Single IP / Hostname | `<TARGET_IP>` or `<TARGET_HOST>` |
| Network / Subnet | `<TARGET_CIDR>` (e.g., `172.16.5.0/24`) |
| Domain Controller IP | `<DC_IP>` |
| Active Directory Domain | `<DOMAIN>` (e.g., `corp.local`) |
| Username / Password | `<USER>`, `<PASS>` |
| NTLM Hash / Ticket | `<NT_HASH>`, `<CCACHE_FILE>` |
| Attacker IP / Port / Interface | `<LHOST>`, `<LPORT>`, `<INTERFACE>` |
| Target URL / Port | `<TARGET_URL>`, `<PORT>` |
| Wordlist / Input List / Output Prefix | `<WORDLIST>`, `<IP_LIST>`, `<OUTPUT>` |

## Formatting Rules
- Always set the fenced code block language (`bash`, `powershell`, `cmd`, `sql`, `http`, `python`).
- Keep **Quick Reference** commands on a single line so Markdown tables never break.
- Under each `### Tool - Action` entry, explain *only* flags that change behavior meaningfully (skip self-explanatory flags if obvious, explain subtle ones like `--disable-arp-ping`, `-k --no-pass`, `-mc`, `-fs`).
- Include **Expected Signal** right beneath the command (e.g., *"Signal: `Pwn3d!` indicates local admin rights; `STATUS_LOGON_FAILURE` indicates invalid creds."*).
- If modifying an existing cheat sheet, merge into matching `##` sections and deduplicate redundant variants rather than tacking a "New Commands" dump onto the bottom.
- Follow **Register B (ASD-STE100)** from `../../../_shared/anti-slop-guide.md` (<=20-word procedural bullets, one-word-one-meaning, zero em-dashes or AI filler) and run `python -I _tools/check_writing.py workflows/03_cheatsheet-builder/output/<cheatsheet-slug>.md --mode reference` before vault approval.
