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
3. Stage output cleanly in `output/`.

## Outputs
- `{artifact}.md` -> `output/`

## Check
{One concrete human or script verification act before moving on or writing outside this workspace.}
