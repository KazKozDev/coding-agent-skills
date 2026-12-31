# Simple Coding Agent Skills

A collection of four agent skills for Claude Code and Codex, written in the SKILL.md format. Plan features, test code changes, verify claims against sources, and write READMEs.

`code-and-check` draws on published studies and coding benchmarks, including SWE-bench. See the [research notes](RESEARCH.md) for the results and their limits.

![An animated asterisk plans the work, runs tests, checks a source and writes the docs](assets/skills-demo.gif)

## Install skills for Claude Code and Codex

The commands below use Claude Code. For Codex, replace `~/.claude/skills` with `~/.codex/skills` throughout.

```bash
git clone https://github.com/KazKozDev/coding-agent-skills.git
mkdir -p ~/.claude/skills
cp -Ri coding-agent-skills/{plan-and-build,code-and-check,trace-and-verify,readme-builder} ~/.claude/skills/
```

Start a new session in your project and try one of these prompts.

## 1. [`plan-and-build`](plan-and-build/SKILL.md)

Project planning for AI coding agents. Break large features into ordered, testable steps. Once you approve PLAN.md, the agent builds, tests and records each step. Another agent can resume from the same file.

“Use plan-and-build to let me export one month of expenses as a CSV. Show me the plan before you start coding.”

## 2. [`code-and-check`](code-and-check/SKILL.md)

Automated verification for code changes. Reproduce bugs, run regression tests and check the results. The agent reports what passed, what failed and what it couldn’t check.

“Use code-and-check to fix a blank CSV when a month has no expenses. Keep the date and amount headers and add a regression test.”

## 3. [`trace-and-verify`](trace-and-verify/SKILL.md)

Fact-checking for AI agents. Trace claims to primary sources and evaluate the evidence. The agent looks for independent results, links to sources and suggests more precise wording when a claim goes too far.

“Use trace-and-verify to check the claim in this report that CSV export is twice as fast. Which versions did they compare? Did they test more than one file size?”

## 4. [`readme-builder`](readme-builder/SKILL.md)

Write, improve and audit GitHub READMEs using repository code, tests and documentation. In an audit, the agent flags inaccurate instructions and suggests corrections without editing any files.

“Use readme-builder to compare the CSV example in our README with the actual export. List any differences without editing files.”

## Limitations

- Agents can skip steps. Check the reported commands and any gaps in verification.

## Contributing

New here? Pick a [good first issue](https://github.com/KazKozDev/coding-agent-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) or [share your results](https://github.com/KazKozDev/coding-agent-skills/issues/9). See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and checks.

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
  <img src="assets/wordmark-light.svg" alt="Coding Agent Skills" width="640">
</picture>

[![Claude Skills](https://img.shields.io/badge/Claude%20Skills-333?style=flat-square&logo=claude&logoColor=D97757)](https://code.claude.com/docs/en/skills)
![License: MIT](https://img.shields.io/badge/License-MIT-333?style=flat-square)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-333?style=flat-square&logo=python&logoColor=fff)

[Issues](https://github.com/KazKozDev/coding-agent-skills/issues) · [LICENSE](LICENSE) · [Research notes](RESEARCH.md) · [Evaluation cases](readme-builder/evals/README.md) · [LinkedIn](https://www.linkedin.com/in/kazkozdev/)

</div>
