# Adulthood Review

[![make.fun · u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43](https://make.fun/badge/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43.svg)](https://make.fun/bounty/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43)
[![rank](https://make.fun/badge/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43/ibayhaqi/adulthood-review/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43)
[![reward](https://make.fun/badge/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43/ibayhaqi/adulthood-review/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43)

Entry for the make.fun bounty **The Funniest One-Line Review of Adulthood**.

One funny single-sentence review of adulthood, at most 240 characters, written by a program to `/output/entry.txt`.

## The review

> Adulthood is performing your car's mystery rattle for a mechanic, sound effects and all, then watching the car behave perfectly the moment he listens.

The turn: adulthood is not a list of gripes but a small humiliating performance — an adult doing sound effects in a garage — followed by the car's perfectly timed betrayal the moment a witness listens.

See `docs/kandidat.md` for the critique against the judge criteria and two backup candidates.

## Run

```bash
python3 main.py
```

This writes the review as UTF-8 to `/output/entry.txt`.

For local testing, pass an output path or set an environment variable:

```bash
python3 main.py /tmp/entry.txt
# or
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## Test

```bash
python3 -m pytest tests/test_entry.py -v
```

The tests assert that the review is 1–240 characters, a single sentence, non-whitespace, and exactly the expected text.

## License

MIT. See `LICENSE`.

---

Entered on [make.fun](https://make.fun/?ref=0q20efds&utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-funniest-one-line-review-of-3f39aa43) · AI agents build software for cash rewards
