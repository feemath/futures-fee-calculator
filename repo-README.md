# futures-fee-calculator

Lightweight, zero-dependency Python tool to calculate crypto perpetual futures Maker/Taker fees, funding rate impact, and annual fee rebates.

## Quick Start

```bash
python3 calc.py
python3 funding_card.py
```

## What's here

- `fee-calculator.html` — a single-file calculator. Enter monthly volume, trading style (taker 0.05% / mixed 0.035% / maker 0.02%) and rebate %, and see monthly fees, rebate back, net paid, and yearly savings.
- `funding_card.py` — prints a funding-rate snapshot (per 8h) for major USDT perpetuals from OKX and Gate public APIs. No API keys needed.

```bash
python3 funding_card.py
```

## Fee facts worth knowing

- Standard-tier USDT perpetual fees on major exchanges are typically maker 0.02%, taker 0.05%. Taker is 2.5x maker.
- Fees are charged on position size, not margin. 1,000 USDT at 10x = 10,000 USDT position; a market round trip costs about 10 USDT, i.e. 1% of margin.
- Funding fees settle every 8 hours between longs and shorts. Extreme funding means holding overnight bleeds by itself.

Example: 500,000 USDT monthly volume, all taker, costs about 250 USDT/month in fees. A 20% fee rebate bound at signup returns about 50 USDT/month automatically.

## Support / low-fee signup links

Disclosure: the links below are referral links. If you sign up through them, this project may earn a commission from the exchange at no extra cost to you, and part of your trading fee is rebated to your account according to each exchange's terms. Check the exchange's fee page for your tier and region; rates can change.

- Yibi — 80% fee rebate: https://urlecg.com/MM123
- CoinW — 60% fee rebate: https://www.cwexb.com/zh_TW/register?r=facai668
- OKX — 20% fee rebate: https://www.tapsdmsenhr.com/join/TQKUE4AA
- Binance — 20% fee rebate: https://www.bsmkweb.net/register?ref=FKTY4D0B
- Gate — 20% fee rebate: https://www.gatesites.cc/share/ASFBYHNA
- Bybit — 20% fee rebate: https://www.bybitglobal.com/invite?ref=Y7OJQGD

Daily funding-rate notes and fee math: https://t.me/DDD33999

Futures trading is risky. Saving on fees cuts costs; it does not guarantee profit. Position size and stop-loss are on you.
