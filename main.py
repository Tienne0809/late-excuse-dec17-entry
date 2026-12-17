"""One-line excuse for being late.

Writes exactly one line to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, e.g. during local tests).
"""

import os

LINE = (
    "Sorry, I stopped to let one duck cross, and it became "
    "a 40-duck parade I was legally required to watch."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            return
        except OSError:
            continue
    raise RuntimeError("no writable output directory")


if __name__ == "__main__":
    main()
