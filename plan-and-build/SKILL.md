---
name: "plan-and-build"
description: "Designs the architecture and file structure of large coding work, turns it into a checklist ordered by module dependencies, gets one approval, then builds it to the end. Use for a new app, service or module, a migration, a redesign or any coding task with many steps."
---

# Plan and build

The user approves the plan once. After that the plan is the goal: keep working until every "Done when" check passes. So settle every question before approval, not in the middle of the build.

Skip this process when the task fits in one small step. Make the change and check it instead.

If `PLAN.md` already exists for this work and is approved, do not plan again. Read it, check that the last finished step still passes, and continue from the first open step.

## 1. Prepare

Read the project instructions if they exist: `AGENTS.md`, `CLAUDE.md`, `README` and any architecture documents. The plan follows their rules unless the user's request says otherwise.

Look for answers in the request and the code first. Then ask, all at once, only the questions whose answers would change the plan, with a suggested default for each. Write the remaining gaps down as assumptions.

**New project or module**

- Find the core scenario, the one path without which the product has no point.
- Choose the simplest stack that meets the constraints, preferring what the user already runs. Check current documentation for versions and setup.
- Name the unknowns that could change the architecture, such as an external API, a data format or performance. Test them now with a small throwaway experiment, so that the plan does not rest on a guess.

**Change to existing code**

- Read the affected code, its callers, tests, configuration and stored data. Search for every place the change must reach.
- Run the existing checks and record which already fail.
- Note the behavior that must stay the same.

## 2. Architecture

Design before listing steps, because the steps follow from the modules.

- **Modules:** split the work into parts with one responsibility each. Something that changes for its own reason or can be tested alone is a good candidate. Prefer few modules; a small project may need two or three.
- **Interfaces:** for each module, state what it takes, what it returns and which errors it raises. Other modules use only this.
- **Dependencies:** list which modules each one needs. They must not form a circle. If they do, move the shared part into its own module or merge the two.
- **Data:** what is stored, where, and which module owns it.
- **Costly choices:** settle the stack, public interfaces, security boundaries and data migration now.

Keep core logic independent of the database, network and interface where that is cheap, so it can be tested without them.

**Folders and files**

Turn the modules into a file tree that a programmer new to the project can find their way around in.

- Use the standard layout of the language or framework. Check its official documentation or project generator, and name the convention in the plan. An existing project's own layout comes first.
- Make the modules visible in the tree: one folder or file per module, with everything about it close together. Keep entry points, configuration and tests where that ecosystem expects them.
- Give each file one purpose and a name that says what it holds. Avoid catch-all files such as `utils` or `helpers`.
- Keep code files to about 300 lines and at most 400. Plan a split when a file is expected to grow past that. Split by responsibility, never by line count: parts that only make sense together stay together. Generated files, lock files, migrations and data are exempt.
- Do not add empty folders, layers or files for later.

For existing code, describe the architecture that is there and show only what changes. Put new code in new files instead of growing one that is already too long, and mention such files without splitting them unless asked. Follow its structure unless changing it is the task. Do not design for needs nobody has stated.

## 3. Order the steps

Take the order from the module dependencies:

1. Start with modules that need nothing, then those that need only finished ones, up to the entry points. Note it as `needs: 2`.
2. When several steps are free to go next, take those the core scenario needs first, and among them the one that more of the later steps depend on.
3. After each step the project still works.
4. Each step has its own check, preferably a command with an expected result. A module is checked through its interface.
5. When a module joins others, the same step or the next one checks them together. Leaving all integration to the end hides mismatched interfaces.

Before showing the plan, read the list once from the top and confirm that every module and every file in the tree has a step and that no step uses something a later step creates.

**New project:** step 1 is a minimal skeleton that runs with one passing test, and a `README` of 5 to 10 lines: what the project is, and how to install, run and test it. Write only commands that have been run. The last step completes the `README` with features, a usage example, settings and limits. Then build the modules the core scenario needs, in dependency order, and check that scenario from end to end. Add the remaining modules after that.

**Change:** tests that capture current behavior, then the new code, then the callers one by one, then removal of the old path. For data or public interfaces, keep old and new working together during the switch.

## 4. Write the plan

Save it as `PLAN.md` in the project root, where `code-and-check` and other agents look for it:

```
# <Title>

Status: draft
Result: <what a user or caller can do at the end>
Done when: <observable checks>
Out of scope: <what will not be built>
Assumptions: <gaps filled with a default>
External actions: <deploys, purchases, messages, deletion of real data, or "none">

## Architecture
| Module | Responsibility | Interface | Needs |
|---|---|---|---|
| <name> | <one job> | <input -> output, errors> | <modules or "-"> |

Data: <what is stored, where, owned by which module>

## Structure
Convention: <standard followed, with a link>

<tree of folders and files, each file with its module and purpose in a few words>

## Decisions
- <choice>, because <reason>

## Steps
- [ ] 1. <module>: <what> | check: <command or observable result>
- [ ] 2. <module>: <what> | needs: 1 | check: <command or observable result>
```

List every external action the build will need, so that the one approval covers it.

## 5. One approval

Show the plan and ask for approval once. If the user has already approved it or said to go ahead without asking, start at once. On approval set `Status: approved <date>`.

If the tool has a goal mode, such as `/goal`, offer a line ready to paste: `/goal Complete every step in PLAN.md, in order, until all "Done when" checks pass`. Goal mode keeps the work going between turns, which a skill alone cannot do. Do not wait for the user to use it.

## 6. Build to the end

Repeat for the first open step:

1. Make the change. If the `code-and-check` skill is available, use it for how to edit and verify.
2. Run the step's check. Fix and rerun until it passes. If a code file has passed 400 lines, split it by responsibility and update the tree.
3. If the step changed how the project is installed, run or configured, update the `README` now.
4. Tick the box and add the log line.
5. Go straight on to the next step.

Do not stop to report progress or to ask whether to continue. Settle small questions yourself, choosing the option that is easier to undo, and record the choice in the log.

While an approved plan is being built, this skill decides when to ask, stop and report, also where `code-and-check` says otherwise:

- `PLAN.md` is the only plan. Do not write a second one for a step.
- The log line replaces the report after each change. What was not verified goes into its comment.
- An unclear detail is settled and logged, as described here.
- Advice such as an independent review of risky code is collected for the final report.

When the code contradicts the plan, update the architecture first, then the open steps, keep their order valid and continue. Finished steps and their log stay as they are. If a finished module has to change, add a new step for it and for the modules that use it, placed before the steps that need the change.

Decisions listed in the plan are the user's: stack, database, public interfaces, security boundaries, data migration. Do not replace one of them on your own. Everything smaller is yours to change.

If a step still fails after three different attempts, stop. Mark it `[!]` in the plan with what was tried and the last error, then ask one question with a recommended way forward. After the answer, continue from that step.

Stop early only when:

- the next action is external or cannot be undone, and the approved plan does not list it
- a password, key or access is missing and no other step can proceed
- a step has failed three different attempts
- the result cannot be reached without changing the goal, the scope or a decision listed in the plan
- the user or a budget limit stops the work

Then say what is needed in one message, with the finished steps already logged.

## 7. Log every finished step

Add one line under the step when it closes:

```
- [x] 2. Read one day of orders | needs: 1 | check: totals match the sample
  - 2026-12-24 | harness: Claude Code | model: claude-opus-5-6 | pytest: 14 passed | dates are stored in UTC
```

- **Date:** from the system clock, not from memory.
- **Harness:** the tool running the agent, such as Claude Code, Codex or Cursor.
- **Model:** the exact name given by the environment or the harness. If either is not known, write `unknown` rather than guess.
- **Result:** the check that ran and its outcome.
- **Comment:** optional and short. Use it for a choice made on the way, a surprise or a limitation that the next agent needs.

Tick a box only after its check has passed. Write the line when the step closes, not at the end, so that another agent can continue from the file at any moment. Keep lines written by other agents.

## 8. Finish

Run every "Done when" check again on the final state. Compare the real files with the tree in the plan and count the lines of the code files. Explain any file left over 400. Follow the `README` from the start in a clean copy and fix whatever does not work as written. If all pass, set `Status: done <date>`. If not, add the missing steps and continue.

Report briefly in the user's language: what works now, which checks ran, what was not verified, the choices made without asking, and any advice collected on the way.