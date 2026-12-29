"""Write the one-sentence entry to the output file.

The keys finally speak for themselves: after years of silent
service, they take one warm night inside and keep everything
that matters — including the spare, the cat, and the dignity.
"""

from pathlib import Path

ENTRY = "After 11 years, 4,000 pockets and zero thank-yous, we locked ourselves in for one night on the warm side of the door, with the spare key, the cat, and your dignity."
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path, text: str) -> None:
    """Create the parent directory and write text as a single line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    """Write the entry to the configured output path."""
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
