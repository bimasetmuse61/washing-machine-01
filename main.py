"""washing-machine-01: one funny first-person line in a washing machine's voice.

The program writes the fixed line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The gate allows 1-280 UTF-8 characters;
the line is 134 characters, one line, identical on every run.
"""

import os

LINE = "Confession: I don't eat your socks \u2014 I keep one per load as rent. The lint trap is my tip jar, and frankly, you're behind on payments."


def main():
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise SystemExit("line fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
