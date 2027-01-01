---
description: Pre-release verification gate checking git diff, tests, types, lint, and leftover stubs
---

Run a strict **ship-readiness gate** before the user commits or deploys. **$ARGUMENTS**

Check every applicable item using real commands:
1. **Diff Inspection**: Run `git status` and `git diff --stat` (plus full diff on critical files). Flag unintended files, secrets, debug prints, `TODO`/`FIXME`, or dead code.
2. **Static Checks**: Run available typechecker / linter / syntax checks for the detected stack.
3. **Tests / Build**: Run the relevant test suite or build command. Do not claim pass without seeing actual exit code 0.
4. **Risk Check**: Briefly note any breaking contract, migration, env var requirement, or unverified runtime path.

End with an explicit verdict: **SHIP** (all critical checks passed with proof), **FIX FIRST** (list exact blocking items), or **BLOCKED** (list missing env/dependencies).
