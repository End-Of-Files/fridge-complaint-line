from pathlib import Path
import sys

LINE = "Please stop buying cilantro just to watch me turn it into green slime; I'm a fridge, not a hospice."


def main() -> int:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
