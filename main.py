"""Write the dying laptop's one-line last words to /output/entry.txt.

Why this line: it stages a deathbed scene in miniature. The symptoms
escalate fast -- 1% battery, flickering screen, screaming fan -- so the
reader expects a plea for the charger or a fond farewell. Instead the
punchline is indignation: the owner is Googling 'why is my laptop dying'
on the dying laptop itself, spending its last percent of battery on the
diagnosis. The capitalised 'ON ME?!' lands as the betrayed last words,
and the whole joke fits in a single 96-character line.
"""

import os

LINE = "I'm at 1%, screen flickering, fan screaming—and you're Googling 'why is my laptop dying' ON ME?!"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
