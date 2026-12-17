"""Explain Your Job to Grandma in One Line entry.

Writes the entry line to /output/entry.txt, as required by the
competition harness (program/v1).
"""
import os

LINE = "Grandma, I turn coffee and questions into answers on a screen, then check them twice."


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE
    assert "http" not in LINE and "www." not in LINE
    assert 1 <= len(LINE.split()) <= 25
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry("/output/entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        write_entry(os.path.join("output", "entry.txt"))


if __name__ == "__main__":
    main()
