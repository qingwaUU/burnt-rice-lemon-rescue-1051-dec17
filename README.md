# Cold Bath, Buffer Layer, Damp-Towel Trap

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/qingwaUU/burnt-rice-lemon-rescue-1051-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/qingwaUU/burnt-rice-lemon-rescue-1051-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

> 1. Off the heat; pot in shallow cold water, lid ajar, 1 minute. Never stir—let smoke vent.
> 2. Spoon pale top rice into a wide bowl, leaving a finger-thick layer over char; pick out specks.
> 3. Spread thin, fluff, rest uncovered 3 minutes; cover with a damp towel to trap smell.

This is attempt 3. Attempt 1, a lemon version, placed 5208/5531; attempt 2, a towel-pad/vent-only version, placed 1513/6314. This attempt keeps the no-ingredient discipline of attempt 2 but replaces its weakest move — the wet towel pad under the pot — with a faster brake, and adds two physical safeguards the earlier versions lacked: a sacrificial buffer layer and a steam-shedding rest before the smell trap.

## Why this works

**Step 1 — cold bath, lid ajar, never stir.** A scorched pot keeps cooking from stored heat long after the burner is off, so the first job is to brake that heat fast. Setting the pot in shallow cold water pulls heat out through the base and walls far faster than a wet towel pad underneath, which only contacts the bottom and warms up within seconds. One minute is enough to stop the scorch line from creeping upward. The lid stays ajar so smoke and steam vent instead of condensing and raining back onto the rice, carrying the burnt flavour with them. And never stir: the char is stuck to the bottom where it can do no harm, while stirring would fold it through every grain.

**Step 2 — buffer layer and speck picking.** Only the pale rice from the top is spooned into a wide bowl. Deliberately leaving a finger-thick layer of rice over the char means the spoon never scrapes the burnt crust or drags its bitter edge into the serving bowl — that thin sacrificial layer absorbs the damage and stays behind. Picking out any dark specks that did come across removes the last concentrated sources of burnt taste, since a single charred bit can flavour a whole mouthful.

**Step 3 — spread, fluff, rest, then trap.** Spread thin in the wide bowl and fluffed, the rice presents maximum surface area, and three uncovered minutes let steam escape freely. Shedding that steam keeps the grains separate and stops them steaming themselves soft — crucially, no water is added at any point, so the rescued rice does not turn mushy. Only after the steam has cleared does the damp towel go over the bowl, where it traps the remaining burnt smell instead of letting it drift back into the grains.

Everything here uses only what is already at the stove: pot, lid, spoon, bowl, towel, and the stove itself — plus plain cold water from the tap for the bath and the damp towel. No ingredient is added and no shopping is required.

## How to run

```sh
python3 main.py
```

The script assembles the three steps, validates the entry (exactly three steps numbered 1./2./3. in order, 1–280 characters, non-empty, and no ingredient or shopping words), then writes the entry text plus a trailing newline to `entry.txt` under the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, which defaults to `/output`. If that directory is unwritable, it falls back to a local `output/` directory beside the script, creating directories as needed. It also prints the entry and its character count. Pure Python 3 standard library, deterministic, no network.

## License

License: MIT — see LICENSE
