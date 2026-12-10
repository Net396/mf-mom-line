"""Entry for make.fun: Your Mom's Most Repeated Line.

Writes the entry text (at most 200 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "Did you eat today? Look at you, all skin and bones. Wear your jacket, "
    "phone me the minute you're home, and stop staying up all night, you "
    "hear me?"
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
