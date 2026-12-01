# Where a Cortensor Portal key goes

docminion can run without a key, using the official echo provider. A real model-backed demo, which official rules ask for when you have access, needs a Portal key.

1. Obtain a Cortensor Portal key only if it is genuinely free (official Discord / hackathon access). If a page asks for a card or a deposit, stop.
2. Put the key in **one** of these places, never in git:
   - `/workspace/secrets/cortensor_api_key` — mode 600, one line, no quotes
   - or the environment variable `CORTENSOR_API_KEY`
3. In this repository, with the venv active:

       openminion setup --provider cortensor-portal --model oss-20b --no-chat
       python src/agent.py --force-tools "How do I configure Portal?"

The agent reads the environment variable first, then the file, and never prints the key.
