"""Copy the pre-built entry image to the grader's output directory.

The grader runs this program twice with no network and a read-only
repository. It writes exactly one file, entry.png, to the directory the
grader designates in MAKEFUN_OUTPUT_DIR, falling back to /output.
It never writes into the repository directory.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

os.makedirs(OUTPUT_DIR, exist_ok=True)
shutil.copyfile(SOURCE, os.path.join(OUTPUT_DIR, "entry.png"))
