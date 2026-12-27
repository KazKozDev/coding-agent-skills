# Coding Agent Skills

Four skills for Claude Code and Codex. Use them to plan a feature, test a fix, check a claim or write a README.

As an AI Evaluation Engineer, I designed these skills around common agent failure modes, including incomplete tasks, unverified code changes, unsupported claims, and unnecessary context.

I drew on [published research and benchmark results](RESEARCH.md) to trim instructions that duplicate or interfere with what the agent harness already does.

![Four skills in action — plan a CSV fix, run tests, check an Excel claim and document the output](assets/promo.gif)

The commands below use Claude Code. For Codex, replace `~/.claude/skills` with `~/.codex/skills` throughout.

```bash
git clone https://github.com/KazKozDev/coding-agent-skills.git
mkdir -p ~/.claude/skills
cp -Ri coding-agent-skills/{plan-and-build,code-and-check,trace-and-verify,readme-builder} ~/.claude/skills/
```

Start a new session in your project and try one of these prompts.

## 1. [`plan-and-build`](plan-and-build/SKILL.md)

The agent breaks a feature into steps and saves them in PLAN.md. You review the plan once. The agent then builds, tests and records each step. Another agent can resume from the same file.

“Use plan-and-build to let me export one month of expenses as a CSV. Show me the plan before you start coding.”

## 2. [`code-and-check`](code-and-check/SKILL.md)

The agent reproduces a bug, fixes it and runs the same test again. It reports what passed, what failed and what it couldn’t check.

“Use code-and-check to fix a blank CSV when a month has no expenses. Keep the date and amount headers and add a regression test.”

## 3. [`trace-and-verify`](trace-and-verify/SKILL.md)

The agent follows a claim back to its original source, checks what was measured and looks for independent results. You get source links and a more precise claim if the original goes too far.

“Use trace-and-verify to check the claim in this report that CSV export is twice as fast. Which versions did they compare? Did they test more than one file size?”

## 4. [`readme-builder`](readme-builder/SKILL.md)

The agent writes a README from the code and tests, or reviews an existing one. In an audit, it points out inaccurate instructions and suggests corrections without editing any files.

“Use readme-builder to compare the CSV example in our README with the actual export. List any differences without editing files.”

## Limitations

- Agents can skip steps. Check the reported commands and any gaps in verification.

---

<div align="center">

[![Claude Skills](https://img.shields.io/badge/Claude%20Skills-333?style=flat-square&logo=claude&logoColor=D97757)](https://code.claude.com/docs/en/skills)
![License: MIT](https://img.shields.io/badge/License-MIT-333?style=flat-square)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-333?style=flat-square&logo=python&logoColor=fff)

[Issues](https://github.com/KazKozDev/coding-agent-skills/issues) · [LICENSE](LICENSE) · [Research notes](RESEARCH.md) · [Evaluation cases](readme-builder/evals/README.md) · [LinkedIn](https://www.linkedin.com/in/kazkozdev/)

</div>
