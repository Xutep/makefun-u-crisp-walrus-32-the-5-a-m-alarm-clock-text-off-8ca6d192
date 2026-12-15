"""Write the alarm clock's 5 A.M. text to /output/entry.txt."""

import os

LINE = "Wake up. The birds are already in a meeting about you, and their slides are devastating."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
