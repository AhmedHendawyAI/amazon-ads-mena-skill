#!/usr/bin/env python3
"""Deal prices for EVERY FBA SKU on each ASIN, so no sibling SKU undercuts the deal.

deal_price = max_price * (1 - discount) - offset
min_price  = deal_price - floor_gap

Inputs:
  prices.csv     : ASIN, max_price            (one row per ASIN - your price sheet)
  inventory.csv  : SKU, ASIN, fulfillment, qty (all-listings export from Seller Central)
Usage:
  python deal_price.py prices.csv inventory.csv --discount 11 --offset 2 --floor-gap 1
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import col, load_rows, num  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prices")
    ap.add_argument("inventory")
    ap.add_argument("--discount", type=float, default=11.0, help="percent")
    ap.add_argument("--offset", type=float, default=2.0)
    ap.add_argument("--floor-gap", type=float, default=1.0)
    ap.add_argument("--out", default="deal_prices.csv")
    a = ap.parse_args()

    pr = load_rows(a.prices)
    p_asin, p_max = col(pr, "ASIN"), col(pr, "max", "price")
    maxp = {str(r[p_asin]).strip().upper(): num(r[p_max]) for r in pr}

    inv = load_rows(a.inventory)
    i_sku, i_asin = col(inv, "SKU"), col(inv, "ASIN")
    i_ful = col(inv, "fulfil", "channel")
    i_qty = col(inv, "qty", "quantity", "afn")

    out, missing = [], set(maxp)
    for r in inv:
        asin = str(r[i_asin]).strip().upper()
        if asin not in maxp:
            continue
        fba = any(k in str(r[i_ful]).upper() for k in ("AMAZON", "AFN", "FBA"))
        if not fba:
            continue  # merchant-fulfilled SKUs are ignored for deals
        missing.discard(asin)
        m = maxp[asin]
        deal = round(m * (1 - a.discount / 100) - a.offset, 2)
        out.append({"ASIN": asin, "SKU": r[i_sku], "qty": int(num(r[i_qty])),
                    "max_price": m, "deal_price": deal, "min_price": round(deal - a.floor_gap, 2)})

    out.sort(key=lambda x: (x["ASIN"], x["SKU"]))
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["ASIN", "SKU", "qty", "max_price", "deal_price", "min_price"])
        w.writeheader()
        w.writerows(out)
    per = {}
    for o in out:
        per[o["ASIN"]] = per.get(o["ASIN"], 0) + 1
    multi = {k: v for k, v in per.items() if v > 1}
    print(f"{len(out)} FBA SKUs priced across {len(per)} ASINs")
    if multi:
        print("ASINs with several FBA SKUs (all priced together):", ", ".join(f"{k} x{v}" for k, v in multi.items()))
    if missing:
        print("WARNING - no FBA SKU found for:", ", ".join(sorted(missing)))
    print(f"Saved -> {a.out}")


if __name__ == "__main__":
    main()
