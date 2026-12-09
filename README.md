# Milo Animation Formula

[![Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bigmaster959-new/milo-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bigmaster959-new/milo-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked animation formula for AI video of Milo the Orange Cat and the Rain Lantern, from the first rainy street to the lantern's glow. `main.py` writes the formula to `/output/entry.txt`.

## What it covers

- **Prompt template** — a fill-in formula (`[LOCK] + [SCENE] + STYLE + camera + mood`) with a negative prompt, applied scene by scene.
- **Character lock** — Milo's design (orange tabby, white chest/muzzle, green eyes, stocky build, 1:2.2 head:body) and the Rain Lantern's design (round paper lantern, amber glow, bamboo ribs, red tassel) repeated verbatim in every shot so nothing drifts.
- **Sound lock** — rain loop, lantern hum and a piano motif at fixed levels, identical mix in every scene.
- **Workflow and settings** — reference image with locked seed, image-to-video settings (CFG 7, 24 fps, 5 s clips), upscale and edit, concrete enough to follow without guessing.
- **Visual quality** — cinematic 2.5D anime look, teal-blue rain night against amber lantern light, rim light, shallow depth, slow dolly/pan only.
- **Scene-by-scene application** — four scenes from the lantern dark on a rainy street to it fully lit in the square.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (996 characters, within the 1–1000 character gate).

## Bounty

[Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) on make.fun.

Optional: earn referral rewards, a second way to make money — https://make.fun/r/3y5654gr
