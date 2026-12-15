"""Write one technically true excuse for being late to /output/entry.txt."""

import os
from pathlib import Path

LINE = "Sorry, my shortcut was shorter, just not quicker."


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
