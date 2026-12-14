"""Write the one-line entry for the make.fun bounty.

The grader runs this program and reads /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set). The line must be
UTF-8 text of 1 to 140 characters.
"""

import os
from pathlib import Path

LINE = (
    "I let my assistant write my apology; my mother forgave it "
    "immediately and asked when it was coming to dinner."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
