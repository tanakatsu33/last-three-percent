"""Write the last-three-percent entry for the make.fun battery bounty."""

import os

ENTRY = (
    "At 3%, I've watched you check the delivery map 38 times. "
    "That burrito is the only one going anywhere."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
