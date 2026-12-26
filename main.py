#!/usr/bin/env python3
"""Ramen one-line recipe entry for make.fun (one line, <=200 chars).

The trick: a frozen broth ring that cracks into amber ribbons,
coating every strand as it melts, no stirring needed.
Cold bowl? Rewarm 45 seconds and serve immediately.
"""
import os

ENTRY = (
    "Set a frozen 200g broth ring around 150g noodles; when it cracks "
    "into steaming amber ribbons and coats each strand, it is ready; "
    "if cold, rewarm 45 seconds."
)
MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
