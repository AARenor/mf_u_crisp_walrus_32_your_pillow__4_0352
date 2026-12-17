"""Write one short midnight pillow text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "There's a sock in the bed that isn't yours. I've been lying next to it since Tuesday. Neither of us has mentioned it."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
