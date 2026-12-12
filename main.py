#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Every update popup lies by omission; this one confesses. It
admits the embarrassing bug, names the 40 unsaved tabs at stake,
and offers the user one last chance to save them. Writes the
line to /output/entry.txt and reads it back to verify.
"""

from pathlib import Path

ENTRY = (
    "Restart required: we found a bug so embarrassing we'd rather "
    "delete your 40 unsaved tabs than admit what it was. Save now, "
    "or we will save you the trouble."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
