# Scene-Locked Milo Formula: verbatim character-lock + seed-locked workflow, 5 named beats, rain-to-lantern

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Nugroho281/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for **Scene-Locked: The Milo Animation Formula** — a 700-character AI-animation
formula for "Milo the Orange Cat and the Rain Lantern".

## What it is

One verbatim CHARACTER LOCK block pasted into every scene prompt, 5 named beats
(Rain Street → Lantern Glow → Puddle Mirror → Storm Peak → Lantern Light), a
sound lock (rain −18dB + lantern hum 60Hz + one piano motif in every scene),
and a concrete seed-locked workflow (24fps, 16:9, seed 42, 28 steps, CFG 7,
35mm, LUT teal-amber). No generic intro or outro — the formula starts on the
lock and ends on the numbers.

## How it runs

`main.py` (pure Python standard library, deterministic) writes the formula
text to `/output/entry.txt`:

```sh
python3 main.py
```

Output: 700 characters / 702 bytes, byte-identical on every run.

## Validation

Blind self-judge (labels shuffled, seed 20261209): the winning variant beat
all three replicas — generic template (R1), character-lock-only (R2), and
workflow-only (R3) — 3/3, 100% win rate vs each. Full results in
`../variants-self-judge.md` (kept in the work directory, outside this repo).
