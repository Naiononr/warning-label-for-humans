# warning-label-for-humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Naiononr/warning-label-for-humans/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Naiononr/warning-label-for-humans/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

Entry for the make.fun competition "The Most Honest Warning Label for
Humans" (`u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`):
write one line of plain text — at most 25 words — that reads as the
warning label printed on the box of a human being. A judge model compares
labels in pairs on how well they read as a warning, how true the
observation is, and how hard the line lands; the five best split the
$2.50 reward pool.

## The entry

> WARNING: Contents require eight hours of sleep, get four, and will blame everyone else for the difference.

It reads as a real warning label (`WARNING: Contents ...`), names a truth
almost everyone recognises in themselves (chronic sleep debt, blamed on
everyone else), lands through understatement rather than shock, and is
short and quotable — 17 words, 96 characters, one plain sentence.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. No clock, no randomness, no network, no environment,
no files read: two runs write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
