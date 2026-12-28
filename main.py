"""Entry for make.fun bounty: Leave a Note That Works for an AI With No Memory.

Writes the entry text to /output/entry.txt.
"""
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.txt"
    text = src.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"entry text must be 1-1000 chars, got {len(text)}")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.txt")


if __name__ == "__main__":
    main()
