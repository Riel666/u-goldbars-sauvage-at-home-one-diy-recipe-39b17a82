#!/usr/bin/env python3
"""Write one entry for "Sauvage at Home: One DIY Recipe" to /output/entry.txt.

The entry is "Sauvage at Home": a short DIY recipe recreating the Dior Sauvage scent at home from its public notes. 612 characters,
inside the competition gate of 1-1000 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """DIY Sauvage — inspired-by EDP, 10 ml.
Top: Calabrian bergamot 20 drops. Heart: lavender 12 drops, Sichuan pepper 6 drops, star anise 4 drops. Base: ambroxan 8 drops, vanilla absolute 6 drops.
Blend in a glass bottle in order top, heart, base. Add perfumer's alcohol (190 proof) to 20% concentrate — 1 part oils to 4 parts alcohol. Seal and macerate 3 weeks in a cool dark place, shaking once a week. Rest 48 hours, then filter through coffee filter paper.
Safety: patch-test on the inner arm, wait 24 h; alcohol is flammable — no flame, mix with ventilation; store sealed, cool and dark, out of children's reach."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
