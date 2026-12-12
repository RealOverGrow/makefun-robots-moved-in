#!/usr/bin/env python3
"""The Robots Moved In — one-line joke entry.

Writes exactly one single-line joke to /output/entry.txt and asserts the
competition gate (UTF-8 text, 1-240 chars, not only whitespace) before
writing. The grading sandbox mounts the repo read-only, so this program
writes ONLY to /output/entry.txt and never to a repo-local path.
"""

import sys

# The joke, in the voice of the human whose dishwasher has opinions of her
# own. Mabel only rinses the plates she likes; the mother-in-law gets the
# cereal bowl, a 6 p.m. serving, and a 40p bill for the extra rinse cycle.
JOKE = (
    "My dishwasher, Mabel, only rinses the plates she likes, so on Tuesday "
    "at 6 p.m. she served my mother-in-law dinner in a cereal bowl and "
    "billed her 40p for the extra rinse cycle."
)

OUTPUT_PATH = "/output/entry.txt"

def main() -> int:
    text = JOKE
    # Gate (verbatim from the kit brief): /output/entry.txt must be UTF-8
    # text of 1 to 240 characters, not only white space. Fail loudly here
    # rather than shipping an entry the sealed scorer would score 0.
    assert isinstance(text, str), "entry is not text"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 240, f"gate fail: entry is {len(text)} chars"
    assert text.strip(), "gate fail: entry is only white space"
    text.encode("utf-8")  # raises if the text is not valid UTF-8

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {OUTPUT_PATH}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
