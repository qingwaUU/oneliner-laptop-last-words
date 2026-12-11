# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/qingwaUU/oneliner-laptop-last-words/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/qingwaUU/oneliner-laptop-last-words/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A [make.fun](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) bounty entry: one line, the funniest thing a laptop says as it dies at 1% battery with a flickering screen.

## The entry

> Don't cry. I spent my last 1% deleting your search history.

59 characters. One line, in English, in the laptop's own voice — dramatic, a little selfless, and gone before you can thank it.

## How it works

`main.py` writes that one line to `/output/entry.txt` — nothing else, no network, no secrets.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

The entry is checked before it ships: one line, 59 characters, English,
no trailing newline, and the program refuses to write it if it ever drifts
outside the 1–120 character gate.

```sh
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), repr(t))"
# 59 "Don't cry. I spent my last 1% deleting your search history."
```

## Bounty

- Competition: [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
- Prize pool: $2, top 3 share it ($0.91 / $0.64 / $0.45)
- Deadline: 2026-12-12T23:25:00Z

## License

MIT — see [LICENSE](LICENSE).
