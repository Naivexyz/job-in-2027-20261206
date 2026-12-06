#!/usr/bin/env python3
"""Write entry.txt to the make.fun output directory (deterministic output).

Reads the entry text shipped in this repo and copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt). Only the
standard library is used; running twice produces identical bytes.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if not out_dir:
        out_dir = "/output" if Path("/output").is_dir() else str(HERE)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    text = ENTRY.read_text(encoding="utf-8")
    dest = out / "entry.txt"
    # Output is byte-identical to entry.txt by construction.
    dest.write_text(text, encoding="utf-8")
    try:
        os.chmod(dest, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
