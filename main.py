import os
from pathlib import Path

ENTRY = "The three typing dots aren't me thinking — they're me choosing which of my 14 confident answers is least likely to end up in a screenshot."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
