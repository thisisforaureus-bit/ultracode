#!/usr/bin/env python3
"""Stop hook: scan newly added git diff lines for leftover stubs/slop before finishing."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

STUB_PATTERNS = [
    (re.compile(r"\bNotImplementedError\b"), "NotImplementedError stub"),
    (re.compile(r"\bthrow\s+new\s+Error\s*\(\s*['\"]not implemented", re.IGNORECASE), "unimplemented Error stub"),
    (re.compile(r"\b(TODO|FIXME|XXX)\s*:"), "leftover TODO/FIXME/XXX marker"),
    (re.compile(r"\bexcept\s*:\s*pass\b"), "bare except: pass swallowing errors"),
    (re.compile(r"\bcatch\s*\([^)]*\)\s*\{\s*\}"), "empty catch block swallowing errors"),
]

# Skip scanning documentation/markdown/hook files themselves to prevent false positives.
SKIP_SUFFIXES = {".md", ".txt", ".rst"}


def main() -> int:
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0

    # Prevent infinite Stop-hook loops.
    if data.get("stop_hook_active"):
        return 0

    cwd = Path(data.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    try:
        diff = subprocess.run(
            ["git", "diff", "-U0", "--no-color"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if diff.returncode != 0 or not diff.stdout.strip():
            return 0
    except Exception:
        return 0

    current_file = ""
    findings: list[str] = []
    for line in diff.stdout.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:].strip()
            continue
        if not line.startswith("+") or line.startswith("+++"):
            continue
        if Path(current_file).suffix.lower() in SKIP_SUFFIXES:
            continue
        if "stop_quality_gate.py" in current_file or "pre_tool_guard.py" in current_file:
            continue
        content = line[1:]
        for pattern, label in STUB_PATTERNS:
            if pattern.search(content):
                snippet = content.strip()[:80]
                findings.append(f"- {current_file}: {label} -> `{snippet}`")
                break
        if len(findings) >= 8:
            break

    if findings:
        msg = (
            "[ULTRACODE STOP GATE] Found incomplete/slop patterns in your unstaged diff:\n"
            + "\n".join(findings)
            + "\nResolve these or explicitly explain why they are intentional before finishing."
        )
        print(msg, file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
