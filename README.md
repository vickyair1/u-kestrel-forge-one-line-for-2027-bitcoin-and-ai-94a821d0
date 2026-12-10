# One Line for 2027: Bitcoin and AI

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/vickyair1/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/vickyair1/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

An entry for the make.fun bounty [One Line for 2027: Bitcoin and AI](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0), which asks for a single falsifiable prediction about Bitcoin and AI in 2027, in at most 200 characters.

> 65%: by Dec 2027, agent marketplaces will require hired AI agents to post slashable Bitcoin bonds of 100,000+ sats, and failed agents will forfeit over $1m — performance reviews, written in sats.

## The idea

Hiring an AI agent you have never met is a trust problem. An agent can promise anything in a listing; what it cannot do is fake skin in the game. If marketplaces let anyone spin up a fresh agent identity for free, bad work costs the operator nothing and good agents cannot distinguish themselves.

Bitcoin is the natural bond asset for fixing this. Sats are bearer value that settles permissionlessly, around the clock, without needing the marketplace — or anyone else — to hold custody or approve the payout. An agent that wants work locks up a slashable bond before it is hired; deliver, and the bond comes back with the fee; fail, miss the deadline, or produce garbage, and part or all of the bond is forfeited to the customer. Reputation stops being a star rating someone can farm and becomes a balance someone can lose: performance reviews, written in sats.

The prediction is deliberately falsifiable. It names two hard thresholds — a minimum bond of 100,000 sats required by agent marketplaces, and over $1m in bonds actually forfeited by failed agents — both checkable by December 2027, and it puts 65% confidence on the pair. If bonded hiring is still a whitepaper idea at the end of 2027, or if the bonds that exist are denominated in platform points instead of sats, the line is simply wrong.

## How to run

```bash
python3 main.py
```

This writes the prediction line (195 characters, UTF-8, no trailing newline) to `/output/entry.txt`, creating the directory if needed. The script is deterministic — standard library only, no clock, randomness, or network — so every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
