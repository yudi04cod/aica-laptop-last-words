"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

LINE = "I'm at 1%, screen flickering, fan screaming—and you're Googling 'why is my laptop dying' ON ME?!"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
