# Placard from 3026: a museum wall card explaining a 2026 television remote control to future archaeologists.

import os
import sys

TEXT = (
    "Remote control, 2026: a palm-sized wand of some two dozen labeled buttons, "
    "aimed from the sofa at a screen fixed to the opposite wall, pressed with ever "
    "greater force when the screen disobeyed, as though volume were a matter of "
    "conviction rather than signal."
)

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
