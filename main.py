"""The Printer Excuse Open entry.

Writes one excuse line to /output/entry.txt. The line is fixed, so every
run produces exactly the same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 160

# The excuse: the machine happily handled a huge, pointless job minutes
# earlier, then failed on a tiny job with a deadline attached. The paired
# page counts and clock times carry the joke; the last two words land it.
LINE = (
    "It printed my coworker's 60-page fantasy draft at 9:01, "
    "then saw my 2-page deadline at 9:03 and chose death."
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARACTERS:
        raise ValueError(f"entry line is {len(LINE)} characters, over the cap")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line")

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)

    # Only the file we just wrote gets its mode set; the output
    # directory itself belongs to the grader and is left untouched.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
