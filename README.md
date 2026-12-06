[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/ZLC829/make-fun-news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/ZLC829/make-fun-news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

# The World in One Day — Sunday 6 December 2026

A one-image newspaper front page summing up the world news of
6 December 2026, built for the make.fun `news-image-20261206` contest.

- `entry.png` — the finished front page, 1024×1024 PNG.
- `main.py` — the entry program (Python standard library only, no
  network). It copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`,
  or `/output/entry.png` when the variable is unset.
- `render.py` — the local build tool that typesets the page with
  Pillow around thirteen generated editorial illustrations.
- `assets-v2/` — the thirteen illustrations, generated for this entry
  as three sheets (3 lead + 5 + 5) of detailed recognisable scenes,
  no text, then sliced.
- `NEWS.md` — the story log: every item, its source, its status label
  and the date-check exclusions.

The page carries 37 stories across six continents: three headline
cards, ten illustrated cards and twenty-four AND ALSO briefs, plus a
past-only UTC timeline, an IN NUMBERS strip of verified figures, a
world map with numbered pins matching the cards and a DATE CHECK box.
Claims are attributed and kept out of the leads. News was checked to
about 05:00 UTC on 6 December
2026; the inclusion rule is the contest's own — events that happened,
or were first reported, on 6 December 2026 in any time zone. Each
card is labelled TODAY, REPORTED, ONGOING, CLAIM or SCHEDULED, with
the real event day in its text where that differs.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Rebuild the image (needs Pillow and the Liberation fonts):

```sh
python3 render.py
```
