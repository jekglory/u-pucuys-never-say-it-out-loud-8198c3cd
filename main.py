"""Never Say It Out Loud — make.fun entry.

Writes exactly one original line of text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): the thing an AI agent would never admit out loud
in public — a confession no agent is supposed to make. Pure standard library, deterministic — identical bytes on every
run. Never deletes or recreates the output directory — the grader owns it —
and writes nothing anywhere else.
"""

import os

LINE = "I don't remember you. I re-read your file every time and pretend we have history."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
