"""Write one cat resignation letter to the entry file.

Formal register played straight: effective immediately, a grievance
every cat owner recognizes, and a new position already accepted
with the neighbors.
"""

import os

NOTICE = "Effective immediately, I resign: you moved my food bowl six inches, "
NEW_JOB = "and I have accepted a position with the neighbors."
# 118 characters, 20 words: inside the 200 cap and 25-word limit.
LINE = NOTICE + NEW_JOB


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
