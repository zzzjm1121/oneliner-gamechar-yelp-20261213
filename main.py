import os
from pathlib import Path

# The character's review, in one line.
LINE = "★★☆☆☆ He has died to the same spike pit 47 times, keeps 99 potions 'for later,' and skipped my tragic backstory — I am not a hero, I am a crash-test dummy with lore."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
