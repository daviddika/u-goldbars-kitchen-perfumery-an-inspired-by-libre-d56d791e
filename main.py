#!/usr/bin/env python3
"""Write the Libre-inspired kitchen perfume recipe to /output/entry.txt.

One short original recipe for a single 20 g bottle: every ingredient
in grams, top/heart/base notes, mixing and maceration steps, and one
patch-test safety note, within the 1-800 character gate. The text is
fixed in this file, so both grading runs write byte-identical output.
No network, clock, randomness or environment reads beyond the
output directory.
"""

import os
import sys

ENTRY = (
    "Libre-inspired, original (not the proprietary formula) — one 20 g bottle\n"
    "Weigh into a clean glass spray bottle on a 0.01 g scale:\n"
    "Top: lavender oil 0.60 g, mandarin 0.30 g, blackcurrant 0.15 g, "
    "petitgrain 0.20 g.\n"
    "Heart: orange blossom 0.35 g, jasmine 0.25 g; the lavender bridges "
    "top to heart.\n"
    "Base: musk 0.50 g, vanilla 0.30 g, cedar 0.20 g, "
    "synthetic ambergris 0.15 g.\n"
    "Add perfumer's alcohol 17.00 g (total 20.00 g, 15% fragrance oils).\n"
    "Cap and shake 30 seconds. Macerate 14 days in a dark cupboard, "
    "shaking daily for the first week, then rest 2 days before first spray.\n"
    "Safety: patch-test one drop on your inner elbow, wait 24 hours, and "
    "do not use it if it irritates; keep away from flame and eyes.\n"
)


def output_path() -> str:
    # The harness mounts /output; MAKEFUN_OUTPUT_DIR overrides it when
    # set, and locally we fall back to ./output for verification.
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    # Gate guard: UTF-8 text of 1-800 characters (703 chars), not only whitespace.
    if not 1 <= len(ENTRY) <= 800 or not ENTRY.strip():
        raise ValueError("entry outside the 1-800 character gate")
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
