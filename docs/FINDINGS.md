# Building blocks tested, and what we learned

Required by Cortensor Hackathon #5: what was used, what worked, what did not, and actionable feedback.

## Building blocks tested

- OpenMinion Python SDK 0.1.22 (`Agent`, `@tool`, `session_id`, `forced_tools`, `timeout_seconds`, `ProviderError`, `TurnTimeoutError`).
- Project-local configuration via `openminion config init --provider echo --force`.
- Read-only tools over a local knowledge folder (`list_docs`, `read_doc`), with path-escape checks.
- An explicit session id (`docminion-demo`) and context-manager cleanup of the runtime.

Portal, the Cortensor router, Gemma4, Corgent, Bardiel, memory stores beyond the default session, delegation and approvals were not exercised in this run, because no Portal key was present and no local router was running.

## What worked

- `pip install openminion==0.1.22` on Python 3.13.5 succeeded. `from openminion import Agent, ProviderError, TurnTimeoutError, tool` imported cleanly.
- `openminion setup --list-providers` listed `cortensor-portal` and `cortensor-router` as documented, including `CORTENSOR_API_KEY` and the Portal endpoint https://api.cortensor.app/v1.
- `openminion config init --provider echo --force` initialised a project-local `.openminion/` directory (agents.json and a state database). It did not need a key.
- `Agent.run(...)` with the echo provider returned HTTP-success style output: `ok: true`, a `session_id` that matched the one requested, and a `run_id`. The runtime closed without error when leaving the `with` block.
- The two tools are unit-tested without a model and reject `../` paths and unknown filenames.

A recorded echo turn from 1 December 2026 is in `docs/data/echo-run.json`. The text was `openminion: How do I set up a credential-free echo run?`.

## What did not, or only partly, work

- Official docs say the echo provider "does not call a model and cannot prove model-selected tool use." That matched this run: the returned text was the prompt with an `openminion:` prefix. There is no sign that `list_docs` or `read_doc` was called, even with `--force-tools`.
- The published binary installer story is unrelated to OpenMinion, but one setup surprise: `openminion config init` writes `.openminion/` in the current working directory. That is easy to commit by accident (it can include identity material). The path should be called out more loudly in the quickstart.
- `openminion config init` did not honour `XDG_CONFIG_HOME` in this environment when a project directory was current. That may be intended, but it surprised this run.
- A real Portal or other model-backed turn was not run. No `CORTENSOR_API_KEY` was present, and this project will not spend personal funds on a commercial API. Official rules say Portal is optional for qualification while access is limited, and participants without access will not be penalized on the core score.

## Actionable feedback

1. Make the echo provider, or a documented “tools-only” fixture, print which tools were invoked even when no model is configured. That would let a hackathon entry prove tool wiring without a key.
2. Warn in `config init` when it writes `.openminion/` inside a git working tree, and add a one-line note to the Python SDK quickstart: “add `.openminion/` to `.gitignore`.”
3. Keep Portal optional in the hackathon brief (this is already helpful) and publish a one-page “no key? here is a complete echo path plus what it cannot prove” so first-time builders do not think they have failed.

## Security

No keys were printed or committed. If a later Portal run is added, keep the key in `/workspace/secrets/cortensor_api_key` or `CORTENSOR_API_KEY`, never in the repository.
