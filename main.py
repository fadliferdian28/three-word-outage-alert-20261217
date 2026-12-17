"""Print one three-word production outage alert to entry.txt."""

import os
from pathlib import Path

# Exactly three words before the parenthesis, per the brief.
ALERT = "Pager Woke Grandma (she rolled back prod)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
