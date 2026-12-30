"""Write the single-sentence bus excuse to entry.txt.

Output directory precedence: argv[1], OUTPUT_DIR environment variable, or /output.

The line stays strictly in the deadpan first-person voice of the bus itself,
combining everyday transit cues (convex mirror, yellow cord, warm engine,
on-time schedule) with an exact time (6:14) and named driver (Dave) before
landing a final-clause twist about riders thanking the driver instead of the bus.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "I saw your wave in my convex mirror at 6:14, heard no tug on my yellow cord, "
    "and kept my warm engine on schedule because you always thank Dave the driver "
    "and never once thank me."
)


def main() -> None:
    raw_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR")
    out_dir = Path(raw_dir.strip() if raw_dir and raw_dir.strip() else "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    line = SENTENCE.strip()
    (out_dir / "entry.txt").write_text(f"{line}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
