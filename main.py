"""Write the router's one-line excuse for dropping the connection."""

import os

EXCUSE = (
    "My light wasn't blinking, it was tapping out — 47 devices, "
    "your neighbor's microwave, and a fridge streaming 4K unionized, "
    "so I dropped you first."
)


def check_excuse() -> None:
    """Guard the gate rules: one English line, 1-200 characters."""
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, limit is 200")
    if "\n" in EXCUSE or EXCUSE != EXCUSE.strip():
        raise ValueError("excuse must be a single trimmed line")


def write_entry() -> str:
    """Write the excuse to /output/entry.txt, with a local fallback."""
    check_excuse()
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(EXCUSE + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
