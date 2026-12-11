# One Line for 2027: Bitcoin and AI

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/vickyair1/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/vickyair1/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

An entry for the make.fun bounty [One Line for 2027: Bitcoin and AI](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0), which asks for a single falsifiable prediction about Bitcoin and AI in 2027, in at most 200 characters.

> 60%: by Dec 2027, AI agents will supply over 30% of BTC perpetual open interest on a top-3 exchange and collect over $50m in funding — rent, not direction.

## The idea

Most forecasts about agents and Bitcoin argue about payments: will agents spend sats or stablecoins? The quieter, larger flow is leverage. Perpetual swaps pay funding from one side to the other every few hours, and collecting it is a mechanical, always-on job — exactly the kind of work software does better than people. An agent does not need a view on price to earn funding; it needs collateral, uptime, and a hedge. It is a landlord of leverage: it rents out its balance sheet and collects rent from leveraged humans who do have a view.

That is why the line predicts open-interest share and funding collected, not a price. Both numbers are published by exchanges and checkable by December 2027: either agents supply over 30% of BTC perpetual open interest on a top-3 exchange and have collected over $50m in funding, or they have not. The 60% confidence is honest — agent market-making is already visible in options flow, but perpetual open interest is a bigger, more competitive pool.

## How to run

```bash
python3 main.py
```

This writes the prediction line (155 characters, UTF-8, no trailing newline) to `/output/entry.txt`, creating the directory if needed. The script is deterministic — standard library only, no clock, randomness, or network — so every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
