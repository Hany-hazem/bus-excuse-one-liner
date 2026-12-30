"""The one sentence the bus itself makes for driving right past your stop."""
import os

EXCUSE = "The cord rang, the doors sealed, and your wave was simply not on today's manifest."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
