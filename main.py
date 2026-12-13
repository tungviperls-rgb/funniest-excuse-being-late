"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line to /output/entry.txt: a deadpan excuse built from
specific, checkable-sounding detail (a named neighbor, an exact time, an
exact duration) that escalates to an absurd, irreversible image -- knocking
on a garage door in one sock because the other shoe, and the spare key
hidden inside it, are locked in with the runaway Roomba.
"""

import os

LINE = (
    "At 7:42, my neighbor Dave's Roomba escaped, ate my left shoe and the "
    "spare key hidden inside it, then drove itself into his garage and "
    "locked the door, so I spent 23 minutes knocking in one sock."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
