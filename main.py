"""Inbox zero, except for one very needy piece of crockery.

At 3 PM the mug has been empty for hours, sitting within sight of the
kettle, watching its owner scroll. Naturally, it texts. This module
dispatches that message exactly once, with feeling.
"""

import os

TEXT_FROM_THE_MUG = (
    "hey. 3pm. i'm empty, dry, and watching you scroll past "
    "the kettle like we never had anything"
)
MAX_TEXT_LENGTH = 160
OUTBOX_FILE = "/output/entry.txt"


def _screen_message(message):
    """Run the mug's draft past a few basic dignity checks."""
    checks = {
        "message is empty (unlike the mug, ironically)": bool(message),
        "message spills onto multiple lines": "\n" not in message and "\r" not in message,
        "message has stray whitespace at the edges": message == message.strip(),
        "message overruns the character budget": len(message) <= MAX_TEXT_LENGTH,
        # Topic check: it must read like a 3 PM text from the mug itself.
        "message never mentions 3pm": "3pm" in message,
        "message never admits the mug is empty": "empty" in message,
        "message shouts in capitals like a group chat": message == message.lower(),
    }
    failures = [reason for reason, passed in checks.items() if not passed]
    if failures:
        raise ValueError("; ".join(failures))
    return message


def dispatch():
    outgoing = _screen_message(TEXT_FROM_THE_MUG)
    os.makedirs(os.path.dirname(OUTBOX_FILE), exist_ok=True)
    with open(OUTBOX_FILE, "w", encoding="utf-8") as handle:
        handle.write(outgoing + "\n")
    print(outgoing)


if __name__ == "__main__":
    dispatch()
