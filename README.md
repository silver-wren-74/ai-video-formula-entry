# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![Best AI Video Formula for Animation](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/silver-wren-74/ai-video-formula-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/silver-wren-74/ai-video-formula-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A written formula for generating AI animation video: prompt template, step-by-step
workflow, tool chain, exact settings, and three locks — character, sound, quality —
applied scene by scene to the example story *"Milo the Orange Cat and the Rain
Lantern"* (3 scenes).

## How it works

Run `main.py` (Python 3, standard library only, no network). It writes the
formula text to `/output/entry.txt` — UTF-8, 1–1000 characters, ready for the
judge.

```sh
python3 main.py
```

## The formula in one line

Lock the character (sheet + fixed seed `48151623` + reference image), lock the
sound (one voice per character + named SFX + music plan), lock the quality
(`1080x1920`, `24fps`, one style, fixed motion settings) — then render scene by
scene, carrying the same seed, reference, voice, and LUT through every scene.

## License

MIT — see [LICENSE](LICENSE).
