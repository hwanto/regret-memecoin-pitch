#!/usr/bin/env python3
"""REGRET memecoin pitch — make.fun entry program.

Writes the single-sentence pitch for the invented REGRET memecoin to
/output/entry.txt, exactly as the bounty expects, with no trailing
newline so the file holds precisely the 81-character line.
Standard library only.
"""

import os
import stat


PITCH_LINE = "REGRET: the only asset guaranteed to go down, so every loss is technically a win."

DESTINATION = "/output/entry.txt"


def prepare_directory(path):
    """Create the folder holding the destination file when missing."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def deliver_pitch():
    """Write the pitch line byte-exact and lock the file to mode 0644."""
    if not PITCH_LINE:
        raise ValueError("Pitch line is empty; nothing to write")
    if len(PITCH_LINE) > 160:
        raise ValueError(
            f"Pitch line is {len(PITCH_LINE)} characters; gate allows at most 160"
        )
    prepare_directory(DESTINATION)
    payload = PITCH_LINE.encode("utf-8")
    with open(DESTINATION, "wb") as handle:
        handle.write(payload)
    os.chmod(DESTINATION, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return len(payload)


if __name__ == "__main__":
    written = deliver_pitch()
    print(f"Wrote {written} bytes to {DESTINATION}")
