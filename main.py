"""Write one excuse for being late to entry.txt.

The line is assembled from three beats: the small domestic trap,
the negotiation that failed, and the late punchline. Keeping the
beats apart makes the one-line, 160-character gate easy to verify
before anything is written.
"""

import os
import sys

TRAP = "My cat fell asleep on my shoes,"
FAILED = "I negotiated for twenty minutes,"
PUNCHLINE = "and she accepted treats but rejected the concept of me leaving."


def build_line() -> str:
    line = f"{TRAP} {FAILED} {PUNCHLINE}"
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    return line


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> int:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_line() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
