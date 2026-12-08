#!/usr/bin/env python3
"""Predict Solana's lowest price over the next 24 hours.

Writes a single-line prediction to /output/entry.txt.
Deterministic and offline: no network access, no randomness.
"""

import os

# The prediction line, assembled from named parts: one specific price
# plus a short, concrete reason. SOL is at $59.50, down 2.35% in 24h and
# ~17% in a week, twice rejected at $62-$63. The $56.49 low from Dec 6 is
# the shelf to watch; with momentum still down, a break of that shelf
# targets the next leg lower.
PRICE = "$54.85"
REASON = (
    "breaks the $56.49 Dec 6 shelf as the $62–$63 rejection "
    "and 17% weekly slide extend into a fresh low."
)
PREDICTION = PRICE + " — " + REASON

# The bounty format: one line, 1-180 characters. Guard it explicitly so a
# broken edit can never silently write an invalid entry.
MAX_LINE_LENGTH = 180


def _validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_LINE_LENGTH:
        raise SystemExit(
            f"invalid prediction length {len(line)}: "
            f"must be 1-{MAX_LINE_LENGTH} characters"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("invalid prediction: must be a single line")


def main() -> None:
    """Write the prediction line to /output/entry.txt."""
    _validate(PREDICTION)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
