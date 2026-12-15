"""Write one short status line for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "Quick fix estimate: 20 minutes. Elapsed: 71 hours. The other 70 hours and 40 minutes went into making sure the fix would not itself need a quick fix."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        output_dir = os.environ["OUTPUT_DIR"]
    else:
        output_dir = "/output"
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
