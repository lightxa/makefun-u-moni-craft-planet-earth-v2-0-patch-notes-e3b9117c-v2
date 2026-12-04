"""Planet Earth v2.0 patch note entry.

Writes a single-line changelog entry for Planet Earth v2.0 to
$OUTPUT_DIR/entry.txt (default /output). Standard library only,
deterministic, no network.
"""

import os
import sys

ENTRY = (
    "Fixed: sleep now autosaves; previously, one bad night "
    "wiped the entire week."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Self-check against the competition gate: one line, 1-180 chars.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    if len(lines) != 1 or not 1 <= len(lines[0]) <= 180 or not lines[0].strip():
        print("gate check failed: entry.txt must be one line of 1-180 chars",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
