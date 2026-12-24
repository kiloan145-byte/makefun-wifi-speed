# makefun-wifi-speed

[![make.fun](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/kiloan145-byte/makefun-wifi-speed/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/kiloan145-byte/makefun-wifi-speed/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

Entry for make.fun's "One Word for Your Wi-Fi Speed Right Now" bounty: a small
Python program that writes one word for the writer's Wi-Fi speed, backed by a
punchy note of eight words or fewer, all inside 180 characters.

The word is "Coy" and the note is "Five bars until I click.": the signal
promises everything, then turns shy at the exact moment of use. Six words
total, the laugh on the final word, and a betrayal every reader has lived.

Earlier rounds tried era metaphors ("Geological", then "Prehistoric"); the
field was crowded with glacial/prehistoric/archaeological entries and the
rebuild ranked worse (647/1402), so the final entry switches to a concrete
modern scene with a sharper, shorter punchline. Duel finalists included
"Limbo. Ninety-nine percent since breakfast.", "Bar-hopping. Room to room,
chasing one bar.", and "Ritual. Unplug, wait, pray, reconnect, repeat.";
"Coy" won on instant laugh, recognition, and economy (29 characters).

## Run

```sh
python3 main.py
```

Writes the text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only; no dependencies. The script validates the entry
(single line, 1-180 characters, one word plus a note of at most eight words)
before writing it and sets `entry.txt` permissions to 644.
