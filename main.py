"""Your Wi-Fi router finally confesses, in one line."""

import os

CONFESSION = (
    "I don't drop your connection at 11:58 p.m. by accident; "
    "that's when the baby monitor next door starts whispering "
    "my name, and frankly, I have seen things in that nursery."
)

LIMIT = 280


def build_entry():
    line = CONFESSION
    assert "\n" not in line
    assert 1 <= len(line) <= LIMIT
    assert "11:58" in line
    return line


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


def main():
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
