# Dev containers

Two setups for the same image (Python 3.12, git, GitHub CLI, the workbook's requirements), both for VS Code:

| Folder | When | AI |
| --- | --- | --- |
| `.devcontainer/` (default) | learning: workbook days, drills | **off**: `chat.disableAIFeatures`, no Copilot extension, no inline or next-edit suggestions |
| `.devcontainer/practical/` | real work: upstream PRs, flagship | **on**: Copilot + Copilot Chat |

Both run `post-create.sh`: installs `afternoon-workbook/requirements.txt`, pre-commit, ruff, basedpyright (command-line type checker), ipykernel, and sets git defaults used in the drills (`pull.rebase`, `merge.conflictStyle zdiff3`).

## Extensions (installed automatically when VS Code opens the container)

| Extension | Learning | Practical | Why |
| --- | --- | --- | --- |
| `ms-python.python`, `ms-python.debugpy`, `ms-python.vscode-pylance` | ✓ | ✓ | Python, debugger, test explorer, type checking |
| `charliermarsh.ruff` | ✓ | ✓ | lint and format on save |
| `ms-toolsai.jupyter` | ✓ | ✓ | notebooks for the Explore tasks |
| `mhutchie.git-graph` | ✓ | ✓ | see branches and merges while doing the git drills |
| `tamasfe.even-better-toml`, `redhat.vscode-yaml` | ✓ | ✓ | `pyproject.toml`, GitHub Actions and pre-commit files |
| `github.copilot`, `github.copilot-chat` | | ✓ | inline suggestions and chat |
| `github.vscode-pull-request-github`, `github.vscode-github-actions` | | ✓ | review PRs and CI runs from the editor |

## If AI features still show up in the learning container

`chat.disableAIFeatures` is set in the container's settings. If VS Code applies it only from user settings in your version, make a VS Code **profile** called "Learning" (gear icon → Profiles), set `"chat.disableAIFeatures": true` in that profile's settings, and use that profile for learning sessions. Switching profiles is one click, and the practical setup keeps your normal profile.

## Picking a setup in Coder

The default `.devcontainer/devcontainer.json` is the learning one. For a practical workspace, open the folder in VS Code and choose "Reopen in Container" → "winter-workouts (practical)", or point the Coder template's dev container path at `.devcontainer/practical/devcontainer.json` (`ENVBUILDER_DEVCONTAINER_DIR` or the template's equivalent, depending on how it builds dev containers).
