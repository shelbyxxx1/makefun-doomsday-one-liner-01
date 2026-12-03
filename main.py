import os
from pathlib import Path


ENTRY = "The world ends July 1, 2027: Earth's lease expires; the landlord's checklist says return the atmosphere as found, so we're carefully pouring the sky back into its jar."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
