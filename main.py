"""Entrypoint for THE WORLD front page, Saturday 5 December 2026.

Run this file to regenerate entry.png deterministically:

    python3 main.py

The page is drawn from scratch by gen_image.py using PIL: masthead,
lead story on the Reko Diq mine attack, eight further stories, an
"ALSO TODAY" strip with six one-line items, and a sources footer.
Every fact on the page was verified against at least two trusted
sources before it was drawn. The generator uses no network access,
no randomness and no timestamps, so repeated runs produce a
byte-identical entry.png.
"""

import os
import sys

# The generator lives next to this file; make the import work no matter
# which directory the entrypoint is launched from.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gen_image


def main():
    """Build the front page and write it to entry.png beside this file."""
    page = gen_image.build_page()
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "entry.png")
    page.save(out_path, format="PNG")
    print("Wrote %s (%dx%d)" % (out_path, gen_image.WIDTH, gen_image.HEIGHT))


if __name__ == "__main__":
    main()
