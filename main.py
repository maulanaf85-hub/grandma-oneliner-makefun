"""Grandma's Funniest One-Liner.

Writes the single entry line (92 of at most 120 characters) to
/output/entry.txt, exactly as the competition harness expects. The line
is a text a grandma would actually send: sweet on the surface, quietly
ruthless underneath, with the punchline saved for the last three words.
"""

import os

LINE = (
    "Honey, I joined Facebook just to spy on your ex. "
    "She gained weight. You're welcome, sweetie."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
