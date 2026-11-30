"""Entry for make.fun: The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.
"""

import os

LINE = (
    "revert: undo Friday's 'harmless little tweak' after it spent the "
    "weekend teaching production to panic at exactly 9:00 AM on Mondays"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
