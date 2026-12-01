"""Your Fridge's Worst Advice.

Writes one line of terrible advice from a smart fridge to its owner
into /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is a fixed, deterministic string: no randomness, no clock,
no network, no files read. Pure standard library.
"""

import os

ENTRY = (
    "The leftovers from Tuesday have formed a union, so I suggest you "
    "offer them the top shelf and never open this door after dark."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
