# cat-innocent

[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/zonzonbk88/cat-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/zonzonbk88/cat-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

A single-frame visual joke drawn entirely in code (Python 3 + Pillow, no
assets, fully deterministic).

An orange tabby sits prim and haloed in a sunlit room — chin up, eyes
looking up and away, front paws pressed neatly together, tail curled tidily
around its feet. The picture of innocence. Except one front paw is dipped in
bright turquoise paint, and a trail of large turquoise paw prints curves
across the wooden floor from a tipped-over paint can straight to that paw.
One clue carries the whole joke; there is no caption, because none is needed.

## Run

```bash
pip install Pillow
python3 main.py            # writes /output/entry.png if writable,
                           # otherwise entry.png beside main.py
python3 main.py out.png    # explicit output path
```

Output is a 1024×1024 PNG (rendered at 2× and downscaled for smooth edges),
well under 1 MiB.

## Notes

- Concept selection (8 candidates, pairwise tournament, stress test against
  three baseline concepts) is logged in `candidates.md`.
- The turquoise-on-warm palette is deliberate: the clue is the only saturated
  cool colour in the frame, so the trail reads even at thumbnail size.
