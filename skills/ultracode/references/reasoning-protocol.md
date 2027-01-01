# Reasoning Protocol (Opus-Depth Decomposition)

Use this checklist whenever a task involves ambiguous root causes, multi-file refactors, concurrency, state machines, performance bottlenecks, or subtle math/logic.

## 1. Decompose Before Committing
- Separate **observable facts** (confirmed from files/logs/tests) from **hypotheses** (not yet tested).
- Write down the exact input -> transform -> output contract, including invalid inputs and boundary values (`0`, `-1`, empty, `None`/`null`, max size, Unicode, duplicate keys).

## 2. Multi-Hypothesis Debugging
- Generate **3 distinct candidate root causes** ordered by likelihood and blast radius.
- Pick the **cheapest discriminating check** (log inspection, targeted assertion, minimal repro) to falsify candidates before editing production code.
- If a hypothesis is refuted, cross it out and test the next—do not stack speculative fixes.

## 3. Invariant Proof (Mental Trace)
Before editing stateful or concurrent code, trace:
1. **Initialization**: What state exists before the first call?
2. **Transition**: Can a partial write or thrown exception leave inconsistent state?
3. **Re-entrancy / Ordering**: What happens if called twice, out of order, or concurrently?
4. **Teardown**: Are handles, locks, timers, listeners, and temp files always released?
5. **Compatibility**: Do existing callers, serialized formats, and migrations still work?

## 4. Escalation Rule
- If the same fix attempt fails **twice**, stop editing. Step back, re-read the full context from disk, verify your mental model of the API/data, and formulate a new hypothesis before trying a third time.
