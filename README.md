# Agent Work Skills

Four skills that help AI agents plan a project, check code, verify claims, and write a README that readers can follow. Use any one on its own.

As an AI Evaluation Engineer, I work on LLM and agent evaluation, with a focus on reliability, failure modes, and task completion.

I built these skills to bring practical evaluation methods into everyday AI-assisted development, making them accessible to solo developers and vibe coders.

For example, a test can pass even when a CSV export is blank if it only checks that the file exists. If the user needs column names in an empty export, I check the header itself and run the test before and after the fix. The [research notes](RESEARCH.md) explain the thinking behind checks like this.

| When you need to… | Use | What you get |
|---|---|---|
| Start a new app or plan a large change | [plan-and-build](plan-and-build/SKILL.md) | A project layout and a step-by-step plan another agent can pick up |
| Find out whether a fix actually works | [code-and-check](code-and-check/SKILL.md) | A record of what changed, which checks ran, and what’s still untested |
| Decide whether to trust a claim | [trace-and-verify](trace-and-verify/SKILL.md) | Links to original sources and a plain-language explanation of what they support |
| Help new users get started | [readme-builder](readme-builder/SKILL.md) | A README grounded in the project, or a read-only audit with suggested fixes |

## plan-and-build

> Use plan-and-build to design a macOS app for tracking expenses offline. Show me how the app will store data and where each part of the code will live. Stop after writing PLAN.md.

You can review the design before the agent starts building. The agent maps out what each module does, how the modules talk to each other, and which files belong where. It records those decisions in `PLAN.md` at the root of your project.

Each step includes a way to check that it works. For the expense tracker, one check might be “Add an expense, close the app, and reopen it. The expense should still be there.”

Once you approve the plan, the agent works through the steps in order. It records each completed step, the agent and model used, and the check result. It pauses if it gets stuck or needs to change a decision you approved.

**Switching agents midway?** Open the same project in another agent with the skill installed and ask it to continue from `PLAN.md`. It rechecks the last completed step and picks up the first unfinished one. You don’t need to paste the old chat.

## code-and-check

> Use code-and-check to fix CSV export. When there are no expenses, the file should still contain the column names.

The agent runs relevant checks before editing so you can tell which failures were already there. For a bug, it tries to reproduce the problem first, then repeats the same check after the fix. For a refactor, it checks that existing behavior stays the same.

If the project has no tests, the agent can run a small example or add a focused test. It reports anything it couldn’t verify.

**Example report**

```text
Changed: Empty CSV exports now include the column names.
Verified: The new test failed before the fix and passed afterward.
          All 18 export tests passed.
Not verified: I couldn’t test the download button without a running app.
```

For larger projects, you can use both coding skills together. `plan-and-build` tracks what to build next. `code-and-check` guides how to verify each change.

### Why I built code-and-check

When I’m building something on my own, I want to know what the agent actually tried before it tells me a fix works. I built this skill for solo developers and vibe coders who want that answer without having to write a test plan for every change.

One habit I wanted to make easy is reproducing a bug before fixing it. If the empty CSV export already passes the agent’s test, how will you know the fix worked?

In a [2025 study of Agentless](https://lingming.cs.illinois.edu/publications/fse2025.pdf#page=15), researchers compared ways to choose among proposed fixes for 300 issues. Using the project’s existing tests, Agentless solved 81 issues (27%). Adding tests that reproduced the reported bugs brought that to 96 (32%).

That experiment measured how Agentless chose fixes. I haven’t measured the impact of `code-and-check` itself. [Read the research notes](RESEARCH.md) for the evidence, its limits, and the choices I made for solo projects.

## trace-and-verify

> Use trace-and-verify to review this report. It says the new exporter is twice as fast. What did the authors measure, and has anyone else confirmed it?

The agent looks for the original benchmark, paper, or dataset. It checks the numbers, what the authors compared, and whether other teams found similar or conflicting results. For research papers, it also checks whether the work was peer-reviewed.

You get a verdict for each key claim, links to the sources the agent opened, and a more precise wording if the claim goes too far.

**Example finding**

> The authors measured a 2× speedup on one file with a million rows. They didn’t test smaller files. I found no independent repeat. A more precise claim is “The new exporter was twice as fast on the authors’ million-row test.”

You can also use this skill outside software development to check a statistic in a news story or review the conclusions of a research paper.

## readme-builder

> Use readme-builder to audit this README. Try the quick start, flag unsupported claims, and suggest fixes. Leave the files unchanged.

Ask for a new README, a small edit, a translation, or an audit. The agent checks the project’s actual commands and requirements, then explains what a new user should see. It tells you which steps it ran and which it could only inspect.

The bundled checker uses Python 3.9+ with no extra packages. It checks local links, headings, and formatting offline. The agent checks setup instructions separately. If Python is unavailable, the skill calls for a manual review.

[Four evaluation cases](readme-builder/evals/README.md) cover writing, auditing, and keeping a small edit small. To run the checker’s unit tests from the repository root, use `python3 -m unittest discover -s readme-builder/tests`.

## Install

Each skill has its own folder. Copy the whole folder so any supporting files come with it. Download or clone this repository, open a terminal in its root folder, and run the commands for your agent.

If a skill with the same name already exists, review it first. The commands below prompt before overwriting files.

**Codex**

```sh
mkdir -p ~/.codex/skills
cp -Ri plan-and-build code-and-check trace-and-verify readme-builder ~/.codex/skills/
```

**Claude Code**

```sh
mkdir -p ~/.claude/skills
cp -Ri plan-and-build code-and-check trace-and-verify readme-builder ~/.claude/skills/
```

To install just one skill, copy only its folder. For other agents that support `SKILL.md`, copy the folders into the agent’s skills directory. Start a new session and try one of the prompts above.

The skills are instructions your agent follows using its existing tools. Running tests requires a working project environment. Checking outside sources requires web access or documents you provide.
