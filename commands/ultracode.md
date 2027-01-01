---
description: Run full Ultracode max-depth engineering loop (recon -> invariants -> surgical build -> verify -> adversarial audit)
---

Execute the user's task under maximum **Ultracode** discipline: **$ARGUMENTS**

Follow these exact stages without skipping any step:

1. **Recon (Read First)**: Inspect all relevant files, callers, configs, and tests before editing. Cite exact facts you verified.
2. **Design & Invariants**: Briefly state the root cause / design choice, the core invariants that must hold, and the top 3 edge cases or failure modes.
3. **Surgical Implementation**: Write complete, production-ready code matching repo conventions. Zero stubs, zero `TODO`/`FIXME`, zero silent error swallowing, zero drive-by refactors.
4. **Real Verification**: Run the narrowest high-signal test, typecheck, lint, or repro command to prove it works. If anything fails, diagnose the root cause and fix it—never weaken tests.
5. **Adversarial Self-Audit**: Review `git diff` critically for regressions, edge cases, dead code, leftover debug prints, and security issues. Fix any real issue found, then summarize concisely with exact files changed and verification output.
