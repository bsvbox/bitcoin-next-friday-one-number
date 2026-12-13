#!/usr/bin/env python3
"""Write one exact Bitcoin price call for Friday, December 18, 2026."""

import os
from pathlib import Path


# U.S. spot Bitcoin ETF net flows for Dec. 7-11, 2026, in millions of dollars:
# Monday through Thursday added $768.5 million, then Friday removed $197.2 million.
ETF_NET_FLOW_MILLIONS = 768.5 - 197.2

ENTRY = (
    "Bitcoin closes Friday, Dec. 18 at $49,420: U.S. spot ETFs just took in "
    f"${ETF_NET_FLOW_MILLIONS:.1f} million for their first net-inflow week "
    "after six weeks of withdrawals."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
