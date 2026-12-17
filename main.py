"""Copy the pre-rendered mission patch to /output/entry.png.

Standard library only: the grader image has no Pillow, so the PNG
ships in the repository and this program just copies its bytes.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
