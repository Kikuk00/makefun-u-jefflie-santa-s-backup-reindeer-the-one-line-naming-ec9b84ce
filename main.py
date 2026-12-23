"""Naming Santa's backup reindeer: Sir Plus.

The name is the pun (surplus = the spare), and the line earns it with
364 benched nights a year, 9 Christmases of waiting, and Rudolph's
spare nose worn with misplaced confidence. Writes the single line
deterministically to $MAKEFUN_OUTPUT_DIR/entry.txt, or
/output/entry.txt when unset.
"""

import os
from pathlib import Path

TEXT = "Sir Plus — Santa's surplus reindeer, benched 364 nights a year for 9 Christmases, already wearing Rudolph's spare nose and pretending it fits."


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        path = Path(target)
        if path.suffix != ".txt":
            path = path / "entry.txt"
    else:
        path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
