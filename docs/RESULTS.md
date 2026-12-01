# Results

- `python -m unittest tests/test_tools.py` reports 2 passed, 0 failed (run on 1 December 2026, Python 3.13.5, OpenMinion 0.1.22).
- An echo-provider SDK run the same day returned `ok: true`, `session_id` `docminion-demo`, and the echoed prompt. See `docs/data/echo-run.json`. No provider key was present. The echo path did not call the knowledge tools.
- No Portal or other paid-model run was recorded.
