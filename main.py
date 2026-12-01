# The placard text is one fixed constant: a single deterministic line, never generated or varied.
"""Write the placard entry text to entry.txt inside an output folder.

Usage: python3 main.py [output_dir]
The output directory defaults to "/output". The program never deletes
the output directory itself; it only clears files inside it, because
the grader may mount that directory.
"""

import os
import sys


TEXT = (
    "Remote control, 2026: a wand of twenty-six buttons that humans "
    "pointed at a wall-mounted screen from the sofa, pressing harder "
    "when it did not obey, as though volume were a matter of conviction."
)


def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output folder, never the folder itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
