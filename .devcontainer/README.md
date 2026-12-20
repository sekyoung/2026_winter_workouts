# Dev containers

Two setups for the same image (Python 3.12, git, GitHub CLI, the workbook's requirements):

| Folder | Editor | When | AI suggestions |
| --- | --- | --- | --- |
| `.devcontainer/` (default) | VSCodium | learning: workbook days, drills | off: no Copilot, `editor.inlineSuggest.enabled: false` |
| `.devcontainer/practical/` | VS Code | real work: upstream PRs, flagship | on: Copilot + Copilot Chat, Pylance |

Both run `post-create.sh`: installs `afternoon-workbook/requirements.txt`, pre-commit, ruff, basedpyright, ipykernel, and sets git defaults used in the drills (`pull.rebase`, `merge.conflictStyle zdiff3`).

## Extensions

| Extension | Learning | Practical | Why |
| --- | --- | --- | --- |
| `ms-python.python`, `ms-python.debugpy` | ✓ | ✓ | Python support, debugger, test explorer |
| `detachhead.basedpyright` | ✓ | | type checker and language server; Pylance is Microsoft-only and is not on Open VSX |
| `ms-python.vscode-pylance` | | ✓ | Microsoft's language server (VS Code only) |
| `charliermarsh.ruff` | ✓ | ✓ | lint and format on save |
| `ms-toolsai.jupyter` | ✓ | ✓ | notebooks for the Explore tasks |
| `mhutchie.git-graph` | ✓ | ✓ | see branches and merges while doing the git drills |
| `tamasfe.even-better-toml`, `redhat.vscode-yaml` | ✓ | ✓ | `pyproject.toml`, GitHub Actions and pre-commit files |
| `github.copilot`, `github.copilot-chat` | | ✓ | inline suggestions and chat |
| `github.vscode-pull-request-github`, `github.vscode-github-actions` | | ✓ | review PRs and CI runs from the editor |

VS Code's Dev Containers support installs the `customizations.vscode.extensions` list automatically. VSCodium does not read that list; it reads `.vscode/extensions.json` instead and offers to install the same set (Extensions view → Recommended). The learning list also marks Copilot and Pylance as unwanted there.

## Picking a setup in Coder

The default `.devcontainer/devcontainer.json` is the learning one. For a practical workspace, point the template's dev container path at `.devcontainer/practical/devcontainer.json` (in Coder this is the dev container config path / `ENVBUILDER_DEVCONTAINER_DIR`, depending on how your template builds dev containers), or open the folder in VS Code and choose "Reopen in Container" → "winter-workouts (practical)".
