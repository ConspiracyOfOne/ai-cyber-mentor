# Style Extractor Routine (`setup/my-voice.md`)

Use this routine whenever a new user wants `04_writeup-assistant` to match their existing blog writing style.

## Process
1. Read 3 to 6 representative posts provided by the user (local Markdown files or exported posts). If posts span multiple dates, note how the style matured and confirm whether to standardize on the newest posts.
2. Extract observable patterns only (never invent habits that are not present in the samples):
   - **Framework & Frontmatter:** Jekyll Chirpy, Hugo, Astro, or plain Markdown; exact YAML keys (`title` formula, `description`, `date`/`last_modified_at` timezone, `categories`, `tags` casing, `pin`, `image.path` & `image.alt` credits).
   - **Tone, POV & Rhythm:** First-person plural ("we"), first-person singular ("I"), formality level, transition phrases, dead-end narration style, OPSEC callouts, and closing sign-off.
   - **Intro & Metadata Block:** How difficulty colors/badges, release date, author, lab link, and TL;DR summaries are formatted (including HTML spans or Chirpy `{: .prompt-info }` callouts).
   - **Section Cadence & Skeletons:** Exact heading structure across lab archetypes (for example, Boot-to-Root vs. Active Directory Red Team), divider usage (`---`), planning sections, and report embeds (`<embed>`).
   - **Command & Breakdown Conventions:** How commands are displayed (clean block vs. prompt), exact label and bullet style for first-time `Command Breakdown:`, trigger scope (first use per tool + distinct subcommand), output snipping (`--SNIP--`), optional code highlighting syntax, and redaction markers (e.g., `[REDACTED]`).
   - **Concept Explanations & Citations:** Inline teaching depth, inline link habits (CVEs, GitHub repos), `## References` format vs. footnotes.
   - **Evidence & Visuals:** Screenshot path conventions, caption syntax (`_Italic Caption_` vs. `*Figure N: ...*`), and any multi-host command labels.
3. Write the extracted profile into gitignored `setup/my-voice.md` (following the structure of `setup/my-voice.example.md`) and confirm compatibility with `_shared/anti-slop-guide.md`.
4. **Check:** Present a concise summary of the extracted traits and ask the user to confirm or adjust `setup/my-voice.md` before drafting their first write-up.
