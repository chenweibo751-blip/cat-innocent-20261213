#!/usr/bin/env python3
"""The Cat Is Innocent: one picture, one clue.

A pristine white cat sits upright with huge innocent eyes while one
front paw is coated in bright red paint, and a trail of red pawprints
leads from a tipped paint tin straight to that paw. The program copies
the committed 1024x1024 entry.png to /output/entry.png in the grader,
or to ./output/entry.png when run locally.
"""

import os
import shutil
import stat
from pathlib import Path

MAX_BYTES = 1_048_576


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader_output = Path("/output")
    if grader_output.is_dir() and os.access(grader_output, os.W_OK):
        return grader_output
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert 0 < len(data) <= MAX_BYTES, f"entry.png must be <=1MiB, got {len(data)}"
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Deterministic: the same committed bytes are written on every run.
    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
