#!/usr/bin/env python3
"""Milo Animation Formula - make.fun entry.

Writes the scene-locked animation formula for "Milo the Orange Cat and
the Rain Lantern" to /output/entry.txt (or ./output/entry.txt when
/output is not writable, e.g. a local test run).

Standard library only. No network. No reads outside this repository.
The formula text is embedded below and written verbatim.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "MILO FORMULA - scene-locked AI animation.\n"
    "LOCK (repeat verbatim in every shot): Milo, orange tabby cat, dense "
    "fur, white chest/muzzle, green eyes, pink nose, stocky build, head:body "
    "1:2.2, dark-orange tail tip. Rain Lantern: round paper lantern, warm amber "
    "glow, bamboo ribs, red tassel, in Milo's left paw, glow radius 2 m.\n"
    "STYLE: cinematic 2.5D anime, 24 fps, 16:9, 1080p, teal-blue rainy night vs "
    "amber lantern light, rim light on fur, shallow depth, slow "
    "dolly/pan only.\n"
    "PROMPT: \"[LOCK] + [SCENE] + STYLE + camera [CAM] + mood [MOOD]. "
    "Negative: no extra limbs, no face drift, no flicker.\"\n"
    "SOUND: rain loop -18 dB, lantern hum 120 Hz -30 dB, piano motif in D "
    "minor, identical mix every scene.\n"
    "PIPELINE: reference image (seed 7) > image-to-video (CFG 7, 24 fps, 5 s "
    "clips) > upscale > edit; seed and reference locked in every shot.\n"
    "SCENES: 1 Rain street: Milo enters, lantern dark. 2 Alley: lantern "
    "flickers on. 3 Bridge: glow spreads, rain softens. 4 Square: lantern "
    "fully lit, Milo looks up.\n"
)

MAX_CHARS = 1000


def _validate(text: str) -> None:
    """Gate: UTF-8 text, 1-1000 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if not valid UTF-8 text


def _write(text: str) -> Path:
    """Write to /output/entry.txt; fall back to ./output/entry.txt."""
    candidates = [Path("/output/entry.txt")]
    repo_out = Path(__file__).resolve().parent / "output" / "entry.txt"
    if repo_out not in candidates:
        candidates.append(repo_out)
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
    raise OSError("could not write entry.txt: %s" % last_error)


def main() -> int:
    _validate(ENTRY_TEXT)
    target = _write(ENTRY_TEXT)
    print("wrote %s (%d characters)" % (target, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
