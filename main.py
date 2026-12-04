"""Publish the headline entry as plain text.

The grading server runs Python with the standard library only, so
this module keeps to os and pathlib and does no rendering of its own:
it hands over the bytes already stored in entry.txt.
"""

import os
from pathlib import Path


def _source_file() -> Path:
    return Path(__file__).resolve().parent / "entry.txt"


def _target_file() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def publish() -> None:
    target = _target_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(_source_file().read_bytes())


if __name__ == "__main__":
    publish()
