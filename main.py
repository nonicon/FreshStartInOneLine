"""A Fresh Start, In One Line.

Writes one line of advice for someone starting over to /output/entry.txt.

The line is a single sentence, in plain words, that a person beginning
again can act on the same day: pick one small thing, finish it, and let
that finished thing be the proof that beginning again is possible.
"""

import os

LINE = (
    "Pick one small thing you can finish today, and let that finished "
    "thing be the proof you can begin again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the output directory's contents, never the directory
    # itself (the grader mounts it as a volume).
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
