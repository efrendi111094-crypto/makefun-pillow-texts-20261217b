#!/usr/bin/env python3
"""Midnight Pillow Report: one line, at most 140 characters, ends ".".

Deterministic, standard-library only, no network. The pillow files its
complaint to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt)
and verifies the written bytes before exiting 0.
"""

import os
import sys
from pathlib import Path

CAP = 140

# Evidence collected from under one restless head.
FLIPS = 9
DROOL_TIME = "11:47"
ALARM_TIME = "7 AM"


def pillow_text() -> str:
    grievances = [
        f"you flipped me {FLIPS} times",
        f"drooled on my cool side at {DROOL_TIME}",
        f"still blame me for the {ALARM_TIME} alarm",
    ]
    return "Midnight report: " + ", ".join(grievances[:2]) + ", and " + grievances[2] + " — we need boundaries."


def enforce_gate(message: str) -> None:
    problems = []
    if not message.strip():
        problems.append("empty message")
    if "\n" in message:
        problems.append("more than one line")
    if len(message) > CAP:
        problems.append(f"{len(message)} chars over the {CAP} cap")
    if not message.endswith("."):
        problems.append("must finish with a period")
    if message != message.strip():
        problems.append("no leading or trailing whitespace")
    if problems:
        raise ValueError("; ".join(problems))


def main() -> int:
    message = pillow_text()
    enforce_gate(message)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    data = message.encode("utf-8")
    path.write_bytes(data)
    if path.read_bytes() != data:
        raise RuntimeError("read-back bytes do not match the pillow's text")
    print(f"pillow filed {len(message)}/{CAP} chars at {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
