# Git drills

Work in a terminal. Type commands yourself rather than pasting; the point is muscle memory.

---

## G01 · Commits that explain themselves (Day 1)

**Read:** Pro Git 1.1–1.3, 2.1–2.2.

**Learn**
- The three areas: working tree → staging area (index) → repository. `git add` moves changes into the index; `git commit` records the index.
- One commit = one logical change. A reviewer should be able to read the message and the diff and say "yes, that does what it says".
- Message format: a subject line ≤ 50 characters in the imperative ("Add RK4 integrator", not "added stuff"), blank line, then a body that says *why* if it is not obvious.
- `.gitignore` keeps build outputs, caches and secrets out: `__pycache__/`, `.ipynb_checkpoints/`, `*.aux`, `.env`.

**Do**
1. One-time setup: `git config --global user.name "…"`, `user.email`, `init.defaultBranch main`, `core.editor "code --wait"` (or nano/vim), `pull.rebase true`.
2. `./make_sandbox.sh basics && cd /tmp/git-sandbox-basics`.
3. Make three separate changes to `model.py` and `README.md`. Use `git add -p` to stage only some hunks, and commit them as two commits with good messages. Check with `git status` and `git diff --staged` before each commit.
4. In this repo: add `.ipynb_checkpoints/` and `__pycache__/` to the top-level `.gitignore` and commit it.

**Self-check:** What is the difference between `git diff` and `git diff --staged`? What does `git add -p` let you do that `git add .` does not?

---

## G02 · Looking at history and undoing safely (Day 2)

**Read:** Pro Git 2.3–2.4, 7.7 ("Reset Demystified").

**Learn**
- `git log --oneline --graph --all`, `git show <commit>`, `git log -p -- path`, `git blame file`.
- Undo by situation:

| Situation | Command |
| --- | --- |
| Discard unstaged edits to a file | `git restore file` |
| Unstage a file (keep the edits) | `git restore --staged file` |
| Fix the last commit's message or add a forgotten file (not pushed yet) | `git commit --amend` |
| Undo commits that are **not** pushed | `git reset --soft/--mixed/--hard HEAD~n` |
| Undo a commit that **is** pushed | `git revert <commit>` (adds an inverse commit) |

- Golden rule: never rewrite history that others already have (no amend/reset/rebase of pushed shared branches).

**Do** (in the `basics` sandbox)
1. Make 3 commits. Try `reset --soft HEAD~1`, `--mixed HEAD~1`, `--hard HEAD~1` in turn, running `git status` after each. Write one sentence per mode in your own words.
2. `git revert` the second commit. Look at the result with `git log -p -1`.
3. `git blame README.md` and `git log -S "decay"` (pickaxe: find commits that added or removed a string).

**Self-check:** You pushed a commit with a bug to `main`. Which undo do you use, and why not `reset`?

---

## G03 · Branches and merging (Day 3)

**Read:** Pro Git 3.1–3.4.

**Learn**
- A branch is a movable pointer to a commit; `HEAD` points to the branch you are on. Creating one is instant.
- `git switch -c feature/x`, `git switch main`, `git branch -d feature/x`.
- Fast-forward merge (main had no new commits: the pointer just moves) vs three-way merge (both moved: a merge commit with two parents).
- Branch naming: `feature/…`, `fix/…`, `docs/…`. One branch per topic.

**Do**
1. In `basics`: create `feature/a`, commit twice, switch to `main`, merge (fast-forward). Then create `feature/b` and `feature/c` from the same commit, commit on both, merge both into `main`. Draw the graph on paper, then compare with `git log --oneline --graph --all`.
2. Try `git merge --no-ff` and see the difference in the graph.

**Self-check:** When does a merge create a merge commit? What does `git branch -d` refuse to delete and why?

---

## G04 · Merge conflicts (Day 4)

**Read:** Pro Git 3.2 ("Basic Merge Conflicts"), 7.8 skim.

**Learn**
- A conflict happens when both sides changed the same lines. Git writes both versions between `<<<<<<<`, `=======`, `>>>>>>>` and waits for you.
- Resolve: edit to the *correct combined* version (not just one side), remove the markers, `git add file`, `git commit` (or `git merge --continue`). Bail out with `git merge --abort`.
- `git config --global merge.conflictStyle zdiff3` also shows the common ancestor, which makes it much easier to see what each side intended.

**Do**
1. `./make_sandbox.sh conflict && cd /tmp/git-sandbox-conflict && git merge feature/rk2`.
2. The two sides added a `rate` parameter and switched to RK2. Resolve to an RK2 step that also uses `rate`. Run `python3 -c "from model import step; print(step(1.0, 0.1, 2.0))"` (expect 0.82).
3. Redo it with `zdiff3` on (`./make_sandbox.sh conflict` resets it) and compare how readable the markers are.

**Self-check:** Why is "accept mine" usually the wrong resolution here?

---

## G05 · Rebase and cleaning up history (Day 5)

**Read:** Pro Git 3.6, 7.6.

**Learn**
- `git rebase main` replays your branch's commits on top of `main`: linear history, no merge commit, new commit hashes.
- `git rebase -i HEAD~n` lets you `pick`, `reword`, `squash`, `fixup`, `drop` and reorder commits before you open a PR.
- `git commit --fixup <commit>` + `git rebase -i --autosquash` is the clean way to fold in review fixes.
- Many projects squash on merge anyway; still, a PR of 3 meaningful commits reads better than 12 "wip".

**Do**
1. `./make_sandbox.sh rebase && cd /tmp/git-sandbox-rebase`. You are on `feature/plot` with five messy commits.
2. `git rebase -i main`: squash the five into one commit called "Add plot helper".
3. `git log --oneline --graph --all`: your commit now sits on top of "Add license".
4. Make a new commit, then a `--fixup` for it, then `git rebase -i --autosquash main`.

**Self-check:** Why is rebasing a branch someone else has pulled dangerous? When is `git push --force-with-lease` acceptable?

---

## G06 · Remotes: fetch, pull, push (Day 6)

**Read:** Pro Git 2.5, 3.5.

**Learn**
- `origin` is just a name for a URL. `git remote -v`.
- `git fetch` downloads without touching your branches; `origin/main` is your copy of the remote's `main`.
- `git pull` = fetch + merge (or rebase with `pull.rebase true`). Prefer fetching and looking first: `git log main..origin/main`.
- `git push -u origin feature/x` sets the upstream so later `git push`/`git pull` know where to go.

**Do** (in `2026_winter_workouts`)
1. `git fetch` then `git status`. Explain "ahead/behind".
2. Create `practice/remote`, commit something harmless (a line in a scratch file), push with `-u`. See it on GitHub. Delete it remotely: `git push origin --delete practice/remote`.
3. Edit a file on GitHub's web editor on `main`, then `git pull` locally. Look at what pull did.

**Self-check:** What is the difference between `main`, `origin/main` and `origin main`?

---

## G07 · The GitHub pull-request flow on your own repo (Day 7)

**Read:** GitHub Docs, "About pull requests" and "About merge methods".

**Learn**
- GitHub flow: branch from `main` → commits → push → open PR → review (comments, suggested changes) → CI passes → merge → delete branch.
- Merge methods: merge commit, squash (one commit on `main`), rebase. Pick one per repo; squash is a good default for a personal repo.
- A PR description: what changed, why, how you tested it, screenshots/plots if relevant. Link issues with "Closes #12".

**Do**
1. Open an issue in your repo: "Add M01 solutions to the workbook" (or whatever you are doing that day).
2. Branch `feature/m01`, commit your M01 `exercises.py` work, push, open a PR that says "Closes #<n>".
3. Review your own PR in the Files tab: leave one comment, use one "suggested change", apply it.
4. Squash-merge. Check that the issue closed and delete the branch. Pull `main` locally.

From now on, do every workbook module this way: one issue, one branch, one PR.

**Self-check:** What does a reviewer see first in a PR? What would make you trust a PR from a stranger?

---

## G08 · Fork and upstream: the open-source workflow (Day 8)

**Read:** Pro Git 6.2 ("Contributing to a Project"); PySINDy's `CONTRIBUTING` file (repo `dynamicslab/pysindy`).

**Learn**
- You cannot push to someone else's repo. Fork it (your copy on GitHub), clone your fork, add the original as `upstream`.
- Keep your fork's `main` identical to upstream's: `git fetch upstream && git switch main && git merge --ff-only upstream/main && git push`.
- Work on a branch in your fork; open the PR from `yourname:branch` to `upstream:main`.

**Do**
1. Fork `dynamicslab/pysindy` on GitHub. `git clone` your fork, `git remote add upstream https://github.com/dynamicslab/pysindy.git`, `git remote -v`.
2. Install it in editable mode in a venv (`pip install -e ".[dev]"` or whatever CONTRIBUTING says) and run its test suite. Note how long it takes and whether anything fails.
3. Create a branch `docs/typo-practice`, make a change, push to your fork. **Do not open a PR** for it; delete the branch after.
4. Practise syncing: wait a day, fetch upstream, fast-forward your `main`.

**Self-check:** Why `--ff-only` when syncing `main`? What goes wrong if you commit on your fork's `main`?

---

## G09 · Tests, linters, pre-commit and CI (Day 9)

**Read:** pre-commit.com quick start; GitHub Docs "Quickstart for GitHub Actions"; PySINDy's `.pre-commit-config.yaml` and `.github/workflows/`.

**Learn**
- Projects enforce style with linters/formatters (PySINDy uses tools such as black and flake8 via pre-commit; check its config for the current list). `pre-commit install` runs them on every commit, so CI does not fail on style.
- CI (GitHub Actions) runs the tests on every push/PR. Reading a failed CI log: find the first red step, scroll to the first error, reproduce it locally.

**Do**
1. In your repo, add a `.pre-commit-config.yaml` with `ruff` (lint + format) and `end-of-file-fixer`; `pre-commit install`; commit and watch it fix files.
2. Add `.github/workflows/tests.yml` that installs `afternoon-workbook/requirements.txt` and runs `pytest afternoon-workbook` with `WB_SOLUTIONS=1` (so CI checks the reference code, not your unfinished exercises). Push on a branch, open a PR, see the check run.
3. Break a solution on purpose, push, read the failing log, fix it.
4. In the PySINDy fork: run `pre-commit run --all-files`.

**Self-check:** What runs where: pre-commit (your machine, before commit) vs CI (GitHub, after push)? Why have both?

---

## G10 · Issues, READMEs and PR descriptions maintainers like (Day 10)

**Read:** PySINDy and PyKoopman open issues (sort by "recently updated"), and 3 recently merged PRs in each: what did reviewers ask for?

**Learn**
- A good bug report: version, minimal code to reproduce, expected vs actual, full traceback.
- A good feature issue: the problem first, then a proposed approach, then ask whether it is wanted before writing a big PR.
- A good README: one-sentence purpose, install, a 10-line quick start, a result (plot), links to docs.

**Do**
1. Write the README of your future flagship repo now (draft, in this repo as `flagship-README-draft.md` in a new folder or in your notes): question, method, install, results-to-come.
2. Pick two candidate issues (from M06 Explore 5) and write, offline, the comment you would post to claim one: what you understood, how you would fix it, a question.
3. Decide the host project (Gate 1 is next week). Post the comment.

**Self-check:** Read your comment as a busy maintainer. Can they answer it in one line?

---

## G11 · Stash, cherry-pick and the reflog (Day 11)

**Read:** Pro Git 7.3, 7.6 (cherry-pick), 10.7 skim ("Maintenance and Data Recovery").

**Learn**
- `git stash push -m "msg"` / `git stash pop`: park half-done work to switch branches.
- `git cherry-pick <commit>`: copy one commit onto your current branch (e.g. a fix from a feature branch you need on `main` now).
- The reflog records where `HEAD` has been. Commits are almost never truly lost: `git reflog`, then `git reset --hard HEAD@{n}` or `git branch rescue <hash>`.

**Do**
1. `./make_sandbox.sh lost && cd /tmp/git-sandbox-lost`. Recover the three "lost" commits with the reflog.
2. Start an edit, stash it, switch branch, make a fix, come back and pop the stash.
3. Make a fix on a side branch and cherry-pick it to `main`.

**Self-check:** When would the reflog *not* save you? (Hint: changes that were never committed.)

---

## G12 · Tags, releases and bisect (Day 12)

**Read:** Pro Git 2.6, 7.10.

**Learn**
- `git tag -a v0.1 -m "…"` marks a version; `git push --tags`. GitHub Releases attach notes and files to a tag.
- `git bisect` binary-searches history for the commit that broke something. With a script that exits 0 (good) / non-zero (bad), `git bisect run` does it automatically.

**Do**
1. `./make_sandbox.sh bisect && cd /tmp/git-sandbox-bisect`. `./test.sh` fails at `HEAD` and passed when the test was added. Run `git bisect start HEAD HEAD~30`, then `git bisect run ./test.sh`. Which commit broke it, and what changed? `git bisect reset` when done.
2. Tag your repo `workbook-week2` once M01–M06 are merged, and create a GitHub release with a short note of what is in it.

**Self-check:** How many test runs does bisect need for 1,000 commits?

---

## Weeks 3–12 · The standing hour

The hour now goes to real collaboration, in this order of priority:

1. **Upstream first (host project).** Respond to review comments on your open PR within a day; sync your fork; keep each PR small. Update `CONTRIBUTIONS.md` when something merges.
2. **Your flagship repo.** Every change through an issue → branch → PR → CI → squash merge, even when you are alone. The history is part of the portfolio.
3. **Read one merged upstream PR a day** (10 minutes): what did reviewers ask for? Note patterns in a file; they are the project's unwritten rules.

Gates from the plan: Gate 1 (week 2) host project chosen and first issue claimed; first PR submitted in week 4; Gate 2 (week 7) a PR merged or in active review.
