#!/usr/bin/env python3
"""Simple Crypto Futures Fee & Rebate Calculator (zero dependencies)."""


def calc_annual_fee(monthly_volume_usdt: float, fee_rate_pct: float, rebate_pct: float = 0.0):
    annual_volume = monthly_volume_usdt * 12
    gross_fee = annual_volume * (fee_rate_pct / 100.0)
    rebate_saved = gross_fee * (rebate_pct / 100.0)
    net_fee = gross_fee - rebate_saved
    return gross_fee, rebate_saved, net_fee


if __name__ == "__main__":
    print("=== Futures Fee & Rebate Calculator ===")
    vol = float(input("Monthly trading volume (USDT, e.g. 100000): ") or 100000)
    maker = float(input("Maker fee rate (%, e.g. 0.02): ") or 0.02)
    taker = float(input("Taker fee rate (%, e.g. 0.05): ") or 0.05)
    rebate = float(input("Rebate / fee discount (%, e.g. 20): ") or 20)

    print(f"\nAnnual Volume: {vol * 12:,.0f} USDT\n")
    for label, rate in [("Maker (Limit)", maker), ("Taker (Market)", taker)]:
        gross, saved, net = calc_annual_fee(vol, rate, rebate)
        print(f"[{label} @ {rate}%]")
        print(f"  Gross Fee  : {gross:,.2f} USDT / year")
        print(f"  Rebate Save: {saved:,.2f} USDT / year ({rebate}%)")
        print(f"  Net Fee    : {net:,.2f} USDT / year\n")
