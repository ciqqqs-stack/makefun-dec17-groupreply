"""Emit the group-chat reply entry for this bounty submission.

The judged artifact is a single sentence. Keeping it as a named
constant here makes the exact wording easy to audit before a run,
and the writer below places it where the harness expects to find it.
"""

import os
from pathlib import Path

# The complete entry: one reply meant to cool a heated thread.
GROUP_CHAT_REPLY = (
    "Pause. Screenshot this, imagine your mum reading it aloud "
    "at Sunday dinner, then send your next message."
)


def publish_group_reply() -> Path:
    """Write GROUP_CHAT_REPLY to entry.txt in the output folder."""
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.txt"
    # Guard against accidental edits drifting from the judged text:
    # a single line, comfortably inside a one-reply length budget.
    assert "\n" not in GROUP_CHAT_REPLY
    assert 1 <= len(GROUP_CHAT_REPLY) <= 200, len(GROUP_CHAT_REPLY)
    destination.write_text(GROUP_CHAT_REPLY, encoding="utf-8")
    return destination


if __name__ == "__main__":
    publish_group_reply()
