import os
from pathlib import Path

TEXT = "Sorry I slept through you: you screamed 40 times, I heard a lullaby, and my pillow signed a non-disclosure agreement."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n")


if __name__ == "__main__":
    main()
