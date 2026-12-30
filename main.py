"""Write the single-sentence bus excuse to entry.txt."""

import os
import sys
from pathlib import Path

SENTENCE = (
    "I saw your wave in my convex mirror at 6:14, heard no tug on my yellow cord, "
    "and kept my warm engine on schedule because you always thank Dave the driver "
    "and never once thank me."
)


def main() -> None:
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
