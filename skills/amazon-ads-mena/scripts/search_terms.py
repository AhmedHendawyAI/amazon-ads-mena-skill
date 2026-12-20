#!/usr/bin/env python3
"""Classify a Sponsored Products Search Term report into harvest / negate / watch.

Usage:
  python search_terms.py report.csv --target-acos 9 --off-catalog "office chair,كرسي مكتب"
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import col, load_rows, num  # noqa: E402

ASIN_RE = re.compile(r"^b0[a-z0-9]{8}$", re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--target-acos", type=float, default=9.0, help="percent")
    ap.add_argument("--min-orders", type=int, default=2)
    ap.add_argument("--waste-clicks", type=int, default=12)
    ap.add_argument("--off-catalog", default="", help="comma-separated words")
    ap.add_argument("--out", default="search_terms_actions.csv")
    a = ap.parse_args()

    rows = load_rows(a.report)
    c_term = col(rows, "Customer Search Term", "Search Term")
    c_camp = col(rows, "Campaign Name", "Campaign")
    c_ag = col(rows, "Ad Group Name", "Ad Group")
    c_clk = col(rows, "Clicks")
    c_sp = col(rows, "Spend")
    c_sales = col(rows, "Total Sales", "Sales")
    c_ord = col(rows, "Total Orders", "Orders")

    agg = defaultdict(lambda: {"clicks": 0, "spend": 0, "sales": 0, "orders": 0, "sources": set()})
    for r in rows:
        t = str(r[c_term] or "").strip().lower()
        if not t:
            continue
        g = agg[t]
        g["clicks"] += num(r[c_clk])
        g["spend"] += num(r[c_sp])
        g["sales"] += num(r[c_sales])
        g["orders"] += num(r[c_ord])
        g["sources"].add(f"{r[c_camp]} / {r[c_ag]}")

    off = [w.strip().lower() for w in a.off_catalog.split(",") if w.strip()]
    out = []
    for t, g in agg.items():
        acos = g["spend"] / g["sales"] * 100 if g["sales"] else None
        cpc = g["spend"] / g["clicks"] if g["clicks"] else 0
        if any(w in t for w in off):
            action = "NEGATE_OFF_CATALOG"
        elif g["orders"] >= a.min_orders and acos is not None and acos <= a.target_acos:
            action = "HARVEST_ASIN" if ASIN_RE.match(t) else "HARVEST_EXACT"
        elif g["clicks"] >= a.waste_clicks and g["orders"] == 0:
            action = "NEGATE_WASTE"
        else:
            action = "WATCH"
        out.append({
            "action": action, "search_term": t, "clicks": int(g["clicks"]),
            "spend": round(g["spend"], 2), "sales": round(g["sales"], 2),
            "orders": int(g["orders"]),
            "acos_%": round(acos, 1) if acos is not None else "",
            "suggested_exact_bid": round(cpc * 1.15, 2) if action.startswith("HARVEST") else "",
            "negate_in": " | ".join(sorted(g["sources"])),
        })

    order = {"NEGATE_WASTE": 0, "NEGATE_OFF_CATALOG": 1, "HARVEST_EXACT": 2, "HARVEST_ASIN": 3, "WATCH": 4}
    out.sort(key=lambda x: (order[x["action"]], -x["spend"]))
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    waste = sum(x["spend"] for x in out if x["action"].startswith("NEGATE"))
    total = sum(x["spend"] for x in out)
    print(f"Terms: {len(out)} | spend {total:,.2f}")
    for k in order:
        n = sum(1 for x in out if x["action"] == k)
        print(f"  {k:<20} {n}")
    print(f"Spend on terms to negate: {waste:,.2f} ({waste / total * 100 if total else 0:.1f}% of spend)")
    print(f"Saved -> {a.out}")


if __name__ == "__main__":
    main()
