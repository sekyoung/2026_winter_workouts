# Git lab · 1 hour a day

Twelve one-hour drills for weeks 1–2, then a standing routine for weeks 3–12 when the hour goes to real collaboration work (your own repo plus the host project, PySINDy or PyKoopman).

Each drill has: what to learn (read), what to do (hands on, in a sandbox or in this repo), and a self-check. Reading pointers are to *Pro Git* (free at git-scm.com/book), 2nd edition.

`make_sandbox.sh <scenario>` builds a throwaway repo in `/tmp` for the drills that need a staged situation:
`basics`, `conflict`, `rebase`, `lost`, `bisect`. Run it again to reset.

| Day | Drill | Sandbox |
| --- | --- | --- |
| 1 | G01 Commits that explain themselves | `basics` |
| 2 | G02 Looking at history and undoing safely | `basics` |
| 3 | G03 Branches and merging | `basics` |
| 4 | G04 Merge conflicts | `conflict` |
| 5 | G05 Rebase and cleaning up history | `rebase` |
| 6 | G06 Remotes: fetch, pull, push | this repo |
| 7 | G07 The GitHub pull-request flow on your own repo | this repo |
| 8 | G08 Fork and upstream: the open-source workflow | PySINDy fork |
| 9 | G09 Tests, linters, pre-commit and CI | this repo |
| 10 | G10 Issues, READMEs and PR descriptions maintainers like | PySINDy / PyKoopman |
| 11 | G11 Stash, cherry-pick and the reflog | `lost` |
| 12 | G12 Tags, releases and bisect | `bisect` |

Drills are in [drills.md](drills.md). The weeks 3–12 routine is at the end of that file.
