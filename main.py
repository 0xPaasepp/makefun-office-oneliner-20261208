#!/usr/bin/env python3
"""One office one-liner entry for make.fun.

Writes a single line of plain text -- one sharp joke about office life --
to entry.txt in the output directory.

The line: my boss calls it "wearing many hats" because "doing three jobs
for one salary" didn't fit on the job description. One setup, one earned
twist: the corporate euphemism translated into what it actually means,
with a second beat on the job description itself.
"""

import os

LINE = (
    "My boss calls it 'wearing many hats' because 'doing three jobs "
    "for one salary' didn't fit on the job description."
)


def main() -> int:
    # Gate self-check (RULES.txt): entry.txt must be UTF-8 text of
    # 1 to 280 characters, not only white space, on a single line.
    assert 1 <= len(LINE) <= 280, (
        f"line is {len(LINE)} chars, outside the 1-280 char gate"
    )
    assert LINE.strip() != "", "line must not be only white space"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
