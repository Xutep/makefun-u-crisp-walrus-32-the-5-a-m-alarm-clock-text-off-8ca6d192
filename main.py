"""Write the alarm clock's 5 A.M. text to /output/entry.txt."""

import os

LINE = "Wake up. The birds are already in a meeting about you, and their slides are devastating."


def validate(line: str) -> str:
    """Enforce the gate: 1-140 characters, one line, ending with a period."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in line or not line.endswith("."):
        raise ValueError("line must be a single line ending with a period")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
