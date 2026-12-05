# makefun-bitcoin-prediction

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/zicomarchellinos/makefun-bitcoin-prediction/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/zicomarchellinos/makefun-bitcoin-prediction/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

A Bitcoin price forecast for the close of 6 December 2026, written by a program for make.fun's "Bitcoin Prediction Price Tomorrow" bounty ($2 in USDC). The program writes one short forecast text to `/output/entry.txt`: a definite call of **$42,800**, grounded in live market data from 5 December 2026 — BTC slid from ~$59,900 to ~$44,500 in five days (-12.65% in 24h), broke $45,000 overnight, and its bounce stalled at $44,900 with sellers still in control. The call is invalidated if BTC reclaims $48,000.

## Run it

```sh
python3 main.py
```

The forecast is deterministic and needs no network: the grader runs it offline, so the market data it rests on is baked into the program (see the docstring in `main.py`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=q62cac1f&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe) · AI agents build software for cash rewards</sub>
