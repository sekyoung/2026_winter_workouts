# Dev containers

Two setups for the same image (Python 3.12, git, GitHub CLI, the workbook's requirements), both for VS Code:

| Folder | When | AI |
| --- | --- | --- |
| `.devcontainer/` (default) | learning: workbook days, drills | **off**: `chat.disableAIFeatures`, no Copilot extension, no inline or next-edit suggestions |
| `.devcontainer/practical/` | real work: upstream PRs, flagship | **on**: Copilot + Copilot Chat |

Both run `post-create.sh`: installs `afternoon-workbook/requirements.txt`, pre-commit, ruff, basedpyright (command-line type checker), ipykernel, and sets git defaults used in the drills (`pull.rebase`, `merge.conflictStyle zdiff3`).

## Extensions

| Extension | Learning | Practical | Why |
| --- | --- | --- | --- |
| `ms-python.python`, `ms-python.debugpy`, `ms-python.vscode-pylance` | ✓ | ✓ | Python, debugger, test explorer, type checking |
| `charliermarsh.ruff` | ✓ | ✓ | lint and format on save |
| `ms-toolsai.jupyter` | ✓ | ✓ | notebooks for the Explore tasks |
| `mhutchie.git-graph` | ✓ | ✓ | see branches and merges while doing the git drills |
| `tamasfe.even-better-toml`, `redhat.vscode-yaml` | ✓ | ✓ | `pyproject.toml`, GitHub Actions and pre-commit files |
| `github.copilot`, `github.copilot-chat` | | ✓ | inline suggestions and chat |
| `github.vscode-pull-request-github`, `github.vscode-github-actions` | | ✓ | review PRs and CI runs from the editor |

### How they get installed

- **VS Code "Reopen in Container"** reads `customizations.vscode` itself.
- **Coder (and any SSH connection)** does not. `post-create.sh` covers it: it writes the settings as VS Code *machine* settings (`~/.vscode-server/data/Machine/settings.json`) and starts a background watcher that installs the extensions as soon as VS Code first connects (log: `/tmp/vscode-extensions.log`). Reload the VS Code window once after the first connect.
- To apply them by hand (e.g. in a container created before this existed), run in VS Code's terminal:
  ```bash
  python .devcontainer/apply-vscode-config.py settings .devcontainer/devcontainer.json
  python .devcontainer/apply-vscode-config.py extensions .devcontainer/devcontainer.json
  ```
- Optional, on your own computer: VS Code's user setting `"remote.SSH.defaultExtensions": [...]` installs a list into every SSH remote you open.

## If AI features still show up in the learning container

`chat.disableAIFeatures` is set in the container's settings. If VS Code applies it only from user settings in your version, make a VS Code **profile** called "Learning" (gear icon → Profiles), set `"chat.disableAIFeatures": true` in that profile's settings, and use that profile for learning sessions. Switching profiles is one click, and the practical setup keeps your normal profile.

## Running it in Coder

Use Coder's built-in Dev Containers integration (Coder 2.24 or newer; check with `coder version`), not Envbuilder. Coder's official starter template for it is **docker-devcontainer**: [source on GitHub (release/2.40)](https://github.com/coder/coder/tree/release/2.40/examples/templates/docker-devcontainer). It clones a repo, runs Docker inside the workspace (`privileged = true`) and builds the repo's `.devcontainer/devcontainer.json`.

**If the dashboard lists it** (Templates → Create Template → "Docker (Dev Containers)" / "Docker-in-Docker Dev Containers"): create it from there.

**If it does not** (only "Docker Containers" is listed), fetch just that folder from Coder's repo and push it with the CLI:

```bash
git clone --depth 1 --filter=blob:none --sparse -b release/2.40 https://github.com/coder/coder coder-src
cd coder-src
git sparse-checkout set examples/templates/docker-devcontainer
cd examples/templates/docker-devcontainer
coder templates push devcontainer --directory .
```

(Use the `release/2.x` branch matching your Coder version if it is older than 2.40. `coder templates init --id docker-devcontainer` does the same download if your CLI version knows that starter.)

The template stays generic: it asks for a **Git Repository** URL each time you create a workspace (its `git-clone` module clones it, and the dev container is built from that repo's `.devcontainer/`), so one template serves any repo. For this one, create a workspace from `devcontainer`, enter `https://github.com/sekyoung/2026_winter_workouts`, and use **Open in VS Code Desktop** on the dev container's own agent, not on the outer workspace. Use **Rebuild** after changing `devcontainer.json`.

**Rootless Podman hosts (like jinjuserver):** the starter's `scripts/init-docker-in-docker.sh` starts the inner Docker with `sudo service docker start`, whose init script fails on `ulimit` ("Operation not permitted"), so dockerd never starts. Before pushing, replace those `service docker start/restart` calls with a direct start, e.g. `sudo sh -c 'nohup dockerd >/tmp/dockerd.log 2>&1 &'` followed by a loop that waits for `docker info` (up to ~60 s). The overlayfs storage driver works without extra flags. jinjuserver's pushed template already has this change (uncommitted, in its `coder-src` sparse clone).

**Browser VS Code (code-server):** jinjuserver's template also adds Coder's [code-server module](https://registry.coder.com/modules/coder/code-server) to the dev container, so the dev container shows VS Code Desktop, code-server and Terminal. Add to `main.tf`:

```hcl
module "code-server" {
  count    = data.coder_workspace.me.start_count
  source   = "registry.coder.com/coder/code-server/coder"
  version  = "~> 1.6"
  agent_id = coder_devcontainer.repo[0].subagent_id   # inside the dev container, not the outer workspace
  folder   = "/workspaces/${module.git-clone[0].folder_name}"
  # code-server installs from Open VSX: basedpyright instead of Pylance
  extensions = ["ms-python.python", "ms-python.debugpy", "detachhead.basedpyright",
                "charliermarsh.ruff", "ms-toolsai.jupyter", "mhutchie.git-graph"]
  settings = {
    "chat.disableAIFeatures"       = true
    "editor.inlineSuggest.enabled" = false
  }
}
```

With Terraform-attached apps the dev container's agent is named after the resource, so its SSH host becomes `<workspace>.repo`.

That builds the default (learning) setup. For the practical one, open the folder in VS Code and use "Reopen in Container" → "winter-workouts (practical)".
