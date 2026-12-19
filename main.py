"""The Cat's One-Line Resignation Letter - entry program.

Writes one line of at most 25 words in which a house cat formally
resigns from living with its human, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 16-candidate pool across five premise
clusters; five finalists are committed as successive revisions,
champion last. This revision: 5 of 5, champion, eleven mice one bell.
"""

import os

LINE = "Management will note I caught eleven mice and received one bell, which is both insult and surveillance."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
