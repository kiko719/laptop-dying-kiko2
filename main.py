#!/usr/bin/env python3
"""Last words of a dying laptop: the Ctrl+S betrayal at one percent."""

import os
from pathlib import Path

LINE = "You hit Ctrl+S at 1%. 'Saving…' — tell your thesis I almost had it."


def main() -> int:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line length {len(LINE)} outside 1-120")
    if "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        raise ValueError("line must be one trimmed line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # Exact bytes: the line only, deliberately no trailing newline.
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_bytes(LINE.encode("utf-8"))
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
