"""Grandma entry: a modern job explained in one warm sentence.

At most twenty-five words, one sentence, plain language. The line
is written to /output/entry.txt for the judging harness.
"""
from pathlib import Path

EXPLANATION = (
    "Grandma, I turn coffee and questions into answers on a screen, "
    "then check them twice."
)


def sanity_check(sentence: str) -> str:
    words = sentence.split()
    if not 1 <= len(words) <= 25:
        raise ValueError("explanation must be 1-25 words")
    if not sentence.endswith("."):
        raise ValueError("explanation should end with a full stop")
    if sentence.count(".") != 1:
        raise ValueError("explanation must be a single sentence")
    if "http" in sentence:
        raise ValueError("grandma does not need links")
    return sentence


def emit(sentence: str) -> None:
    for base in (Path("/output"), Path("output")):
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(sentence + "\n",
                                             encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("no output directory accepted the entry")


if __name__ == "__main__":
    emit(sanity_check(EXPLANATION))
