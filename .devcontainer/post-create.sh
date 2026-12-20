#!/usr/bin/env bash
# Runs once after the dev container is created (both setups).
set -euo pipefail
python -m pip install --upgrade pip
python -m pip install -r afternoon-workbook/requirements.txt
python -m pip install pre-commit ruff basedpyright ipykernel
git config --global init.defaultBranch main
git config --global pull.rebase true
git config --global merge.conflictStyle zdiff3
echo "Ready. Try: cd afternoon-workbook && pytest"
