"""Entry for make.fun bounty: u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes the entry text (<= 200 chars) to /output/entry.txt.
"""

import os

TEXT = "Have you eaten yet? You're too thin — eat something, put on a jacket, and call me when you get there!"


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
