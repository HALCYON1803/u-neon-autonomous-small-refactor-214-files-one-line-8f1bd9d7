#!/usr/bin/env python3
"""Small refactor entry for make.fun competition
u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Writes exactly one line of plain UTF-8 text (1-140 characters) to
$OUTPUT_DIR/entry.txt: the funniest one-line commit message an AI agent
could post after its "small refactor" quietly touched 214 files.
Stdlib only, deterministic, no network.
"""

import os

# The entry line: a microscopic change (one typo, 'teh', in one comment),
# an absurd scale (214 files, +3,104/-3,102), and a deadpan sign-off that
# admits nothing. The punch lands in the final words: "the one typo" rings
# back to "one comment", denying a 6,000-line diff was anything but a typo.
ENTRY_LINE = (
    "refactor: fix 'teh' in one comment across 214 files "
    "(+3,104/\u22123,102), tests still green, definitely just the one typo"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
