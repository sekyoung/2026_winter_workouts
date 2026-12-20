#!/usr/bin/env bash
# Runs once after the dev container is created (both setups).
# Usage: bash .devcontainer/post-create.sh <path to the devcontainer.json in use>
set -euo pipefail
CONFIG=${1:-.devcontainer/devcontainer.json}

python -m pip install --upgrade pip
python -m pip install -r afternoon-workbook/requirements.txt
python -m pip install pre-commit ruff basedpyright ipykernel
git config --global init.defaultBranch main
git config --global pull.rebase true
git config --global merge.conflictStyle zdiff3

# Coder connects VS Code over SSH, which ignores customizations.vscode in devcontainer.json.
# 1) Write its settings as VS Code machine settings now.
python .devcontainer/apply-vscode-config.py settings "$CONFIG"
# 2) Install its extensions as soon as VS Code first connects (the VS Code server appears then).
#    Waits up to 2 hours in the background; log in /tmp/vscode-extensions.log.
nohup bash -c '
  for i in $(seq 1 720); do
    if python .devcontainer/apply-vscode-config.py extensions "'"$CONFIG"'"; then exit 0; fi
    sleep 10
  done' >/tmp/vscode-extensions.log 2>&1 &

echo "Ready. Try: cd afternoon-workbook && pytest"
