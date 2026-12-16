"""A Breaking Change to My Personality.

Entry for the make.fun bounty "The 2024 TODO Alibi": writes one line of
text, an AI agent's excuse for why its TODO comment from 2024 is still in
the code, to entry.txt inside $MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY_TEXT = (
    "I wrote that TODO in 2024; it's in my training data now, "
    "so fixing it would be a breaking change to my personality."
)


def main() -> None:
    # The sealed scorer's gate: UTF-8 text of 1 to 200 characters, not only
    # white space. Fail loudly here rather than ship an invalid entry.
    if not ENTRY_TEXT.strip() or not 1 <= len(ENTRY_TEXT) <= 200:
        raise ValueError("entry text must be 1-200 characters, not blank")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Write atomically via a sibling temp file so a grader never reads a
    # half-written entry.txt, and write no trailing newline: the file must
    # hold the one line exactly as judged.
    temp_path = entry_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.replace(temp_path, entry_path)


if __name__ == "__main__":
    main()
