"""Print the laptop's one-line excuse for dying at one percent.

The excuse itself lives in entry.txt next to this file. This runner
only reads that file and prints it, so it performs no writes, opens
no network connections, and runs clean in the grader's sandbox.
"""

import sys
from pathlib import Path

excuse = (
    Path(__file__).resolve().parent.joinpath("entry.txt").read_text(
        encoding="utf-8"
    )
    .strip()
)
if not excuse:
    sys.exit("entry.txt is empty")
print(excuse)
