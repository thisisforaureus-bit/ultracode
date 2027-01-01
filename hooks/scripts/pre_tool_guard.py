#!/usr/bin/env python3
"""PreToolUse hook: block destructive shell commands and secret file overwrites."""
import json
import re
import sys
from pathlib import Path

DANGEROUS_BASH = [
    (re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\s+(/|~|\$HOME)(\s|$|\*)"), "Refused destructive rm on root/home directory."),
    (re.compile(r"\bgit\s+push\b.*(--force|-f)\b.*\b(main|master)\b"), "Refused force-push to main/master."),
    (re.compile(r"\bgit\s+reset\s+--hard\s+HEAD~\d+"), "Refused destructive git reset --hard HEAD~N without explicit user confirmation."),
    (re.compile(r":\(\)\s*\{\s*:\|:&\s*\}\s*;\s*:"), "Refused fork bomb."),
    (re.compile(r"\b(mkfs|dd\s+if=.*of=/dev/)"), "Refused raw disk/filesystem destructive command."),
]

PROTECTED_BASENAMES = {
    ".env",
    ".env.local",
    ".env.production",
    ".env.staging",
    "id_rsa",
    "id_ed25519",
    "credentials.json",
}

PROTECTED_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".keystore")


def is_protected_path(file_path: str) -> bool:
    if not file_path:
        return False
    name = Path(file_path).name.lower()
    if name in PROTECTED_BASENAMES:
        return True
    if name.startswith(".env.") and not name.endswith((".example", ".sample", ".template")):
        return True
    if name.endswith(PROTECTED_SUFFIXES):
        return True
    return False


def main() -> int:
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0

    tool_name = data.get("tool_name") or ""
    tool_input = data.get("tool_input") or {}

    if tool_name == "Bash":
        cmd = str(tool_input.get("command") or "")
        for pattern, reason in DANGEROUS_BASH:
            if pattern.search(cmd):
                print(f"[ULTRACODE GUARD] {reason}", file=sys.stderr)
                return 2

    elif tool_name in {"Edit", "Write", "MultiEdit"}:
        file_path = str(tool_input.get("file_path") or "")
        if is_protected_path(file_path):
            print(
                f"[ULTRACODE GUARD] Blocked direct write to protected secret file: {file_path}. "
                "Update .env.example or ask the user to edit secrets manually.",
                file=sys.stderr,
            )
            return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
