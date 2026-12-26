"""Write a single break-room note, with no trailing newline."""
from pathlib import Path
import os

NOTE = "Thanks for leaving two drops of coffee. I've started a waiting list."


def main():
    if not (1 <= len(NOTE) <= 180 and NOTE.isascii() and NOTE.isprintable()):
        raise ValueError("Expected one short printable line")
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(exist_ok=True, parents=True)
    (folder / "entry.txt").write_bytes(NOTE.encode("utf-8"))


if __name__ == "__main__":
    main()
