#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (also ./output/entry.txt when
/output is not writable, e.g. local runs).
"""

import os
import sys

ENTRY = """MILO FORMULA — Milo the Orange Cat and the Rain Lantern.
LOCK (verbatim in every prompt): Milo, small orange tabby, cream belly, green eyes, red scarf, round ears, 3:4 body. Palette: wet cobalt street, amber lantern glow #FFB347. 24fps, 16:9, dolly-in, eye level.
TEMPLATE: [LOCK] + [SCENE] + [ACTION] + rain, reflections, lantern light, rim light, film grain, no text.
SOUND: rain -18dB always; lantern hum 220Hz sine, +2dB when lit; piano 72bpm D minor; no dialogue, one meow per scene.
CHAIN: Midjourney v6 --ar 16:9 --style raw, seed 42, one character sheet as first frame of every clip; Runway Gen-4 / Kling 2.1, 5s clips, brush rain only, camera fixed; Topaz 4x, denoise 20; Resolve teal-amber LUT, grain 8%, loudness -16 LUFS; 6-frame crossfades.
SCENES: 1 rainy street, Milo finds the lantern; 2 lantern flickers, Milo paws it; 3 glow spreads, rain slows; 4 Milo carries the lantern home, lights follow.
GATE: same seed, LOCK and LUT every scene; reject clips where scarf or eyes drift."""


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of range", file=sys.stderr)
        return 1
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            print(f"wrote {path}: {len(text)} chars")
            return 0
        except OSError:
            continue
    print("no writable output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
