# The workflow this agent runs

1. The user asks a question about setup, providers, or the knowledge folder.
2. The agent should call `list_docs` to see the available notes.
3. The agent should call `read_doc` with one filename, then answer from that text and name the file.
4. The same `session_id` can be reused so a follow-up question stays in one session.

The tools are read-only. They only open Markdown files inside the `knowledge/` directory of this repository. They reject paths that leave that folder.
