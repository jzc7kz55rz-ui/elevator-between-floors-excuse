"""One elevator, one unscheduled pause, one petty explanation.

The button-masher in 4B knows exactly what he did.
"""

from pathlib import Path as LiftPath

EXCUSE = (
    "I stopped between floors because the man in 4B pressed every "
    "button, then asked why we weren't moving faster, and I needed "
    "a minute alone with him."
)
FLOOR_LIMIT = 160


def confess() -> None:
    """Park the excuse in the judge's output file."""
    shaft = LiftPath("/output/entry.txt")
    try:
        shaft.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        shaft = LiftPath("entry.txt")
    shaft.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    confess()
