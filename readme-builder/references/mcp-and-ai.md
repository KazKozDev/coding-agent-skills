# MCP servers, AI agents, and automation

Before installation, explain what the software can do with the reader’s data. Trace file operations, network requests, token scopes, and logging in the code.

- Which files, accounts, and APIs can it read, change, send, or delete?
- Which actions require confirmation? Is a dry run available?
- What reaches the author, an API, the client, the model provider, logs, or telemetry?
- Which keys are required, where are they kept, and what minimum access do they need?
- What costs money? Give typical costs only if measured.
- How can a user stop the process, revoke access, or remove data?

A local server can still send excerpts to a cloud model through its client. State any gaps in your evidence.

## MCP servers

1. Say what the client can do and show a plain-language request with its result.
2. Summarize permissions and data flow before setup.
3. Give requirements, configuration, and the configuration file location for one client. Link to alternatives or put them in a details block.
4. Confirm the transport (stdio or HTTP) in code and check the client’s current documentation. Explain placeholders such as `YOUR_API_KEY` and `/absolute/path/to/notes`.
5. Give a safe request that invokes a registered tool and describe the expected response. Starting the server alone leaves tool use untested.
6. Compare the tool table with actual registrations. Include each name, purpose, and side effect.
7. Mention known setup failures, such as a relative path, runtime mismatch, or missing environment variable.

## AI agents

Show one complete task from input through actions to result. Identify known failure modes, what the user should check, and which actions require approval. Separate supported models from those tested. For performance claims, include the dataset, date, and command to repeat the measurement.

## Automation

Explain the trigger, repeat runs, partial failures, a harmless trial, and how to disable the process.
