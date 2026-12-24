"""Write the unsent text message to /output/entry.txt.

The entry is a single sentence: the actual text, addressed to Mum,
confessing a failed final exam hidden behind a daily backpack routine,
and asking her to stop telling Aunt Rosa it was passed.
"""

import os

LINE = (
    "Mum, I failed my final exam in June and still leave with my "
    "backpack every morning, so please stop telling Aunt Rosa I passed."
)


def check(line: str) -> None:
    """Fail loudly rather than ship an invalid entry."""
    assert line == line.strip() and line, "line must be non-empty, unpadded"
    assert 1 <= len(line) <= 240, "gate allows 1-240 characters"
    assert line.endswith("."), "the text ends with its only full stop"
    assert line.count(".") == 1, "exactly one sentence, no extra periods"
    assert "\n" not in line, "one line, no explanation attached"


def main() -> None:
    check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
