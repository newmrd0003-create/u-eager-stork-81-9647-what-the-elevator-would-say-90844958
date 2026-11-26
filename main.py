"""make.fun entry: "What the Elevator Would Say" (program/v1).

v1 — first and only version. No revision was needed: the line was
chosen in one pass after rejecting the mined angles (all-buttons
pressed, weight lies, passenger secrets, capacity/overload, stairs,
never thanked, piano, "I heard you the first thirteen times").

Chosen angle: the elevator's ding. An elevator's whole vocabulary is
one word — "ding" — and in decades of service nobody has ever said it
back. The joke lands on the first read (the elevator is lonely about
its own sound), the voice could come from no other machine (only an
elevator dings to announce a floor), every word works, and the idea
does not rest on a pun or explain itself.

Entry (60 characters):
    I've said 'ding' 40,000 times. Nobody has ever said it back.

Writes entry.txt ONLY to os.environ["MAKEFUN_OUTPUT_DIR"]
(fallback "/output"). Never writes next to this file or into CWD.
"""

import os

ENTRY = "I've said 'ding' 40,000 times. Nobody has ever said it back."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
