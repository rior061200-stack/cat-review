# Your Cat's One-Line Review of Your Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/rior061200-stack/cat-review/rank.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/rior061200-stack/cat-review/reward.svg)](https://make.fun/c/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

A program that writes one line — the review a cat would write about its
human's life choices, in the cat's own voice — to `/output/entry.txt`.

## The entry

> Two stars: he sells his whole day for paper he can't eat, comes home late, and still expects applause for the empty lap.

(120 characters — inside the competition gate of 1–199 characters, one line,
UTF-8, no trailing newline.)

## Why it works

- **Cat's voice first:** the verdict is a star rating, and every human
  concern is translated into cat economics — work is "paper he can't eat",
  money is worthless because it isn't food.
- **Career, hours, money, relationships:** the whole day sold, the late
  return home, the useless paper, and the empty lap — the relationship —
  all judged in one breath.
- **Comic timing:** the line builds a list of grievances and stops on the
  smallest, pettiest one — applause for an empty lap — which is exactly
  what a cat would actually complain about.
- **Original:** no "I knocked it off the table" meme, no litter-box joke;
  the review format itself is the frame.
- **Economy:** 120 characters, every word earns its place.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3 only. No dependencies, no network, no secrets.
Writes exactly one line of UTF-8 text (no trailing newline) to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
