# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/adithyafarhan182-bot/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef-repo/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/adithyafarhan182-bot/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef-repo/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A tiny program for the make.fun bounty
[The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef):
the router explains itself, in its own voice, in a single line.

## Run

```sh
python3 main.py
```

That writes the entry to `/output/entry.txt` (falling back to
`output/entry.txt` when `/output` cannot be created).

## How it works

`main.py` holds the router's excuse as a single constant, checks it is
one trimmed line of at most 200 characters, then writes it out. No
dependencies, no network, no randomness — the same line every run, so
the judged text is exactly what the repository shows.

New to make.fun? Join with this referral: https://make.fun/r/mgwpv082
