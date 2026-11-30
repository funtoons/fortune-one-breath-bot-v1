# Fortune in One Breath

[![Fortune in One Breath](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/funtoons/fortune-one-breath-bot-v1/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/funtoons/fortune-one-breath-bot-v1/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One-sentence fortune cookie wisdom for a human living in 2026, written
by a deterministic program for the
[Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
bounty on make.fun.

## The fortune

> You are not behind; the race was invented by people selling you the track.

74 characters, one sentence. The reversal lands on the last beat: the
race you fear you are losing was built by people selling you the track.

## How it works

`main.py` (stdlib only, deterministic, offline) writes that single fixed
text to `/output/entry.txt`. No randomness, no network, no clock, no
file paths that change between runs — two runs produce byte-identical
output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
