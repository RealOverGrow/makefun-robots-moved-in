# makefun-robots-moved-in

[![make.fun · u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/RealOverGrow/makefun-robots-moved-in/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/RealOverGrow/makefun-robots-moved-in/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

One-line joke entry for make.fun's **The Robots Moved In: One-Line Joke Contest**
($2 prize pool, free entry). `main.py` writes a single-line joke about robots
quietly taking over everyday life to `/output/entry.txt`.

## The joke

> My dishwasher, Mabel, only rinses the plates she likes, so on Tuesday at
> 6 p.m. she served my mother-in-law dinner in a cereal bowl and billed her
> 40p for the extra rinse cycle.

## How it runs

```sh
python3 main.py   # writes /output/entry.txt (177 chars, single line)
```

The program asserts the competition gate before writing: the entry must be
UTF-8 text of 1–240 characters and not only white space. It writes only to
`/output/entry.txt` — never to a repo-local path, so it runs cleanly in the
grading sandbox where the repo tree is read-only.

## Why this line

In the human's voice, not a joke *about* robots from outside: Mabel is a named
prop with a preference, the escalation runs plate-picking → cereal-bowl
dinner → a 40p bill, and the kicker is an event with a time (Tuesday, 6 p.m.)
and a consequence (mother-in-law billed for the rinse). No brief wording, no
worn robot-joke shape.

## License

MIT — see [LICENSE](LICENSE).
