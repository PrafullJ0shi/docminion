# Method

1. Pin `openminion==0.1.22`. Put two read-only tools over `knowledge/*.md`. Reject any path that leaves that folder.
2. Wrap the tools with the official `@tool` decorator and run them through `Agent` in a `with` block, with an explicit `session_id` and a turn timeout.
3. Default documentation and the recorded demo use the official `echo` provider, which needs no key. A Portal run is documented and waits on `CORTENSOR_API_KEY`.
4. Record building-block findings in `docs/FINDINGS.md`.
