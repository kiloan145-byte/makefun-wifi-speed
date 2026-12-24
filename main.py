"""One Word for Your Wi-Fi Speed Right Now.

Writes one word for the writer's Wi-Fi speed, backed by a punchy note of
eight words or fewer, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only; deterministic, no network.

The word is "Coy": five bars promise everything, then the signal turns
shy the moment anyone actually clicks. The betrayal timing is the joke,
and it lands in six words total. Era metaphors (geological, prehistoric)
ranked worse in a field crowded with them, so the final entry keeps the
scene concrete, modern, and instantly recognizable.
"""

import os

WORD = "Coy"
NOTE = "Five bars until I click."
TEXT = f"{WORD}. {NOTE}"


def validate(text: str) -> None:
    """Enforce the bounty gate and the judge's one-word-plus-note shape."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.startswith('"') and text.endswith('"'):
        raise ValueError("entry must not be wrapped in quotes")
    if not 1 <= len(text) <= 180 or not text.strip():
        raise ValueError("entry must be 1-180 characters, not only whitespace")
    if len(WORD.split()) != 1:
        raise ValueError("the speed must be a single word")
    if not 1 <= len(NOTE.split()) <= 8 or len(NOTE) > 100:
        raise ValueError("the note must be at most eight words / 100 characters")


def main() -> None:
    validate(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
