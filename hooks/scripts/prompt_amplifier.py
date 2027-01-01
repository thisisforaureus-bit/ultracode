#!/usr/bin/env python3
"""UserPromptSubmit hook: inject targeted rigor reminders on engineering prompts only."""
import json
import re
import sys

ENG_KEYWORDS = re.compile(
    r"\b("
    r"build|implement|create|refactor|fix|debug|bug|error|crash|traceback|exception|"
    r"optimize|architect|design|review|audit|test|deploy|migrate|rewrite|script|"
    r"function|class|api|endpoint|shader|luau|roblox|python|typescript|react|html|css|"
    r"bikin|buatkan|perbaiki|debugging|kode|coding|optimasi|arsitektur"
    r")\b",
    re.IGNORECASE,
)

DEBUG_KEYWORDS = re.compile(
    r"\b(fix|debug|bug|error|crash|broken|fail|traceback|exception|perbaiki|rusak|gagal)\b",
    re.IGNORECASE,
)


def main() -> int:
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0

    prompt = (data.get("prompt") or "").strip()
    if len(prompt) < 12 or prompt.startswith("/"):
        return 0

    if not ENG_KEYWORDS.search(prompt):
        return 0

    if DEBUG_KEYWORDS.search(prompt):
        print(
            "[ULTRACODE DEBUG] Gather exact error/stacktrace first -> rank 3 root-cause "
            "hypotheses -> run cheapest discriminating check -> fix at the source (no "
            "band-aid try/except or disabled tests) -> verify with real re-run."
        )
    else:
        print(
            "[ULTRACODE ENG] Read existing files & conventions first -> verify APIs/versions "
            "-> handle boundary/error paths completely (no stubs/TODOs) -> verify with "
            "real checks before claiming done."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
