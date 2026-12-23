"""Entry script for Santa's Backup Reindeer: The One-Line Naming Contest."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_TEXT = (
    "Santa's backup reindeer is Kevin — nine reindeer, zero sick days in 200 years, "
    "and Kevin has been stretching since 1823."
)


def main() -> None:
    """Write the competition entry text to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
