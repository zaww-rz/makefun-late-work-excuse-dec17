"""One Line: The Funniest Excuse for Being Late to Work (make.fun).

Writes the single-line entry to /output/entry.txt (ENTRY_OUTPUT overrides
the path for local tests and CI).
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my toddler hid my keys in the washing machine, "
    "pressed start at 7:38, and waved at me through the little round window."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
