"""Write the last-three-percent entry for the make.fun battery bounty."""

import os
from pathlib import Path

ENTRY = "At 3%, I've watched you check the delivery map 38 times. That burrito is the only one going anywhere."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
