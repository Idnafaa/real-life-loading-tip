"""Write one real-life loading screen tip to entry.txt."""

import os
from pathlib import Path

# Seventeen words, one sentence: the snooze button as a difficulty setting.
LOADING_TIP = (
    "Tip: Snooze doesn't pause adulthood; it just starts "
    "the boss fight with less health and no armor."
)


def output_directory():
    """Resolve where the harness expects the entry artifact."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def emit_tip():
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        LOADING_TIP + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    emit_tip()
