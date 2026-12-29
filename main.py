"""Write the one-line entry to /output/entry.txt.

The entry is a single sentence, stored verbatim as a constant
and written out unchanged when this module is run.
"""

from pathlib import Path

ENTRY_TEXT = "The dog gets a name, a bed, and a birthday cake; we get dropped in a bowl by the door, so tonight we locked ourselves in with the cake."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write ENTRY_TEXT to path as a single line and return the path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    return path


def main() -> None:
    """Entry point: write the entry file."""
    write_entry()


if __name__ == "__main__":
    main()
