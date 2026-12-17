"""We Have Food at Home — 2030: specific scene, concrete detail, twist last."""

from pathlib import Path

ENTRY = 'In 2030, Dad asks the smart fridge for snack ideas; it replies, "We have food at home," and is immediately voted Parent of the Year.'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: one line, 1-160 characters, never blank.
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
