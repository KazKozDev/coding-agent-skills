---
name: code-and-check
description: Writes and changes code, then verifies it by running the project's tests, build and linter. Use for any code change, including new features, bug fixes, refactoring, scripts or tests, even if checking is not mentioned.
---

# Code and check

Writing and checking are one loop. Re-reading your own code repeats the same blind spots, so base any claim that it works on output from something that ran.

Scale the process to the task. A typo or comment fix needs only the relevant quick check. For a change with several steps, copy this checklist:

```
- [ ] 1. Understand the request and nearby code
- [ ] 2. Find the check commands and record a baseline
- [ ] 3. Make the smallest complete change
- [ ] 4. Run targeted checks; fix and repeat
- [ ] 5. Run the full checks and review the diff
- [ ] 6. Report what ran and what did not
```

## 1. Understand

- Read the project instructions if they exist: `AGENTS.md`, `CLAUDE.md`, `README`. Follow their rules on style, structure and limits unless the user's request says otherwise.
- If the project root has a `PLAN.md` with the status `approved` and the task belongs to it, the plan leads. Use the `plan-and-build` skill if it is available. If not, take the first open step, keep to the architecture and file tree in the plan, run the check of that step, then tick its box and add a log line in the format used there. If the task is outside the plan, leave the plan unchanged and mention any conflict with it.
- Read the code to be changed, its callers and its existing tests. Follow the conventions found there.
- If the request is ambiguous and a wrong guess would be costly, ask. Otherwise choose the most reasonable reading and state it in the report.
- Write a short plan only when the change spans several files or steps. Revise it when the code contradicts it.

## 2. Find checks and record a baseline

Look for test, build, lint and type-check commands in this order:

1. Project instructions: `AGENTS.md`, `CLAUDE.md`, `README`
2. Project configuration: `package.json`, `pyproject.toml`, `Makefile`, `Cargo.toml`, `go.mod` or the equivalent
3. CI configuration, such as `.github/workflows/`

Read a script before running it. Do not run commands that deploy, publish, migrate a shared database or touch production as a check.

Run the relevant checks before editing, so that existing failures can be told apart from new ones. If the full suite is slow, baseline the affected part.

If the project has no checks, exercise the change directly: run the program on a small input, or write a focused test. If nothing can run, continue with the change but report it as unverified.

## 3. Change

- **Bug:** first reproduce it, preferably with a test that fails for the expected reason. That test must pass after the fix.
- **New behavior:** add tests for the main case and the likely edge cases, deriving expected results from the requirement rather than from the new code's output.
- **Refactoring:** keep behavior unchanged. If the affected code has no tests, capture its current behavior in one first.

Keep the diff to what was asked. Mention unrelated problems instead of fixing them. Add a dependency or abstraction only when the task needs it.

## 4. Check and fix

After each meaningful edit, run the fastest check that covers it. On failure, read the actual error, find the cause, fix it and rerun.

Do not make a check pass by weakening it. Deleting or skipping tests, loosening assertions, hard-coding expected values, silencing linter rules and swallowing errors all hide the signal this loop depends on. If a test is wrong or the requirement changed its expected result, update it and say so in the report with the reason.

After three failed attempts at the same problem, stop repeating variations. Re-examine the assumption behind them. If there is no new evidence to act on, report the failing command, its output and what was ruled out.

## 5. Final check

- Run the full test suite, build, linter and type-check where they exist and are practical to run.
- Compare the results with the baseline.
- Read the whole diff for leftover debug code, secrets, unrelated edits and missed callers.
- For risky changes (security, payments, data loss, concurrency), recommend an independent review. A reviewer with fresh context complements the checks and does not replace them.

## 6. Report

Use this shape by default, in the user's language, and shorten it for small changes:

```
Changed: what is different, and in which files
Verified: each command run and its result
Not verified: what did not run, and why
Notes: existing failures, changed tests, assumptions
```

Omit empty lines, except that anything unverified must be stated. Report a result only for a command that ran after the last edit it covers.

## Examples

**Bug fix**

Request: "The discount is wrong when the cart is empty."

```
Changed: calculate_discount returns 0 for an empty cart (src/cart.py)
Verified: the new test failed before the fix and passes now; pytest: 48 passed; ruff check: no errors
```

**Checks cannot run**

Request: "Add a retry to the payment client."

```
Changed: up to 3 attempts on timeouts, reusing the same idempotency key (src/payments/client.ts)
Verified: tsc --noEmit: no errors
Not verified: integration tests need PAYMENT_API_URL, which is not set here
```
