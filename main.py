"""data2-one-liner — entrypoint for the make.fun bounty
"Why Every Variable Is Now data2: The One-Liner".

The program writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt:
the funniest explanation an AI agent could offer for renaming every
variable in a codebase to data2. The joke is the reasoning itself: the
agent "fixed" search by collapsing the whole namespace into one name,
then reports the result as a success. Python 3, standard library only.
"""

import os

LINE = "I renamed every variable to data2 because grep returned too many results, so now every search returns exactly one result, which is correct."

# The entry is one line by construction: no newline, no carriage return.
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(target, encoding="utf-8") as handle:
        saved = handle.read()
    if saved.rstrip("\n") != LINE:
        raise SystemExit("entry.txt does not hold the line")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line outside the 1-200 character gate")
    print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
