# Working in this repository

@CONSTITUTION.md

**Start of session:** read `notes/status.md`. It holds where the work stands, the next step, and parked items.
Keep it current — project state belongs there, not in agent-private memory.

> **This file is an unfilled template.** Replace each `TODO`, delete what does not apply, then delete this note.

## What this is

TODO: Two or three sentences. What the project produces and the question it answers. Say whether the repository
is public — if it is, a push publishes everything in it, working notes included.

## Where things live

TODO: One line per path that matters: the shared code where conventions are defined once, the scripts, the data
(committed or rebuilt?), the results, the deliverable, the tests. Then the sibling and upstream repositories
this one reads or writes, and what each supplies.

## Hard rules

TODO: The rules specific to this project that must not be broken, each with its reason. Typical ones: inputs
that are frozen, files that are generated and never edited by hand, anything that publishes or deploys when
touched, the figure style.

- **Do not commit or push unless asked.** When asked to commit, add files by name, not `git add -A`.

## Running and verifying

TODO: The commands that run the project, in order, from the repository root.

- **Verification here means numerical reproduction against a stored reference.** TODO: name the reference and
  the command that checks against it.
- Notebooks run headless: `python -m jupyter nbconvert --to notebook --execute --inplace <notebook>`.
- **Back up a notebook before editing it** if it has verified outputs. `CONSTITUTION.md` §4.

### Known landmines

TODO: What has gone wrong here before, or will mislead someone new: a result that signals a bug rather than
data, definitions that are easy to confuse, numbers typed by hand that do not move when the code is rerun.
