"""Apply a devcontainer.json's VS Code settings and extensions when VS Code connects over SSH.

Coder (and any Remote-SSH connection) does not read `customizations.vscode` from devcontainer.json;
only VS Code's own "Reopen in Container" does. This script fills the gap:

  python .devcontainer/apply-vscode-config.py settings  CONFIG   # write VS Code *machine* settings
  python .devcontainer/apply-vscode-config.py extensions CONFIG  # install the extension list

`settings` runs from post-create.sh (no VS Code needed yet). `extensions` needs the VS Code
server, which only exists after VS Code has connected once: run it from VS Code's terminal,
or let post-create.sh's background watcher run it for you.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def load_jsonc(path):
    text = Path(path).read_text()
    text = re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*', lambda m: m.group(1) or "", text)  # drop // comments outside strings
    return json.loads(text)


def vscode_cfg(path):
    return load_jsonc(path).get("customizations", {}).get("vscode", {})


def write_settings(cfg):
    target = Path.home() / ".vscode-server" / "data" / "Machine" / "settings.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    current = {}
    if target.exists():
        try:
            current = json.loads(target.read_text() or "{}")
        except json.JSONDecodeError:
            pass
    current.update(cfg.get("settings", {}))
    target.write_text(json.dumps(current, indent=2) + "\n")
    print(f"wrote {len(cfg.get('settings', {}))} settings to {target}")


def find_code_cli():
    home = str(Path.home())
    # code-server works without a running VS Code window (the remote-cli `code` does not)
    patterns = [
        f"{home}/.vscode-server/cli/servers/*/server/bin/code-server",
        f"{home}/.vscode-server/bin/*/bin/code-server",
    ]
    hits = [h for p in patterns for h in glob.glob(p)]
    if hits:
        return max(hits, key=os.path.getmtime)
    # last resort only: the devcontainer image ships a `code` stub that just prints "not installed"
    return shutil.which("code")


def install_extensions(cfg):
    cli = find_code_cli()
    if not cli:
        print("VS Code server not found yet: connect with VS Code once, then run this again.")
        return 1
    for ext in cfg.get("extensions", []):
        subprocess.run([cli, "--install-extension", ext], check=False)
    return 0


if __name__ == "__main__":
    action, config = sys.argv[1], sys.argv[2]
    cfg = vscode_cfg(config)
    if action == "settings":
        write_settings(cfg)
    elif action == "extensions":
        sys.exit(install_extensions(cfg))
    else:
        sys.exit(f"unknown action {action!r}")
