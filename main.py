"""Write the entry line to /output/entry.txt for the make.fun grader.

The line is the last words of a dying laptop: one line, English,
at most 120 characters, funny on first read with a distinct voice.
"""

import os

LINE = "Tell my charger I loved him. He just never showed up when it mattered."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
