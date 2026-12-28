"""Penguin Night-Shift Lighthouse entry.

Copies entry.png located next to this script to /output/entry.png,
falling back to output/entry.png if /output is not writable.
"""

import pathlib
import shutil
import sys

def main() -> None:
    src = pathlib.Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        raise FileNotFoundError("Source entry.png not found next to main.py")
    # Try to write to absolute /output first
    try:
        out_dir = pathlib.Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        dst = out_dir / "entry.png"
    except OSError as e:
        # Fallback to relative output directory
        out_dir = pathlib.Path.cwd() / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
        dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"Copied {src} -> {dst}")

if __name__ == "__main__":
    main()
