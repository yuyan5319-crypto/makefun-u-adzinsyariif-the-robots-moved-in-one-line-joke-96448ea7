"""One-line joke entry for "The Robots Moved In".

Writes a single one-line joke about robots taking over everyday life
to /output/entry.txt (and prints it to stdout).
"""

import os

JOKE = (
    "My smart kettle now refuses to boil until I've told it about my day, "
    "so technically it runs the therapy sessions and I just make the tea."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
