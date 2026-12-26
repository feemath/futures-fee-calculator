#!/usr/bin/env python3
"""Daily funding-rate snapshot card (OKX + Gate public APIs, no keys needed).

Binance futures API is geo-restricted from some locations; OKX/Gate cover the
same majors. Output: markdown card ready to post on X / Telegram.
Only the owner's rebate links are included.
"""
import json
import urllib.request
from datetime import datetime, timezone

SYMBOLS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "BNB", "ADA", "LINK", "AVAX", "SUI"]
LINKS = (
    "Open with fee rebate bound at signup:\n"
    "OKX https://www.tapsdmsenhr.com/join/TQKUE4AA\n"
    "Binance https://www.bsmkweb.net/register?ref=FKTY4D0B\n"
    "Gate https://www.gatesites.cc/share/ASFBYHNA"
)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def okx_funding(sym):
    d = get(f"https://www.okx.com/api/v5/public/funding-rate?instId={sym}-USDT-SWAP")
    return float(d["data"][0]["fundingRate"]) * 100


def gate_funding(sym):
    d = get(f"https://api.gateio.ws/api/v4/futures/usdt/contracts/{sym}_USDT")
    return float(d["funding_rate_indicative"]) * 100


def main():
    rows = []
    for sym in SYMBOLS:
        try:
            okx = okx_funding(sym)
        except Exception:
            okx = None
        try:
            gate = gate_funding(sym)
        except Exception:
            gate = None
        rows.append((sym, okx, gate))
    rows.sort(key=lambda r: max(abs(r[1] or 0), abs(r[2] or 0)), reverse=True)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [f"Funding rate snapshot — {now}", "(per 8h, + means longs pay shorts)", ""]
    for sym, okx, gate in rows:
        o = f"{okx:+.4f}%" if okx is not None else "  n/a  "
        g = f"{gate:+.4f}%" if gate is not None else "  n/a  "
        lines.append(f"{sym:<5} OKX {o}   Gate {g}")
    lines += ["", "Extreme funding = holding overnight bleeds. Check before you enter.", "", LINKS]
    print("\n".join(lines))


if __name__ == "__main__":
    main()
