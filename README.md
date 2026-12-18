# Cold Brake, Shallow Spoon, Open Vent

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/qingwaUU/burnt-rice-lemon-rescue-1051-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/qingwaUU/burnt-rice-lemon-rescue-1051-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

> 1. Off the heat now: stand the pot on a cold, soaked towel, lid off; do not stir. 2. Spoon only the pale top rice into a wide, warm bowl, stopping at the first tan, smoky grains; never scrape. 3. Spread it thin, uncovered, 2 minutes to vent steam and smoke; fluff and serve.

## Why this works

Attempt 2, after attempt 1 (lemon juice under a damp towel) placed 5208 of 5531 in round 1. This version adds no ingredient and steams nothing. First it arrests the scorch: off the heat at once, the pot stood on a cold, soaked towel to brake the stored heat that keeps cooking the bottom, lid off so smoky steam leaves instead of condensing back, and no stirring to drag charred grains upward. Then it separates at a sensory stop-line — spoon only the pale top rice, shallowly, into a wide, warm bowl — wide for the venting to come, warm so the rescued rice does not go cold while it vents — and stop at the first tan, smoky-smelling grains, never scraping the crust. Finally it vents instead of covering: spread thin and uncovered for two minutes, surface area lets steam and smoke escape so the grains stay separate and fluffy rather than turning mushy under a towel. Fluff, serve, and the saved rice still tastes like rice. Every tool named — towel, lid, spoon, bowl, stove — is already at hand; no gadget, no shopping trip.

## How to run

```bash
python3 main.py
```

This validates the entry (1–280 characters, exactly three numbered steps in order: `1.`, `2.`, `3.`), writes it followed by a newline to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`, with a local `output/` fallback if that is unwritable), and prints it with its character count. Pure Python standard library, deterministic, no dependencies and no network access.

## License

MIT — see [LICENSE](LICENSE).
