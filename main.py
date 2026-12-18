"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight, ate the last pickle straight "
    "from the jar, and topped up the brine so it looked like it had dissolved."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
