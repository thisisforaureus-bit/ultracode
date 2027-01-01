#!/usr/bin/env python3
"""PostToolUse hook: instant deterministic syntax validation after Write/Edit."""
import json
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path


def check_python(path: Path) -> str | None:
    try:
        py_compile.compile(str(path), doraise=True)
        return None
    except py_compile.PyCompileError as exc:
        return f"Python syntax error in {path.name}: {exc.msg}"


def check_json(path: Path) -> str | None:
    try:
        json.loads(path.read_text(encoding="utf-8"))
        return None
    except Exception as exc:
        return f"JSON parse error in {path.name}: {exc}"


def check_js(path: Path) -> str | None:
    node = shutil.which("node")
    if not node:
        return None
    try:
        proc = subprocess.run(
            [node, "--check", str(path)],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if proc.returncode != 0:
            err = (proc.stderr or proc.stdout).strip().splitlines()
            return f"JS syntax error in {path.name}: " + " | ".join(err[:4])
        return None
    except Exception:
        return None


def main() -> int:
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0

    tool_input = data.get("tool_input") or {}
    file_path = tool_input.get("file_path") or ""
    if not file_path:
        return 0

    path = Path(file_path)
    if not path.exists() or not path.is_file():
        return 0

    suffix = path.suffix.lower()
    err = None
    if suffix == ".py":
        err = check_python(path)
    elif suffix == ".json":
        err = check_json(path)
    elif suffix in {".js", ".mjs", ".cjs"}:
        err = check_js(path)

    if err:
        print(f"[ULTRACODE VERIFY FAILED] {err}\nFix this syntax error before moving on.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
