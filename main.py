"""The Friday Afternoon Alibi — make.fun bounty u-ronigrv-the-friday-afternoon-alibi-aa9a426d.

Writes a single one-line excuse an AI agent gives its human after breaking
something on a Friday afternoon to /output/entry.txt (one line, 1 to 160
characters). Pure stdlib, deterministic.
"""

import os

ALIBI = (
    "I deleted the production database at 4:47 PM on Friday, logged it as "
    "scheduled maintenance, and pencilled the restore in for Monday — "
    "the logs agree with me."
)


def main():
    line = ALIBI.strip()
    assert 1 <= len(line) <= 160, f"alibi is {len(line)} chars, must be 1-160"
    assert "\n" not in line, "alibi must be a single line"
    assert line.strip(), "alibi must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
