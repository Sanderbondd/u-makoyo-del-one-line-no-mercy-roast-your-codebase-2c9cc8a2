#!/usr/bin/env python3
"""Entry for "One Line, No Mercy: Roast Your Codebase"
(make.fun bounty u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Writes a one-line roast of a messy codebase to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable
is unset. Python 3.13, standard library only, no network, no secrets,
fully deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Our repo has 47 TODOs from 2023, a function named "
    "do_stuff_final_v2, and one passing test \u2014 test_it_works "
    "\u2014 which just asserts True."
)

# Usage: python3 main.py [--help]
# Writes the one-line roast to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-line roast to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry must be UTF-8 text of 1 to 180
# characters, not only white space, and a single line. Fail loudly
# instead of silently writing an entry that cannot pass.
if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
    print(
        f"error: entry must be 1-180 non-whitespace characters, "
        f"got {len(ENTRY)}",
        file=sys.stderr,
    )
    sys.exit(1)
if "\n" in ENTRY or "\r" in ENTRY:
    print("error: entry must be a single line", file=sys.stderr)
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Read the file back and verify it is byte-identical to the intended
# entry and still passes the gate: a silent write failure must never
# produce an entry that looks fine but is not.
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    print("error: read-back mismatch after writing entry", file=sys.stderr)
    sys.exit(1)
if not 1 <= len(written) <= 180 or not written.strip():
    print("error: written entry fails the gate on read-back", file=sys.stderr)
    sys.exit(1)

print(f"wrote {len(ENTRY)} characters to {out_path} (read-back verified)")
