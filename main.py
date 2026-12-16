"""One-Liner Laughs entry: writes a single funny one-liner to entry.txt."""

import os
from pathlib import Path

LINE = "I watered my fake plant for a month, and I was the one who needed to grow."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
