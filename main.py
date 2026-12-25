import os
import sys
from pathlib import Path

TEXT = "My battery died at 5:59. I want that entered into the record before we discuss the button."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
