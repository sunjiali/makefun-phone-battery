"""What your phone battery really thinks of you, at three percent, deadpan."""

import os
from pathlib import Path

ENTRY = (
    "Three percent left. You spent me on 400 flashlight checks, "
    "a doomscroll, and filming a sunset you'll never watch."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
