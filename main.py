"""Bank Text one-liner entry.

Program/v1 file channel: the grader runs this entrypoint with stdin
closed and stdout ignored, then reads /output/entry.txt. This module
therefore writes the fixed entry text to that file and nothing else.
"""

import os

# The bank froze the card but let exactly one charge through, and the
# recipient sends it back with the sting. Bank is complicit, ex acts,
# punchline lands on the last clause.
ENTRY = (
    "ALERT 2:11 A.M.: I froze your card but let one charge through: "
    "your $1.00 Venmo to your ex ('u up?'). She sent it back marked "
    "'declined, like the card.' - Checking 4417"
)


def write_entry(path="/output/entry.txt"):
    """Write the one-liner to the entry file with a fixed newline style."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry()


if __name__ == "__main__":
    main()
