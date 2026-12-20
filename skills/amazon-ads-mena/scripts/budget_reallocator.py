#!/usr/bin/env python3
"""Suggest daily-budget changes per campaign against a target ACoS.

Input: campaign report with Campaign Name, Budget (daily), Spend, Sales columns.
Usage:
  python budget_reallocator.py campaigns.csv --target-acos 9 [--deal-mode]
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import col, load_rows, num  # noqa: E402


def factor(acos, cap, deal):
    head = 2.0 if deal else 1.5  # keep this many points under the cap going into deals
    if acos is None:
        return 1.0, "no sales - review bids/targets before adding budget"
    if acos < cap * 0.55:
        return 1.6, "very efficient - scale"
    if acos < cap - head:
        return 1.3, "efficient - scale"
    if acos <= cap:
        return 1.0, "near cap - hold, watch daily"
    if acos <= cap * 1.35:
        return 0.75, "over cap - trim, review search terms"
    return 0.5, "far over cap - cut, negate waste, lower bids"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--target-acos", type=float, default=9.0)
    ap.add_argument("--deal-mode", action="store_true")
    ap.add_argument("--out", default="budget_plan.csv")
    a = ap.parse_args()

    rows = load_rows(a.report)
    c_name = col(rows, "Campaign Name", "Campaign")
    c_bud = col(rows, "Budget")
    c_sp = col(rows, "Spend")
    c_sales = col(rows, "Sales")

    plan, old_t, new_t, sp_t, sa_t = [], 0, 0, 0, 0
    for r in rows:
        bud, sp, sa = num(r[c_bud]), num(r[c_sp]), num(r[c_sales])
        acos = sp / sa * 100 if sa else None
        f, why = factor(acos, a.target_acos, a.deal_mode)
        new = round(bud * f / 50) * 50 or bud
        plan.append({"campaign": r[c_name], "acos_%": round(acos, 1) if acos is not None else "",
                     "budget_now": bud, "budget_new": new, "change": f"{(new / bud - 1) * 100:+.0f}%" if bud else "",
                     "reason": why})
        old_t, new_t, sp_t, sa_t = old_t + bud, new_t + new, sp_t + sp, sa_t + sa

    plan.sort(key=lambda x: x["budget_new"] - x["budget_now"], reverse=True)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(plan[0].keys()))
        w.writeheader()
        w.writerows(plan)
    for p in plan:
        print(f"{str(p['campaign'])[:32]:<32} ACoS {str(p['acos_%']):>5}%  {p['budget_now']:>8,.0f} -> {p['budget_new']:>8,.0f}  {p['reason']}")
    print(f"\nAccount ACoS now: {sp_t / sa_t * 100 if sa_t else 0:.1f}% | daily budget {old_t:,.0f} -> {new_t:,.0f}")
    print(f"Saved -> {a.out}")


if __name__ == "__main__":
    main()
