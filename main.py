"""3 PM. Desk. One empty mug, typing with its whole ceramic heart."""

import pathlib

SENDER = "your mug"
TIMESTAMP_VIBE = "3 PM"
PLEA = "I'm running on fumes and yesterday's lipstick ring"
THREAT = "refill me or I start clinking at your coworkers"


def incoming_text() -> str:
    return f"hey, {SENDER} here — it's {TIMESTAMP_VIBE}, {PLEA}, so {THREAT}."


def check_the_thread(message: str) -> None:
    if len(message) > 160:
        raise ValueError(f"text too long at {len(message)} characters")
    if message.count("\n") != 0:
        raise ValueError("one text, one line, no thread-splitting")
    if "mug" not in message:
        raise ValueError("sender identity must be unmistakable")
    if "3 PM" not in message or "refill" not in message:
        raise ValueError("text must beg for a refill at 3 PM")


def deliver() -> None:
    message = incoming_text()
    check_the_thread(message)
    destination = pathlib.Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver()
