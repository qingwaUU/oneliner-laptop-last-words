"""Write the make.fun bounty entry: the funniest one-line thing a laptop
says as it dies at 1% battery with a flickering screen.

The program writes exactly one line to /output/entry.txt.
"""

import os

ENTRY = "Don't cry. I spent my last 1% deleting your search history."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not only white space. Fail loudly here instead of shipping a bad entry.
assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
