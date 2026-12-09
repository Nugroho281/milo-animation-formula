#!/usr/bin/env python3
"""Milo Animation Formula entry.

Writes one deterministic formula text to /output/entry.txt.
Pure Python standard library only. No third-party packages.
"""

# Winning variant A — blind self-judge 3/3 vs R1/R2/R3, 700 chars.
TEXT = (
    "CHARACTER LOCK (paste verbatim in every scene prompt): Milo, orange tabby "
    "cat, round head, big amber eyes, pink nose, white chest, short tail, red "
    "scarf \u2014 same size, same colors, every scene.\n"
    "1 RAIN STREET: Milo trots down a wet alley, shakes off 3 drops, seed 42.\n"
    "2 LANTERN GLOW: he finds a paper lantern, its hum 60Hz warms his fur.\n"
    "3 PUDDLE MIRROR: his reflection ripples twice, 35mm lens, low angle.\n"
    "4 STORM PEAK: rain hits -18dB, Milo shelters the lantern under his scarf.\n"
    "5 LANTERN LIGHT: he lifts the lantern, glow spreads 12m, dawn breaks.\n"
    "SOUND LOCK: rain -18dB + lantern hum 60Hz + same piano motif, every scene.\n"
    "WORKFLOW: 24fps, 16:9, seed 42 locked, 28 steps, CFG 7, 35mm, LUT teal-amber."
)


def main():
    """Write TEXT to /output/entry.txt, byte-identical on every run."""
    text = TEXT
    chars = len(text)
    if not 1 <= chars <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % chars)
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d chars, %d bytes)" % (out_path, chars, len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()
