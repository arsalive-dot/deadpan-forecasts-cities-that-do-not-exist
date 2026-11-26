#!/usr/bin/env python3
"""Deadpan Forecasts for Cities That Do Not Exist — make.fun entry.

Writes one absurd but believable weather line for an invented city to
/output/entry.txt. Gate: UTF-8 text of 1 to 160 characters, not only
whitespace. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "Tonight in Gloombury: overcast with a 90% chance of sideways rain, "
    "lows of 4 degrees, and one cloud that has been following the mayor "
    "since Tuesday."
)


def main():
    # Gate self-check: the entry must be 1-160 characters of real text.
    assert 1 <= len(ENTRY) <= 160, "entry outside the 1-160 character gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
