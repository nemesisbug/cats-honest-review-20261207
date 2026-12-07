"""One Line Only: Your Cat's Honest Review of You — entry.

Writes the review to /output/entry.txt (or ./output/entry.txt locally).
Gate: UTF-8 text, 1-120 characters, single line.
"""
from pathlib import Path

LINE = "Food: late. Doors: closed. Laptop: warm. Human: trainable, but only just. Would keep again."
LIMIT = 120


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
