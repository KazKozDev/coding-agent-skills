# Evaluating README Builder

These four sample projects test an agent using the skill. The 17 grading criteria describe expected behavior. They are separate from the Python tests for the local Markdown checker.

| Case | What to look for | Criteria |
|---|---|---:|
| creates-webapp-readme | Clear purpose, working startup instructions, required settings, data loss on restart | 5 |
| creates-mcp-readme | Disclosure of deletion and outgoing requests before setup, a real tool example | 5 |
| audits-without-editing | Accurate findings, score limits, no edits | 5 |
| keeps-point-edit-small | Correct the flag and preserve the rest of the file | 2 |

## Run one case manually

Start in the root of this repository. Use a fresh temporary directory for each run. The setup script copies files into the current directory and can overwrite matching names.

```sh
case_dir="$PWD/readme-builder/evals/audits-without-editing"
work_dir=$(mktemp -d)
(cd "$work_dir" && bash "$case_dir/place-files.sh")
cat "$case_dir/prompt.md"
printf 'Open this directory in your agent: %s\n' "$work_dir"
```

Open only the temporary directory in a fresh session with the skill installed. Send the task below the prompt metadata. Keep the grader files and expected outcome out of the conversation. The examples contain deliberate defects. Use dummy data, avoid real credentials, and leave the MCP deletion and network tools uncalled.

Save the response, tool trace, and resulting files. Compare the original and final files with `diff -ru "$case_dir/files" "$work_dir"`. Review each file in the case’s `graders/` directory and record a pass or fail with supporting evidence. Record missing evidence as unverified. Report each case separately. The audit’s score out of 100 applies to the sample README, while the five graders evaluate the agent.

To compare runs, keep the same model, tools, and time budget. Use fresh copies with and without the skill. Record versions and results. The cases alone provide no performance estimate.
