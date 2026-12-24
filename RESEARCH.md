# Why code-and-check asks the agent to run the code

Imagine you ask an agent to fix an empty CSV export. It says the bug is fixed. What would let you trust that answer?

For me, the most useful thing to see is the same export before and after the edit. Before, the file was blank. After, it contained the column names. If the agent only tested the export function, I also want to know that nobody clicked the download button.

That’s the idea behind [code-and-check](code-and-check/SKILL.md). These notes cover the research behind the workflow and newer findings that point to its limits. None of these studies evaluated the skill itself.

## 1. Give the agent something concrete to debug

[Chen et al., *Teaching Large Language Models to Self-Debug*](https://arxiv.org/pdf/2304.05128#page=9) compared several ways to help models revise their code. Here are three results for GPT-4 on MBPP, a set of small Python programming tasks. See Table 2(c).

| What GPT-4 had to work with | Tasks solved |
|---|---:|
| Initial solution | 72.8% |
| A simple signal that the solution was wrong | 78.8% |
| Feedback from running unit tests | 80.6% |

Debugging with test feedback improved the score by 7.8 percentage points over the initial solution. The difference between the two feedback methods was smaller, at 1.8 points. That distinction matters because a chance to revise the code already helped in this experiment.

**In the skill**, the agent runs a focused check, reads the actual error, makes a change, and repeats the check. If your project has no tests, running the program on a small input can give the agent something concrete to work with.

## 2. Check whether the test can catch the bug

[Alshahwan et al., *Automated Unit Test Improvement using Large Language Models at Meta*](https://arxiv.org/abs/2402.09171) evaluated generated tests for Instagram Reels and Stories. Of the generated test cases, 75% built successfully, 57% passed reliably, and 25% increased code coverage.

Coverage tells you which code ran. A test can run the export function and still miss a blank file if it only checks that the file exists.

**In the skill**, the agent tries to reproduce a bug before fixing it. For the CSV example, the test should check the actual column names. Seeing that test fail on the original code helps show that it catches the problem you reported.

## 3. Know when to stop guessing

[Kamoi et al., *When Can LLMs Actually Correct Their Own Mistakes?*](https://arxiv.org/abs/2406.01297) reviewed research on how models correct mistakes. They found stronger support for correction when the model had reliable outside feedback, such as a test result. Asking a model to judge its own answer worked in more limited settings.

**In the skill**, after three failed attempts at the same problem, the agent steps back and revisits its assumptions. If it has no new evidence, it reports the failing command, the error, and what it ruled out. That gives you a starting point if you need to take over.

## 4. Can a test help you choose the right fix?

In [*Demystifying LLM-Based Software Engineering Agents* (FSE 2025, Table 4)](https://lingming.cs.illinois.edu/publications/fse2025.pdf#page=15), the researchers gave Agentless several candidate fixes per issue. They compared three ways of picking a fix on the same 300 SWE-bench Lite issues.

| How Agentless picked a fix | Issues resolved |
|---|---:|
| Majority vote among candidates | 77 of 300 (25.7%) |
| Also use existing tests to filter out fixes that break other behavior | 81 of 300 (27%) |
| Also use generated tests that reproduce the reported bug | 96 of 300 (32%) |

The last step helped resolve 15 more issues, a gain of 5 percentage points. Generating reproduction tests also cost more. The experiment leaves open how much a solo developer would gain when working on one fix at a time.

**In the skill**, the two kinds of checks answer different questions. Does the empty CSV now have a header? Do exports with real expenses still contain all the rows?

## 5. Is it worth writing a new test file every time?

A [2026 preprint on agent-generated tests](https://arxiv.org/abs/2602.07900v3) compared prompts that encouraged or discouraged writing new test files against a baseline prompt. Across four models, the number of issues solved differed from baseline by 0 to 13 out of 500 per model on SWE-bench Verified. The researchers found no statistically significant difference in tasks solved. For three models, API calls or token use changed substantially.

The two studies asked different questions. Agentless used tests to choose between fixes. The 2026 study changed how often agents wrote new test files. An agent can still run an existing test or try a small example without creating a file.

**For a solo developer**, a useful request is “Show me the empty export before and after the fix.” If that bug is likely to come back, ask the agent to keep the check as a regression test.

## 6. Did the agent actually follow the instructions?

In [*Coding Agents (Don't) Adhere to Process Requirements* (December 2026 preprint)](https://arxiv.org/abs/2612.12229), researchers ran four models with mini-SWE-agent on 100 SWE-bench Pro tasks. With the original instructions, average adherence ranged from 38.4% to 52.5% across models. These percentages measure how often agents followed the evaluated instructions. They don’t tell us how many bugs the agents fixed.

**In the skill**, the final report asks for the commands the agent ran, their results, and any gaps. If a change matters, you can rerun the named check yourself. For example, if the report only mentions a test of the export function, try downloading the file from the app too.

## What I chose for solo projects

The three-attempt rule is a practical limit I picked. The studies don’t establish an ideal number of retries. I also chose to keep the workflow small enough for everyday use.

- A typo needs a quick check. A change to shared code may need the full test suite.
- Running checks before editing helps separate existing failures from new ones.
- The final report names anything the agent couldn’t verify, so you know what still needs attention.

The benchmark results above tell us about specific models and tasks. To measure this skill’s effect, we’d need to compare the same agent on similar real project tasks with and without the skill, then independently check the fixes and record the time and cost.
