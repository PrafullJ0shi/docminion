# How to set up docminion

Install Python 3.11 or newer, then:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

For a credential-free configuration check:

    openminion config init --provider echo --force

That writes project-local files under `.openminion/`, which are gitignored.

For a Cortensor Portal model run, put a Mainnet/Portal key in
`/workspace/secrets/cortensor_api_key` (mode 600, one line) or in
`CORTENSOR_API_KEY`, then:

    openminion setup --provider cortensor-portal --model oss-20b --no-chat
    python src/agent.py "How do I configure Portal?"

Follow OpenMinion and Cortensor on GitHub and on X, as the official brief asks.
