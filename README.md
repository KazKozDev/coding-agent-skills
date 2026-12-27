# Coding Agent Skills

Make your coding agent plan before it builds, prove a fix with a check, trace claims to their sources, and write a README from your repository.

I built these skills to bring practical methods from my work in AI evaluation to everyday development.

[![Four skills in action — plan a CSV fix, run tests, check an Excel claim and document the output](assets/promo.gif)](assets/promo.mp4)

[Watch the example (16s, MP4)](assets/promo.mp4)

The commands below use Claude Code. For Codex, replace `~/.claude/skills` with `~/.codex/skills` throughout.

```bash
git clone https://github.com/KazKozDev/coding-agent-skills.git
mkdir -p ~/.claude/skills
cp -Ri coding-agent-skills/{plan-and-build,code-and-check,trace-and-verify,readme-builder} ~/.claude/skills/
```

Start a new session in your project and try one of the prompts below.

## [plan-and-build](plan-and-build/SKILL.md) — Plan and build a large change

> Use plan-and-build to design a macOS app for tracking expenses offline. Show me how the app will store data and where each part of the code will live. Stop after writing PLAN.md.

The agent writes the architecture and an ordered checklist to `PLAN.md`. Each step has a check, such as reopening the app to confirm a saved expense is still there.

After approval, the agent works through the checklist and logs each result.

**Example entry**

```text
- [x] 2. Read one day of orders | needs: 1 | check: totals match the sample
  - 2026-12-24 | harness: Claude Code | model: claude-opus-5-6 | pytest: 14 passed
```

The agent pauses after three failed approaches or before an unplanned external or irreversible action.

**Switching agents?** Ask another agent with the skill installed to continue from `PLAN.md`. It rechecks the last completed step and resumes at the first open one.

## [code-and-check](code-and-check/SKILL.md) — Fix and verify code

> Use code-and-check to fix CSV export. When there are no expenses, the file should still contain the column names.

The agent checks existing behavior before editing. For bugs, it reproduces the failure and reruns the same check after the fix.

**Example report**

```text
Changed: Empty CSV exports now include the column names.
Verified: The new test failed before the fix and passed afterward. All 18 export tests passed.
Not verified: I couldn’t test the download button without a running app.
```

## [trace-and-verify](trace-and-verify/SKILL.md) — Check claims against primary sources

> Use trace-and-verify to review this report. It says the new exporter is twice as fast. What did the authors measure, and has anyone else confirmed it?

The agent compares each claim with the original measurements, looks for independent studies and links to the sources it checked.

**Example finding**

> Status: preliminary. The authors measured a 2× speedup on one file with a million rows and did not test smaller files. No independent repeat was found. Supported wording: “The new exporter was twice as fast on the authors’ million-row test.”

If the agent can’t open a source, it marks the claim as unknown.

## [readme-builder](readme-builder/SKILL.md) — Write or audit a README

> Use readme-builder to audit this README. Try the quick start, flag unsupported claims, and suggest fixes. Leave the files unchanged.

The agent checks claims against the repository and ranks findings by impact. Each includes a location, evidence and a suggested fix. Audits leave files unchanged.

## Limitations

- Agents can skip steps. Check the reported commands and any gaps in verification.
- These skills haven’t been benchmarked. The [research notes](RESEARCH.md) cover other methods.

---

<div align="center">

![License: MIT](https://img.shields.io/badge/License-MIT-333?style=flat-square)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-333?style=flat-square&logo=python&logoColor=fff)

[Issues](https://github.com/KazKozDev/coding-agent-skills/issues) · [LICENSE](LICENSE) · [Research notes](RESEARCH.md) · [Evaluation cases](readme-builder/evals/README.md) · [LinkedIn](https://www.linkedin.com/in/kazkozdev/)

</div>
