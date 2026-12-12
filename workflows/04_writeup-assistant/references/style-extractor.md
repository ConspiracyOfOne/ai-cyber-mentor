# Style Extractor Routine (`setup/my-voice.md`)

Use this routine whenever a new user wants `04_writeup-assistant` to match their existing blog writing style.

## Process
1. Read 2–3 representative posts provided by the user (local Markdown files or exported posts).
2. Extract observable patterns—never invent habits that aren't in the samples:
   - **Framework & Frontmatter:** Jekyll Chirpy, Hugo, Astro, or plain Markdown; exact YAML keys (`categories`, `tags`, `image`, `pin`, date/timezone format).
   - **Tone & POV:** First-person singular ("I"), team voice ("we" / org acronym), formality level, concise vs. deeply explanatory.
   - **Intro & Metadata Block:** How difficulty, release date, author, and platform links are formatted (including any custom HTML spans or callouts like `{: .prompt-info }`).
   - **Section Cadence:** Exact heading structure across Recon, Enumeration, Foothold, Lateral Movement, Privilege Escalation, and Report Embed.
   - **Evidence & Redaction Conventions:** Screenshot path conventions (`/assets/ctf/<slug>/img/...`), caption style (`Figure N: ...`), flag masking format (`[^FLAGREDACTED]`), and command block style.
3. Write the extracted profile into gitignored `setup/my-voice.md` (following the structure of `setup/my-voice.example.md`).
4. **Check:** Present a brief summary of the extracted traits and ask the user to confirm or tweak `setup/my-voice.md` before drafting their first write-up.
