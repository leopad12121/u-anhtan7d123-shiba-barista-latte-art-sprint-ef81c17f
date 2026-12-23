#!/usr/bin/env python3
"""Write the shiba barista latte-art picture to /output/entry.png.

The picture (shiba.png, beside this file) is one funny scene: a shiba
inu barista in a canvas apron presents a finished latte toward the
viewer, and the latte art is a perfect foam portrait of a shiba face,
curled tail and all. The real shiba gives its own portrait a deeply
unimpressed side-eye, as if the foam version came out cuter. No text
anywhere; the apron, the cup and the side-eye tell the story.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "shiba.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"shiba.png not found beside main.py: {source}")
    # The grader reads /output as another user, so the copy must land
    # world-readable; MAKEFUN_OUTPUT_DIR lets a local run redirect it.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
