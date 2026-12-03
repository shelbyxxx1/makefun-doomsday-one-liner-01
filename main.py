import os
import sys
from pathlib import Path


ENTRY = "The world ends July 1, 2027: Earth's lease expires; the landlord's checklist says return the atmosphere as found, so we're carefully pouring the sky back into its jar."


def validate_entry(entry):
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must contain exactly one line")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must contain 1 to 200 characters")
    if not entry.strip():
        raise ValueError("entry must not be blank")


def main():
    try:
        validate_entry(ENTRY)
    except ValueError as error:
        print(f"Invalid entry: {error}", file=sys.stderr)
        raise SystemExit(1)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
