# docminion — design

## What it is

docminion is a small documentation assistant built on the OpenMinion 0.1 Python SDK. It answers questions about its own knowledge folder by calling two tools, `list_docs` and `read_doc`, inside an explicit session. The useful, repeatable workflow is: ask a setup question, let the agent read the matching note, and return a cited answer.

This is the entry for Cortensor Hackathon #5.

## Colour and type

- Paper `#F6F2EA`, ink `#1A1916`, muted `#5E5A52`, line `#D9D3C7`.
- One accent: `#3A2C1A`, with a darker companion `#C4B08A` on the dark banner only.
- Display: Gabarito. Body: Atkinson Hyperlegible. IBM Plex Mono only for commands.
- No gradients, no glows, no emoji.

## Honesty

- Tools and the SDK wiring are tested without a paid model. The official `echo` provider proves configuration, sessions and a clean runtime shutdown. It echoes the prompt and does not exercise model-selected tool use.
- A real model-backed demo needs a provider key. Preferred for this hackathon: `CORTENSOR_API_KEY` at `/workspace/secrets/cortensor_api_key` or in the environment, then `openminion setup --provider cortensor-portal --model oss-20b --no-chat`. Portal access is optional for qualification while capacity is limited; official rules say participants without access will not be penalized.
- Do not spend personal funds on a model API. If Portal or another provider asks for a card or a paid plan, stop and submit the echo path with this gap stated.
