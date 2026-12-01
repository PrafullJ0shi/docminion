#!/usr/bin/env python3
"""Run the documentation assistant through the OpenMinion 0.1 SDK."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from tools import list_docs, read_doc

ROOT = Path(__file__).resolve().parent.parent
KEY_FILE = Path("/workspace/secrets/cortensor_api_key")
INSTRUCTIONS = (
    "You are docminion, a documentation assistant. "
    "For every question, call list_docs, then read_doc on the most relevant file, "
    "then answer only from that file and name it. If the notes do not say, say so."
)


def load_portal_key() -> str | None:
    env = os.environ.get("CORTENSOR_API_KEY", "").strip()
    if env:
        return env
    if KEY_FILE.is_file():
        line = KEY_FILE.read_text(encoding="utf-8").strip().splitlines()[0].strip()
        return line or None
    return None


def build_tools():
    from openminion import tool

    @tool(min_scope="READ_ONLY", idempotent=True)
    def list_docs_tool() -> str:
        """List Markdown filenames in the local knowledge folder."""
        return list_docs()

    list_docs_tool.__name__ = "list_docs"

    @tool(min_scope="READ_ONLY", idempotent=True)
    def read_doc_tool(name: str) -> str:
        """Read one Markdown file from the local knowledge folder by filename."""
        return read_doc(name)

    read_doc_tool.__name__ = "read_doc"
    return [list_docs_tool, read_doc_tool]


def run_question(question: str, session_id: str, timeout: int, force_tools: bool) -> dict:
    from openminion import Agent, ProviderError, TurnTimeoutError

    tools = build_tools()
    kwargs = {
        "instructions": INSTRUCTIONS,
        "tools": tools,
        "session_id": session_id,
    }
    if force_tools:
        kwargs["forced_tools"] = ["list_docs", "read_doc"]
    try:
        with Agent(**kwargs) as agent:
            result = agent.run(question, timeout_seconds=timeout)
        return {
            "ok": True,
            "text": result.text,
            "session_id": result.session_id,
            "run_id": getattr(result, "run_id", None),
        }
    except ProviderError as exc:
        return {"ok": False, "error": "ProviderError", "code": getattr(exc, "code", None), "message": str(exc)}
    except TurnTimeoutError as exc:
        return {"ok": False, "error": "TurnTimeoutError", "message": str(exc)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="docminion — OpenMinion documentation assistant")
    parser.add_argument("question", nargs="?", default="How do I set up a credential-free echo run?")
    parser.add_argument("--session", default="docminion-demo")
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--force-tools", action="store_true", help="Ask the SDK to call both tools on this turn")
    parser.add_argument("--record", metavar="FILE", help="Write the JSON result to this path")
    args = parser.parse_args(argv)

    # Never print a key. Only mention whether one was found.
    has_key = load_portal_key() is not None
    if has_key and "CORTENSOR_API_KEY" not in os.environ:
        os.environ["CORTENSOR_API_KEY"] = load_portal_key()  # type: ignore[arg-type]

    result = run_question(args.question, args.session, args.timeout, args.force_tools)
    result["provider_key_present"] = has_key
    text = json.dumps(result, indent=2)
    sys.stdout.write(text + "\n")
    if args.record:
        Path(args.record).write_text(text + "\n", encoding="utf-8")
    return 0 if result.get("ok") else 2


if __name__ == "__main__":
    raise SystemExit(main())
