#!/usr/bin/env python3
"""Indonesia in One Line — entry writer for make.fun bounty."""

import sys
from pathlib import Path

ENTRY = (
    "Wake to Bali's temple bells, chase sunrise above smoking volcanoes, "
    "swim beneath jungle waterfalls, taste satay under midnight lanterns, "
    "and island-hop 17,000 smiles — Indonesia is the journey your heart "
    "will never come home from."
)

assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry must be 1-280 non-blank characters"


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
