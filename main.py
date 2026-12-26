"""A polite note for the person who almost finished the coffee."""
import os
from pathlib import Path

NOTE = "Thanks for leaving two drops of coffee. I took one, so technically I didn't finish it either."


def encode_note(note):
    if not 0 < len(note) < 180 or not note.isprintable() or note != note.strip():
        raise ValueError("Expected a single printable note under 180 characters")
    return note.encode("utf-8")


def main():
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(exist_ok=True, parents=True)
    (out / "entry.txt").write_bytes(encode_note(NOTE))


if __name__ == "__main__":
    main()
