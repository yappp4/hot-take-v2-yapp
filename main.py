#!/usr/bin/env python3
"""Hot Take — one line on AI coding agents.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-199 chars).
Pure standard library: no network, no third-party packages, no files read
from disk. The line is baked into this file.

The take: AI coding agents let a team ship a feature nobody on the team
can explain. That is the sharp claim — a named habit (shipping a feature),
controversial enough to start an argument, true enough to survive one:
large agent-written features do land in production while no one on the
team can walk through how they work.
"""
import os

LINE = "AI coding agents let a team ship a feature nobody on the team can explain."


def run():
    """Write the entry line to the output directory and verify it."""
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    size = os.path.getsize(path)
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert size == len(LINE.encode("utf-8")), size
    print(f"wrote {path} {size} bytes")


if __name__ == "__main__":
    run()
