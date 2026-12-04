# main.py — entrypoint for news-image-20261204 (Python 3.13, stdlib only).
# Copies the entry image shipped in this repository to the output directory.
# No network, no randomness: both grading runs write identical bytes.
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
