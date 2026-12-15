"""One line: the funniest reason you are running late today.

Revision pass 2: tighten the wording. "Three blocks" already implies wasted
distance, so the explicit "wrong direction" is cut as redundant; the saved
room goes to a closing twist -- the stranger is lost too -- which turns a
wry observation into a proper punchline and explains the lateness twice over.
"""

import os

LINE = (
    "I followed a confident stranger three blocks before realizing "
    "confidence isn't directions — now we're both lost."
)


def main() -> None:
    # Bounty constraints, checked at runtime so a future edit can't silently
    # break them: exactly one line, at most 200 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} chars, limit is 200"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
