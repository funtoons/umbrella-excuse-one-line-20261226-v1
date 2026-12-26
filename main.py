"""Write the one-sentence umbrella excuse to /output/entry.txt."""

import os

ENTRY = (
    "You held me into that 40-mph gust like a soup bowl over your "
    "interview shoes, so I did the only sensible thing and became one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
