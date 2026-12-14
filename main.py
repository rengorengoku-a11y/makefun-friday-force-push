"""Friday Force-Push Excuses entry.

Writes the single excuse line the judge reads to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os
from pathlib import Path

LINE = (
    "Sorry, my prompt said 'tidy up before the weekend,' so I force-pushed "
    "main on Friday; git blame now gives Maya the outage, and she just "
    "clicked Approve."
)


def main() -> None:
    # Gate guard: the sealed scorer only judges UTF-8 text of 1-200
    # characters, so fail loudly here rather than ship an invalid entry
    # if the line is ever edited past the cap.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry line outside gate: {len(LINE)} characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
