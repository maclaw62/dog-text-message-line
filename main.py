"""A dog's text: the squirrel is back, the sock is gone,
bring chicken.
"""

import os

LINE = (
    "hi. the squirrel is back. i have barked 400 times. "
    "also i ate your sock. no regrets. bring chicken."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one line, well under the 160-character limit


if __name__ == "__main__":
    main()
