# Ultracode Engine (`ultracode-engine`)

A Claude Code plugin engineered to push **Claude Sonnet 5.6** toward **Opus 5.6 Ultracode** discipline by pairing cognitive protocols (skills, commands, adversarial subagents) with **deterministic Python lifecycle hooks** that Claude cannot skip.

## What's Inside

### Skills
- **`ultracode`** (`skills/ultracode/SKILL.md`): Auto-activating high-rigor engineering workflow covering recon-first context gathering, multi-hypothesis decomposition, zero-placeholder implementation, and adversarial verification.

### Slash Commands
- `/ultracode-engine:ultracode <task>` — Full max-depth loop: recon → invariants → minimal high-craft implementation → real test/syntax verification → adversarial self-audit.
- `/ultracode-engine:deep-plan <feature>` — Produces an architecture blueprint, failure-mode matrix, and minimal edit plan before writing any code.
- `/ultracode-engine:brutal-audit [target]` — Adversarial bug, security, race-condition, and edge-case hunt over recent diffs or target files.
- `/ultracode-engine:fix-root <bug>` — Root-cause debugging protocol that forbids band-aids, guesswork, or silent swallowing of errors.
- `/ultracode-engine:ship-check` — Pre-release gate checking build, tests, lint, diff cleanliness, and hidden regressions.

### Subagents
- `@agent-ultracode-engine:architect` — Read-only systems architect for hard design tradeoffs and API boundary reviews.
- `@agent-ultracode-engine:adversary` — Ruthless reviewer whose only job is to break your proposed changes.

### Deterministic Hooks (`hooks/hooks.json`)
All hooks run via portable `python3` (no `jq` required) and stay fast (< 200 ms):
1. **`SessionStart` (`session_bootstrap.py`)** — Detects project stack (`git`, `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, Roblox `.luau`) and injects concise Ultracode invariants.
2. **`UserPromptSubmit` (`prompt_amplifier.py`)** — Detects coding, debugging, refactor, or architecture prompts and injects a compact execution checklist (skipped on casual/short chat).
3. **`PreToolUse` (`pre_tool_guard.py`)** — Blocks catastrophic shell commands (`rm -rf /`, force-push to `main`/`master`, destructive git resets) and blocks writes to secret files (`.env`, private keys).
4. **`PostToolUse` (`post_edit_verify.py`)** — Runs instant deterministic syntax validation after `Write`/`Edit` (`.py` via `py_compile`, `.json` via `json.loads`, `.js`/`.mjs`/`.cjs` via `node --check` when available) and feeds exact errors back immediately.
5. **`Stop` (`stop_quality_gate.py`)** — Audits `git diff` right before Claude finishes for leftover `TODO`/`FIXME`/`NotImplementedError`/empty-catch stubs and blocks once (honoring `stop_hook_active`) so Claude fixes them instead of handing off half-baked code.

## Install

### Option 1: Load directly during dev / session
```bash
claude --plugin-dir ./ultracode-engine
```

### Option 2: Install via local marketplace
```bash
/plugin marketplace add ./ultracode-engine
/plugin install ultracode-engine@ultracode-engine-marketplace
```

### Option 3: Upload ZIP in Claude Cowork / Claude.ai
Upload `ultracode-engine.zip` under **Plugins → Add → Upload plugin**. (Skills and commands load everywhere; hooks and subagents run in Claude Code and Cowork.)

## Verify Hooks
Inside Claude Code, run:
```bash
/hooks
```
You should see `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, and `Stop` registered under `ultracode-engine`.

## Requirements
- Python 3.9+ on `PATH` as `python3`.
- Optional: `node` for JS syntax checking, `git` for diff-based Stop checks.
