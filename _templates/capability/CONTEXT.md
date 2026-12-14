# {NN}_{capability-name} - {the job in five words}

One job: {single clear responsibility of this workflow}.

## Inputs
- Working (this run): `{what the user supplies or which lab/stage output feeds this step}`
- Local config (if present): `setup/profile.md` (fallback: `setup/profile.example.md`)
- Reference (every run): `../../_shared/guardrails-and-scope.md`
- Reference (every run): `references/{guide-file}.md`

Do NOT load: unrelated workflows, raw artifacts not needed here, or the whole `_shared/` folder.

## Process
1. If required inputs are missing or ambiguous, stop and ask concisely.
2. {Transform inputs following the reference rules.}
3. Stage output cleanly in `<vault_root>/<drafts_folder>/{capability-folder}/` (defaulting `<vault_root>` to `user_files/` when blank in `setup/profile.md`).

## Outputs
- `{artifact}.md` -> `<vault_root>/<drafts_folder>/{capability-folder}/`

## Check
{One concrete human or script verification act before moving on or writing outside this workspace.}
