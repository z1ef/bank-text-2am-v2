import os

# The bank froze the card but let exactly one charge through, and the
# recipient sends it back with the sting. Bank is complicit, ex acts,
# punchline lands on the last clause.
ENTRY = (
    "ALERT 2:11 A.M.: I froze your card but let one charge through: "
    "your $1.00 Venmo to your ex ('u up?'). She sent it back marked "
    "'declined, like the card.' - Checking 4417"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
