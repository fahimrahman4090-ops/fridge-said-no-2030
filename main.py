"""We Have Food at Home — 2030.

A specific kitchen scene, a concrete smart-fridge detail, and the
twist saved for the final clause: the appliance out-parents Dad.
"""

from pathlib import Path

ENTRY = (
    'In 2030, Dad asks the smart fridge for snack ideas; it replies, '
    '"We have food at home," and is immediately voted Parent of the Year.'
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(entry: str) -> None:
    """Gate: one line, 1-160 characters, never blank."""
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be one line"


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    """Validate, then write the entry exactly as judged."""
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
