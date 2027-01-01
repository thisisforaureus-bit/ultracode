---
description: Root-cause debugging loop that forbids band-aids, blind retries, and symptom masking
---

Debug and fix the root cause of: **$ARGUMENTS**

Strict protocol:
1. **Reproduce / Gather Evidence**: Inspect the exact error, stack trace, logs, and failing code path. Confirm facts from tool output—never guess.
2. **Rank 3 Hypotheses**: List up to 3 distinct candidate root causes ordered by likelihood.
3. **Falsify Cheaply**: Run the smallest discriminating check to prove which hypothesis is true before touching production code.
4. **Fix at the Source**: Apply the minimal root-cause fix. **Forbidden**: band-aid `try/except`, sleep hacks, disabling checks/tests, or speculative edits.
5. **Verify & Guard**: Re-run the exact reproduction plus relevant regression tests. Confirm the bug cannot silently recur (add a targeted test if the repo has a test suite).

If two fix attempts fail, STOP, re-read the relevant files completely, and rebuild your hypothesis from zero.
