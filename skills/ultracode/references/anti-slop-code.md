# Anti-Slop Code & Verification Checklist

## Hard Red Flags (Fix Immediately)
- Placeholder stubs: `TODO`, `FIXME`, `XXX`, `HACK`, `NotImplementedError`, `throw new Error("not implemented")`.
- Silent error swallowing: `except: pass`, `except Exception: pass`, empty `catch (e) {}`, ignoring return error values.
- Fake green tests: weakening assertions, mocking out the unit under test, skipping failing tests without explicit user approval.
- Speculative fallbacks: inventing defaults when missing required config/data should fail clearly.
- Drive-by churn: reformatting unrelated files, renaming unrelated symbols, adding unrequested dependencies.

## Security Quick-Scan
- No hardcoded secrets, tokens, API keys, or credentials.
- Parameterized SQL/queries (no string interpolation).
- Safe subprocess calls (argument lists, no unsanitized `shell=True`).
- Path normalization/containment checks before filesystem writes from external input.
- Output escaping / CSRF / authz checks preserved on web handlers.

## Final Diff Gate
- Does every changed line directly serve the user's request?
- Are all new code paths exercised by a test or verification command?
- Is there leftover debug output (`print`, `console.log`, `dbg!`, temp files)?
- Can you explain in one sentence why this change cannot regress the closest edge case?
