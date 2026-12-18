#!/usr/bin/env python3
"""Deliver the one-line entry for the worst-advice bounty.

The whole program does one small, honest job: take entry.txt sitting next
to this file and place an exact copy in the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable. No network, no dependencies
beyond the standard library, no surprises.
"""

import os
import shutil
import sys
from pathlib import Path


def fail(message: str) -> "None":
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    if not source.is_file():
        fail(f"entry file not found: {source}")

    raw_out = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw_out:
        fail("MAKEFUN_OUTPUT_DIR is not set; nowhere to deliver entry.txt")
    out_dir = Path(raw_out)
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"

    original = source.read_bytes()
    if not original.strip():
        fail("entry.txt is empty; refusing to deliver a blank line")

    shutil.copyfile(source, destination)

    delivered = destination.read_bytes()
    if delivered != original:
        fail(
            "copied entry.txt is not byte-identical to the source "
            f"({len(delivered)} bytes delivered, {len(original)} expected)"
        )
    print(f"delivered {destination} ({len(delivered)} bytes, verified identical)")


if __name__ == "__main__":
    main()
