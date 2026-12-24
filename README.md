# Coding Agent Skills — Agent skills for planning, verifying and documenting code

Make your coding agent plan before it builds, prove a fix with a check, trace claims to their sources, and write a README from your repository.

As an AI Evaluation Engineer, I work on LLM and agent evaluation, with a focus on reliability, failure modes, and task completion. I built these skills to bring practical evaluation methods into everyday AI-assisted development, making them accessible to solo developers and vibe coders. The [research notes](RESEARCH.md) explain the thinking behind checks like running a test before and after a fix.

<!-- TODO(user): record a 10–15 s GIF of a fresh session: prompt → agent writes PLAN.md → checklist with checks -->

Four skills, four folders · Plain `SKILL.md` files · Offline README checker, Python 3.9+

---

## Quick start

You need an agent that reads `SKILL.md` files and has file, shell and web tools, plus `git`. Python 3.9+ is needed only for the README checker.

```bash
git clone https://github.com/KazKozDev/coding-agent-skills.git
mkdir -p ~/.claude/skills
cp -Ri coding-agent-skills/{plan-and-build,code-and-check,trace-and-verify,readme-builder} ~/.claude/skills/
```

The skills folder now holds four folders, one per skill:

```text
code-and-check  plan-and-build  readme-builder  trace-and-verify
```

Start a new session in your project and send a prompt like the ones below. The agent picks the matching skill by its description.

## Plan a new app or large change before code is written

Use [`plan-and-build`](plan-and-build/SKILL.md) when the task does not fit in one small step.

> Use plan-and-build to design a macOS app for tracking expenses offline. Show me how the app will store data and where each part of the code will live. Stop after writing PLAN.md.

The agent reads your instructions and code, decides modules, interfaces and a file tree, and orders the steps so each one ends with a working project. Every step has its own check, for example: “Add an expense, close the app, and reopen it. The expense should still be there.”

The plan is saved as `PLAN.md` in the project root and waits for one approval. After you approve, the agent sets `Status: approved`, works through the steps in order, ticks each box and logs the date, agent, model and check result:

```text
- [x] 2. Read one day of orders | needs: 1 | check: totals match the sample
  - 2026-12-24 | harness: Claude Code | model: claude-opus-5-6 | pytest: 14 passed
```

It stops and asks when a step fails three different attempts, or when the next action is external and not listed in the approved plan.

**Switching agents midway?** Open the same project in another agent with the skill installed and ask it to continue from `PLAN.md`. It rechecks the last finished step and starts at the first open one. No old chat needed.

## Fix a bug and prove it with a check

Use [`code-and-check`](code-and-check/SKILL.md) for any code change, including bug fixes, refactors and new features.

> Use code-and-check to fix CSV export. When there are no expenses, the file should still contain the column names.

The agent records the baseline before editing, so failures that were already there are not blamed on the change. For a bug it first reproduces the problem, preferably with a test that fails for the expected reason, then reruns the same check after the fix. For a refactor it captures existing behavior first. When the project has no tests, it runs the program on a small input or adds one focused test.

It ends with a report in this shape and names anything it could not run:

```text
Changed: Empty CSV exports now include the column names.
Verified: The new test failed before the fix and passed afterward. All 18 export tests passed.
Not verified: I couldn’t test the download button without a running app.
```

`plan-and-build` tracks what to build next; `code-and-check` guides how to verify each change. The workflow follows published findings on test-driven self-debugging: in a 2025 study of Agentless (FSE 2025, Table 4), choosing among candidate fixes with existing tests resolved 81 of 300 issues (27%); adding tests that reproduced the reported bug brought that to 96 (32%). That experiment measured Agentless, not this skill. Details and limits are in the [research notes](RESEARCH.md).

## Check whether a claim is proven

Use [`trace-and-verify`](trace-and-verify/SKILL.md) on reports, papers, benchmarks or statistics, inside or outside software.

> Use trace-and-verify to review this report. It says the new exporter is twice as fast. What did the authors measure, and has anyone else confirmed it?

The agent opens the original paper, dataset or benchmark, checks the venue and publication status, searches for replication or contrary results, and compares the claim with what was actually measured. You get a status per claim, links to the sources the agent opened, and a supported wording when the claim goes too far.

**Example finding**

> Status: preliminary. The authors measured a 2× speedup on one file with a million rows and did not test smaller files. No independent repeat was found. Supported wording: “The new exporter was twice as fast on the authors’ million-row test.”

Statuses: proven, reviewed but not replicated, preliminary, mixed, refuted, opinion, unknown. A source that cannot be opened is marked unknown, not false.

## Write or audit a README from repository evidence

Use [`readme-builder`](readme-builder/SKILL.md) to create, edit, translate or audit a README.

> Use readme-builder to audit this README. Try the quick start, flag unsupported claims, and suggest fixes. Leave the files unchanged.

The agent reads the project itself (manifests, help output, configuration reads, tests, CI) and works from that evidence. An audit changes nothing: findings come ranked by impact, each with a location, evidence and a suggested replacement.

The bundled checker runs offline on Python 3.9+ with no packages:

```bash
SKILL_DIR=~/.claude/skills/readme-builder
python3 "$SKILL_DIR/scripts/check_readme.py" README.md --root .
```

It checks local links, heading anchors, code fences, image descriptions, personal paths, placeholders and some secret formats. It does not fetch external URLs, run commands or prove claims true. [Four evaluation cases](readme-builder/evals/README.md) with 17 grading criteria cover writing, auditing and keeping an edit small.

## How it works

```text
prompt → agent matches a skill by its description → reads SKILL.md
       → follows the checklist with its own tools (files, shell, web)
       → writes PLAN.md / edits and checks code / verifies claims / edits README
```

Each skill is a folder with a `SKILL.md`: YAML frontmatter with `name` and `description`, then instructions. `readme-builder` also ships the checker, its tests and the evaluation cases. The skills add no tools and make no network calls themselves: they tell the agent when and how to use the tools it already has.

## Install for another agent

<details>
<summary>Codex, other agents, a single skill</summary>

### Codex

```sh
mkdir -p ~/.codex/skills
cp -Ri plan-and-build code-and-check trace-and-verify readme-builder ~/.codex/skills/
```

### Other agents

Copy the folders into the agent’s skills directory. To install one skill, copy only its folder; copy the whole folder when it has supporting files, as `readme-builder` does. If a skill with the same name already exists, review it first: `cp -i` prompts before overwriting. Start a new session afterwards.

</details>

## Requirements

| What | Needed for |
|---|---|
| Agent that reads `SKILL.md` files, with file and shell tools | Any skill |
| Python 3.9+ (standard library only) | `readme-builder` checker and its tests |
| Web access, or documents you supply | `trace-and-verify` |
| A working project environment | Checks in `code-and-check` |

## Limitations

- Skills are instructions, not enforcement: an agent can skip a step. The report asks it to name the commands it ran and what stayed unverified, so you can rerun a check or spot a gap.
- No benchmark measures these skills. The studies in [RESEARCH.md](RESEARCH.md) evaluate other methods; the effect of the skills themselves is unmeasured.
- The `readme-builder` checker is offline: it verifies local links and formatting, not external URLs, example commands or whether claims are true.
- The evaluation cases are run by hand; there is no automated scoring harness.

<details>
<summary>Development: checker tests and evaluation cases</summary>

### Checker tests

From the repository root:

```sh
python3 -m unittest discover -s readme-builder/tests
```

```text
Ran 10 tests in 0.592s

OK
```

### Evaluation cases

The four cases documented in [`readme-builder/evals/README.md`](readme-builder/evals/README.md) are run manually: copy a case into a temporary directory, open it in a fresh session with the skill installed, and grade the result with the case’s rubric.

</details>

---

<div align="center">

![License: MIT](https://img.shields.io/badge/License-MIT-333?style=flat-square)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-333?style=flat-square&logo=python&logoColor=fff)

[Issues](https://github.com/KazKozDev/coding-agent-skills/issues) · [LICENSE](LICENSE) · [Research notes](RESEARCH.md) · [Evaluation cases](readme-builder/evals/README.md) · [LinkedIn](https://www.linkedin.com/in/kazkozdev/)

</div>
