# docminion

A documentation assistant built with the [OpenMinion 0.1 Python SDK](https://www.openminion.com/docs/getting-started/quickstart-programmatic/). It answers setup questions by reading a local knowledge folder through two tools, inside an explicit session.

This is the entry for [Cortensor Hackathon #5](https://docs.cortensor.network/community-and-ecosystem/hackathon/hackathon-5).

![docminion](docs/assets/banner-light.png)

**Demo:** https://prafullj0shi.github.io/docminion/
**Findings:** [docs/FINDINGS.md](docs/FINDINGS.md)

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt   # pins openminion==0.1.22
python -m unittest tests/test_tools.py
openminion config init --provider echo --force
python src/agent.py "How do I set up a credential-free echo run?"
```

`python -m unittest tests/test_tools.py` reports 2 passed, 0 failed.

## Model-backed run (optional)

Official rules ask for a real model-backed demo when you have access, and say Portal is optional while capacity is limited. Put a free Portal key at `/workspace/secrets/cortensor_api_key` or in `CORTENSOR_API_KEY` (never in git). Then see [docs/KEY.md](docs/KEY.md). If a provider asks for a card or a deposit, stop.

An echo-provider recording from 1 December 2026 is in [docs/data/echo-run.json](docs/data/echo-run.json). Echo returned the prompt and did not call the tools. That matches the official warning that echo cannot prove model-selected tool use.

## What to submit

A public repo, a 1–5 minute demo, a short SDK workflow explanation (this README), [docs/FINDINGS.md](docs/FINDINGS.md), and a DoraHacks BUIDL. Official docs also mention a pull request to a dedicated Hackathon #5 repository; confirm that URL on the brief or in Discord before opening one.

This project was built with AI-assisted coding. Official rules allow that, provided the work can be explained and demonstrated. Every figure in this README comes from a script in the repository and can be re-run.

## Licence

MIT. See [LICENSE](LICENSE).
