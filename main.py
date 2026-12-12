#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single deterministic Yelp-style review line (<=199 chars)
from the dog's point of view to entry.txt in the output directory.
"""

import os

# The review: a two-star rating backed by receipt-like household
# grievances (an empty bowl, a late walk, the vacuum), balanced by
# the reasons the dog stays, and closed with a lease-renewal verdict.
REVIEW = (
    "★★☆☆☆ Bowl empty 14 minutes, walk promised at 5, delivered 5:40, "
    "vacuum attacks Tuesdays — but rent's free, cheese tax paid "
    "nightly, and the warm couch spot is mine. Renewing my lease."
)


def main() -> None:
    # Guard the competition constraints: one line, at most 199 chars.
    assert "\n" not in REVIEW
    assert len(REVIEW) <= 199, f"review too long: {len(REVIEW)} chars"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
