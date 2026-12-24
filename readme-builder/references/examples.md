# Opening examples

These projects and outputs are fictional. Use the patterns and replace every example with evidence from the actual project.

## CLI

“Powerful, flexible file management” leaves readers guessing whether their files are safe. Lead with the effect of the first command.

````markdown
# tidydl

Sort your Downloads folder by file type and month. The first run previews moves and leaves your files in place.

Requires Node.js 20+.

```sh
npx tidydl ~/Downloads
```

```text
47 files → 5 folders
  Images/2026-03     21
  Documents/2026-03  14
  ...
Preview only. Add --apply to move the files.
```

Undo the last run with `npx tidydl undo`. Sorting runs only when you start it.
````

## Library

“A convenient date API” tells the reader little. Show the unusual input and pin the clock so the result is repeatable.

````markdown
# quando

Convert everyday phrases such as “tomorrow at nine” into Python datetime values.

```sh
pip install quando
```

```python
from datetime import datetime
from quando import parse

parse("tomorrow at 9 am", now=datetime(2026, 3, 1))
# datetime.datetime(2026, 3, 2, 9, 0)
```

This example supports English only. For ISO dates, Python already has `datetime.fromisoformat`.
````

## Web app

A list of frameworks gives no sense of what someone can do. Show the first screen and what readers will find after setup.

````markdown
# Shelf

Keep a shared list of family books and see who borrowed each one.

![Book list showing two borrowers](docs/shelf.png)

## Run locally

Requires Docker. This demo has no login, so keep it off the public internet.

```sh
docker compose up
```

Open http://localhost:3000 to see ten sample books.
````

## Learning project

“See a seven-day forecast in your terminal. I built this Python course project to learn asynchronous requests and caching.”

Follow with output, a command to run it, and a link to the most interesting code.

## MCP server

```markdown
# notes-mcp

Search a folder of Markdown notes from your MCP client.

> What did I decide about moving? The answer cites 2026-02-10.md and plans/move.md.

The server can only read the selected folder. It makes no network requests itself. Your client and its model receive matching passages.
```

Follow with client setup and a request that actually calls the search tool.

## Support comparisons with facts

- Replace “better than alternatives” with a concrete distinction, such as a single-file index that works offline.
- For speed claims, give the workload, runtime, hardware, and a link to the measurement.
- Show ease of use with one working command.
- Link to a dated release if maintenance status matters.

Check any claim about another project before including it.
