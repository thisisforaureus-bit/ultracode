#!/usr/bin/env python3
"""SessionStart hook: detect project stack and inject concise Ultracode invariants."""
import json
import os
import subprocess
import sys
from pathlib import Path


def detect_stack(cwd: Path) -> list[str]:
    markers = {
        "package.json": "Node/JS/TS",
        "tsconfig.json": "TypeScript",
        "pyproject.toml": "Python",
        "requirements.txt": "Python",
        "Cargo.toml": "Rust",
        "go.mod": "Go",
        "default.project.json": "Roblox/Rojo (Luau)",
        "CMakeLists.txt": "C/C++ (CMake)",
    }
    found = []
    for filename, label in markers.items():
        if (cwd / filename).exists() and label not in found:
            found.append(label)
    if not found:
        if any(cwd.glob("*.luau")) or any(cwd.glob("*.lua")):
            found.append("Lua/Luau")
        if any(cwd.glob("*.html")):
            found.append("Web/HTML")
    return found


def git_summary(cwd: Path) -> str:
    try:
        branch = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=2,
        )
        if branch.returncode != 0:
            return "not a git repo"
        status = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=2,
        )
        dirty_count = len([ln for ln in status.stdout.splitlines() if ln.strip()])
        return f"branch={branch.stdout.strip()}, dirty_files={dirty_count}"
    except Exception:
        return "git unavailable"


def main() -> int:
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        data = {}

    cwd = Path(data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    stack = detect_stack(cwd)
    stack_str = ", ".join(stack) if stack else "generic/mixed"
    git_str = git_summary(cwd)

    print(
        f"[ULTRACODE ACTIVE] stack={stack_str} | {git_str}\n"
        "Invariants: (1) Read target files & callers before editing. "
        "(2) State invariants & top edge cases on non-trivial changes. "
        "(3) Zero stubs, zero TODO/FIXME, zero silent error swallowing. "
        "(4) Run real verification after edits and inspect git diff before finishing. "
        "Commands: /ultracode-engine:ultracode, /deep-plan, /brutal-audit, /fix-root, /ship-check."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
