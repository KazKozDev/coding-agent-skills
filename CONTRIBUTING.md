# Contributing

Bug reports, eval cases, documentation fixes, and results from real tasks are welcome.

## Pick a task

Start with a [good first issue](https://github.com/KazKozDev/coding-agent-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and comment that you’re taking it. For a new skill or a large change to an existing one, open an issue first so we can agree on the scope.

If you tried a skill and have no code to add, [share your results](https://github.com/KazKozDev/coding-agent-skills/issues/9).

## Run the checks

You need Python 3.9 or newer. There are no packages to install. From the repository root, run:

```sh
python3 -m unittest discover -s readme-builder/tests -v
python3 readme-builder/scripts/check_readme.py README.md --root .
```

CI runs both on each pull request. It runs the tests on Linux, Windows and macOS, with Python 3.9 and the newest stable version.

## What to include

- **Checker fix:** a regression test that fails before the fix. Use only the Python standard library.
- **Skill change:** the problem you saw, the agent and model you used, and what changed after the edit. Keep instructions short, because agents load them into context.
- **Eval case:** a small sample project and criteria that someone can judge from the result. Follow the [existing cases](readme-builder/evals/README.md).
- **Research claim:** a link to the primary source.

Keep each pull request to one topic. Say what you ran and what you couldn’t check. If an agent helped write the change, review it yourself before submitting.

Contributions are released under the [MIT License](LICENSE).
