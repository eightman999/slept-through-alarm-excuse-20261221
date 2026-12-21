import os
from pathlib import Path

TEXT = "I didn't ignore you — I heard all 40 alarms, assumed they were my dream's applause, and rolled over for an encore."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n")


if __name__ == "__main__":
    main()
