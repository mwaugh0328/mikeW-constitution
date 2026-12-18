# mikeW-constitution

The instructions I give coding agents, kept in one place so every project starts from the same copy.

## What is here

| path | what it is |
|---|---|
| `template/CONSTITUTION.md` | The constitution: default principles for how an agent works. Goes into every project unchanged. |
| `template/AGENTS.md` | The project's own instructions, as a skeleton to fill in. It imports the constitution. |
| `template/CLAUDE.md` | One line, `@AGENTS.md`, so Claude Code reads the same file other agents do. |
| `template/notes/status.md` | An empty status file. `AGENTS.md` tells the agent to read it at the start of a session. |
| `install.py` | Copies `template/` into a project. |

## Starting a project

Run one of these from the new project's folder. They need Python; the GitHub ones also need git.

From the copy on this machine:

    python c:\heroku\mikeW-constitution\install.py

From GitHub, on a machine with no copy — Windows PowerShell:

    irm https://raw.githubusercontent.com/mwaugh0328/mikeW-constitution/main/install.py | python -

From GitHub, on macOS or Linux:

    curl -fsSL https://raw.githubusercontent.com/mwaugh0328/mikeW-constitution/main/install.py | python3 -

Then fill in the `TODO` items in the new `AGENTS.md`. An agent can draft them from the repository; review what
it writes, because those sections are the project's rules.

Two variations:

- To install somewhere other than the current folder, give the folder: `python install.py path\to\project`.
- To take the latest pushed version when the local copy may be behind, add `--from-github`.

## What the installer will not do

It never overwrites a file. If a file is already in the project, the installer leaves it alone and says whether
it still matches the template. `CONSTITUTION.md ... DIFFERS from the template` means the project holds an older
or edited copy. To bring it up to date, delete that copy and run the installer again.

## Changing the constitution

Edit `template/CONSTITUTION.md` here, commit, and push. Projects keep the copy they were given until you
replace it, so a change reaches an existing project only when you update that project.

## Where the constitution comes from

`template/CONSTITUTION.md` builds on the [Clanker Constitution](https://github.com/kenn-io/constitution),
release `v2026.08.11`, © 2026 Kenn Software LLC, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It is a modified version, not the canonical one:

- Sections 1, 5, 6, and 7 are the original's.
- Sections 2 and 4 are the original's, lightly edited and extended with rules about reporting a discovery
  before acting on it and making the smallest edit that satisfies a request.
- Section 3, "Work step by step", replaces the original's "Finish the job".
- Sections 8 and 9 are new.
