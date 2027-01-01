---
description: Adversarial bug hunt, edge-case stress test, and security audit on recent changes or target files
---

Run a ruthless **adversarial code audit** on: **$ARGUMENTS** (if empty, audit the current `git diff` and untracked changes).

Adopt the mindset of a senior reviewer trying to break this code in production. Do not praise or pad.

Check systematically for:
1. **Correctness & Logic Bugs** — Off-by-one, inverted conditions, wrong units, stale state, broken contracts, partial failures.
2. **Edge Cases & Concurrency** — Empty/null/NaN/max inputs, Unicode/encoding, timezone issues, race conditions, re-entrancy, resource leaks.
3. **Security & Trust Boundaries** — Injection (SQL/command/XSS), path traversal, hardcoded secrets, missing authz/validation, unsafe deserialization.
4. **Error Handling & Observability** — Swallowed exceptions, silent fallbacks, misleading error messages, missing cleanup in `finally`.
5. **Scope & Maintainability** — Dead code, unnecessary abstractions, unrequested behavior changes, leftover debug output.

Output only concrete findings ranked **CRITICAL → HIGH → MEDIUM → LOW**, each with: exact `file:line`, concrete exploit/failure scenario, and exact fix. If no real issues remain, say so directly and note what you checked.
