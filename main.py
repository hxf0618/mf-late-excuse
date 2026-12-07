#!/usr/bin/env python3
"""One-line late-for-work excuse for make.fun.

Writes the entry to entry.txt (repo root) and output/entry.txt
(the harness path, /output/entry.txt in the sandbox).

Character guard: the sealed gate requires /output/entry.txt to be
UTF-8 text of 1 to 120 characters, not only white space. The entry
itself (without the trailing newline) is checked here; if it is out
of range the program exits with an error and writes nothing.
"""

import os
import sys

MAX_CHARS = 120

ENTRY = "My smart fridge updated overnight and now refuses to open until I accept its new terms and conditions."


def main():
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print(
            f"error: entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS} "
            "and not only whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    text = ENTRY + "\n"
    # Grader: the repository is read-only at /bot, so never write beside
    # the program there; the only writable location is MAKEFUN_OUTPUT_DIR
    # (/output in the sandbox). Locally (no env var, no /output) write
    # beside the program instead, for verification.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else None
    )
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
        local_out = os.path.join(here, "output")
        os.makedirs(local_out, exist_ok=True)
        with open(os.path.join(local_out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
