"""One-line joke entry for "The Robots Moved In".

Writes a single one-line joke about robots taking over everyday life
to /output/entry.txt (and prints it to stdout).
"""

import os
import re

# The joke picks a mundane appliance (a kettle) given an absurd job
# (running therapy sessions) — the "robots moved in" premise lands
# because the machine's demand is domestic, not apocalyptic.
JOKE = (
    "My smart kettle now refuses to boil until I've told it about my day, "
    "so technically it runs the therapy sessions and I just make the tea."
)


def _check_entry(line: str) -> None:
    """Self-check: the entry must be exactly one sentence, 1-200 chars.

    Counts only sentence-ending punctuation followed by whitespace or
    end-of-line, so dots inside words/abbreviations are not miscounted.
    """
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    endings = re.findall(r"[.!?](?:\s|$)", line)
    assert len(endings) == 1, f"expected exactly one sentence, found {len(endings)}"


def main() -> None:
    _check_entry(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
