<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.png">
    <img alt="docminion: an OpenMinion documentation assistant" src="docs/assets/banner-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3A2C1A"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-3A2C1A">
  <img alt="OpenMinion SDK 0.1.22" src="https://img.shields.io/badge/OpenMinion%20SDK-0.1.22-3A2C1A">
  <img alt="Tests: 2 passed" src="https://img.shields.io/badge/tests-2%20passed-3A2C1A">
  <img alt="Model run: echo provider only" src="https://img.shields.io/badge/model%20run-echo%20only-3A2C1A">
</p>

# docminion: a tool-using AI documentation assistant built on the OpenMinion Python SDK

**docminion** is a small AI agent that answers setup questions by reading a local folder of
Markdown documentation through two tools, `list_docs` and `read_doc`. It is built with the
[OpenMinion](https://www.openminion.com) Python SDK and can run on the
[Cortensor](https://www.cortensor.network) decentralized inference network through the
Cortensor Portal provider. It also documents, in [docs/FINDINGS.md](docs/FINDINGS.md), what
worked and what did not when building on the SDK.

**Project page:** [prafullj0shi.github.io/docminion](https://prafullj0shi.github.io/docminion/)

![The docminion project page](docs/assets/demo.png)

## What it does

- Registers two read-only tools with the SDK: `list_docs` lists the files in `knowledge/`, and
  `read_doc` returns one of them. Both refuse `../` paths and unknown names.
- Runs one question inside an explicit session (`docminion-demo`) with a timeout, and prints the
  result as JSON.
- `--force-tools` asks the SDK to call both tools on the turn; `--record FILE` saves the result.
- Reads a Cortensor Portal key from `CORTENSOR_API_KEY` when present, and never prints it.

## Why it matters

Assistants that answer from documentation should show which files they read, and should not be
able to read outside the folder they were given. docminion is a minimal, tested example of that
pattern on a new agent SDK, with written findings that other builders can use.

## Status

Version 0.1.0. What is true today ([full results](docs/RESULTS.md)):

- The tool tests report **2 passed, 0 failed** (Python 3.13.5, OpenMinion 0.1.22).
- An SDK run with the credential-free echo provider on 1 December 2026 returned `ok: true` and
  the requested session id ([docs/data/echo-run.json](docs/data/echo-run.json)).
- The echo provider does not call a model, so it **did not call the tools**. A model-backed
  Cortensor Portal run has not been recorded yet.

## Quick start (Windows)

You need [Python 3.10+](https://www.python.org/downloads/) and [Git](https://git-scm.com). In
PowerShell:

```powershell
git clone https://github.com/PrafullJ0shi/docminion
cd docminion
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
openminion config init --provider echo --force
python src/agent.py "How do I set up a credential-free echo run?"
```

On macOS and Linux, use `python3 -m venv .venv` and `source .venv/bin/activate`.
`config init` writes a `.openminion/` folder in the current directory; it is in `.gitignore`.

## Usage

```powershell
python src/agent.py "Which providers can I use?"
python src/agent.py "How do I set up a credential-free echo run?" --force-tools --record run.json
python src/agent.py --help
```

Model-backed run with a free Cortensor Portal key (see [docs/KEY.md](docs/KEY.md)):

```powershell
$env:CORTENSOR_API_KEY = "your-key"
openminion setup --provider cortensor-portal --model oss-20b --no-chat
python src/agent.py --force-tools
```

## How it works

```mermaid
flowchart LR
  Q["question"] --> A["OpenMinion Agent<br/>session docminion-demo"]
  A -->|"tool call"| L["list_docs()"]
  A -->|"tool call"| R["read_doc(name)"]
  L --> K["knowledge/*.md"]
  R --> K
  A --> P["provider: echo or<br/>Cortensor Portal"]
  A --> J["JSON result"]
```

The tools are plain Python functions in `src/tools.py`, tested without a model. `src/agent.py`
wraps them with the SDK's `@tool`, runs the turn and closes the runtime. Details:
[docs/METHOD.md](docs/METHOD.md).

## Tests

```powershell
python -m unittest tests/test_tools.py
```

Result on 1 December 2026: 2 passed, 0 failed. `pytest -q` runs the same tests.

## Project structure

```text
src/agent.py          CLI and OpenMinion agent
src/tools.py          list_docs and read_doc, with path checks
knowledge/            the Markdown the assistant reads
docs/FINDINGS.md      what worked, what did not, feedback for the SDK
docs/data/echo-run.json  recorded echo-provider run
docs/index.html       project page
tests/test_tools.py   tool tests
```

## Documentation

[Findings](docs/FINDINGS.md) · [Method](docs/METHOD.md) · [Results](docs/RESULTS.md) ·
[Roadmap](docs/ROADMAP.md) · [Key setup](docs/KEY.md) · [Changelog](CHANGELOG.md) ·
[Design notes](DESIGN.md)

## Roadmap

- Record a model-backed Cortensor Portal run with `--force-tools` and replace the echo record with
  a redacted receipt.
- Add more documentation sets and a test that checks the answer cites the file it read.

## Limits

- No model-backed run yet, so tool use chosen by a model has not been shown.
- The knowledge folder has three short files; answers are only as good as those files.
- OpenMinion is at 0.1; the SDK calls used here may change.

## Credits

Built on the OpenMinion Python SDK. Fonts: Gabarito and Atkinson Hyperlegible (SIL Open Font
License). This project was built with AI-assisted coding. Every figure in this README comes from
a script in this repository and can be re-run.

## Licence

MIT. See [LICENSE](LICENSE).
