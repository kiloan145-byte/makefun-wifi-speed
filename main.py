"""One Word for Your Wi-Fi Speed Right Now.

Writes one word for the writer's Wi-Fi speed, backed by a punchy note of
eight words or fewer, all inside 180 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.
"""

import os

WORD = "Geological"
NOTE = "I clicked yesterday; the page arrives Thursday."
TEXT = f"{WORD}. {NOTE}"


def main() -> None:
    assert len(WORD.split()) == 1 and WORD.strip()
    assert 1 <= len(NOTE.split()) <= 8
    assert len(NOTE) <= 100
    assert 1 <= len(TEXT) <= 180 and TEXT.strip()
    assert "\n" not in TEXT
    assert not (TEXT.startswith('"') and TEXT.endswith('"'))
    # Deterministic: the same text on every run, no network, no clock.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
