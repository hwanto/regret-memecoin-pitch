#!/usr/bin/env python3
"""Entry program for the One-Line Memecoin Pitch bounty.

It emits the single-sentence pitch for REGRET, an invented memecoin,
into /output/entry.txt, where the make.fun gate reads it.
Standard library only.
"""

import os

PITCH = "REGRET: the only asset guaranteed to go down, so every loss is technically a win."

def emit_pitch():
    """Persist the pitch line as the entry artifact."""
    os.makedirs("/output", exist_ok=True)
    destination = os.path.join("/output", "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    emit_pitch()
