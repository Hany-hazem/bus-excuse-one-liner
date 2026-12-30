"""The one sentence the bus itself makes for driving right past your stop."""
import os

EXCUSE = "The cord rang, the doors sealed, and your wave was simply not on today's manifest."
OUT_DIR = os.environ.get("MAKEFUN_OUT", "/output")
MAX_CHARS = 280


def validate(text: str) -> str:
    """Exactly one sentence, the bus's own excuse, inside the gate's size cap."""
    if not text or not text.strip():
        raise ValueError("empty entry")
    if len(text) > MAX_CHARS:
        raise ValueError("entry over the size cap")
    if not text.endswith("."):
        raise ValueError("entry must land on its one full stop")
    if sum(ch in ".!?" for ch in text) != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = validate(EXCUSE)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
