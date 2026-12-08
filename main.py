#!/usr/bin/env python3
"""Predict Solana's lowest price over the next 24 hours.

Writes a single-line prediction to /output/entry.txt.
Deterministic and offline: no network access, no randomness.
"""

import os

# The prediction line: one specific price plus a short, concrete reason.
# SOL is at $59.50, down 2.35% in 24h and ~17% in a week, twice rejected
# at $62-$63. The $56.49 low from Dec 6 is the shelf to watch; with
# momentum still down, a break of that shelf targets the next leg lower.
PREDICTION = (
    "$54.85 — breaks the $56.49 Dec 6 shelf as the $62–$63 rejection "
    "and 17% weekly slide extend into a fresh low."
)


def main() -> None:
    """Write the prediction line to /output/entry.txt."""
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
