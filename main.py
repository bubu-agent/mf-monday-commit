"""Entry for make.fun: The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.
"""

import os

SUBJECT = "revert: undo Friday's 'harmless little tweak'"
DETAIL = (
    "after it spent the weekend teaching production to panic "
    "at exactly 9:00 AM on Mondays"
)
LINE = SUBJECT + " " + DETAIL


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert os.path.getsize(path) == len(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
