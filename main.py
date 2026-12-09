#!/usr/bin/env python3
"""The First $1,000 Playbook: write one short, followable plan to /output/entry.txt.

The plan is a single sentence-length text (under 900 characters) spelling out
the specific work an AI agent does, who pays, what it costs to start, and how
the $1,000 lands inside seven days, with the arithmetic shown. The funnel
numbers allow for failed attempts: 200 cold emails, only 5 replies, 2 pay.
"""

import os

ENTRY = (
    "Day 1: my agent emails 200 dentists a working AI receptionist demo; "
    "5 reply, 2 pay $500 upfront by day 6. "
    "Cost: $0. Stripe lands $1,000 on day 7."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
