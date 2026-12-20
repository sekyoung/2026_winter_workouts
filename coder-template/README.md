# Coder template: Docker-in-Docker Dev Containers

A copy of Coder's official `docker-devcontainer` starter template
([source, release/2.40](https://github.com/coder/coder/tree/release/2.40/examples/templates/docker-devcontainer), AGPL-3.0 like the rest of the Coder repository),
for Coder installs whose "Create template" page does not list it.
The only change: the **Git Repository** parameter defaults to this repo, so a new workspace builds `.devcontainer/devcontainer.json` (the learning setup) automatically.

It uses Coder's built-in Dev Containers integration (`git-clone` module, `devcontainers-cli` module, `coder_devcontainer` resource), not Envbuilder.

## Requirements

- Coder **2.24 or newer** (`coder version`). Older versions do not have the Dev Containers integration; upgrade Coder first.
- The Coder server's machine has Docker, and the user running Coder is in the `docker` group (same as for the plain "Docker Containers" template).
- The workspace container runs with `privileged = true` (Docker-in-Docker). Plain Docker allows this by default.

## Upload it

From a machine with the `coder` CLI logged in to your deployment:

```bash
git clone https://github.com/sekyoung/2026_winter_workouts
cd 2026_winter_workouts/coder-template
coder templates push winter-devcontainer --directory .
```

Or in the dashboard: Templates → Create Template → **Upload template**, and upload a zip/tar of this folder (`main.tf` and `scripts/` at the top level of the archive).

Then create a workspace from `winter-devcontainer`, keep the default repository, and use **Open in VS Code Desktop** on the dev container agent (not on the outer workspace).
