# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![Competition](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/udinudin893/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/udinudin893/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the [Best AI Video Formula for Animation](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) bounty on [make.fun](https://make.fun).

## What it is

A compact, repeatable formula (994 characters) for generating AI animation
video that another creator could rerun the next day. It names the prompt
template, the tool chain with exact settings (Midjourney → Kling 2.1 →
Topaz Proteus → CapCut → ElevenLabs), and how each of three things is
locked: the character (character sheet + fixed seed 4242 + reference image
at cw75 in every scene), the sound (one ElevenLabs voice per character,
rain/chime/meow sound design, one 72 BPM piano motif), and the visual
quality (1080x1920, 9:16, 24fps, Pixar-style 3D, one WarmGold LUT, motion
5/10). Applied scene by scene to "Milo the Orange Cat and the Rain
Lantern", with a carry-over rule (next scene starts from the previous
scene's last frame as Kling first-frame) so the same cat, voice and look
survive every scene.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` is pure stdlib (only `os`) and writes the formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), asserting the
competition gate of 1–1000 characters. `entry.txt` in this repo is the
expected output.

## Files

- `main.py` — the entry program
- `entry.txt` — expected output (994 characters)
