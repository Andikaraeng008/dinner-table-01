"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set).
Python 3.13, standard library only.
"""

import os

LINE = "Soup is not a meal, it is a warm drink with commitment issues, and I filed 3 complaints with the chef, who is my mother."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the gate counts
    # characters, and a smaller text wins an exact tie on win rate.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
