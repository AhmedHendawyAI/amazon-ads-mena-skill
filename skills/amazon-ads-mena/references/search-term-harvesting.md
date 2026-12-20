# Search-term harvesting

## Inputs
Sponsored Products → Search term report, 14–30 days. Columns used: Campaign Name,
Ad Group Name, Customer Search Term, Impressions, Clicks, Spend, 7 Day Total Sales,
7 Day Total Orders.

## Rules (defaults, all configurable in `scripts/search_terms.py`)
| Bucket | Rule |
|---|---|
| **Harvest** | orders ≥ 2 and ACoS ≤ target |
| **Negate (waste)** | clicks ≥ 12 and orders = 0 |
| **Negate (off-catalog)** | contains any user-given off-catalog word |
| **Watch** | everything else with spend |

ASIN-looking terms (`b0xxxxxxxx`) go to a product-targeting list, not keywords.

## Building the Exact campaign
1. One Manual campaign per product family, e.g. `backrest - Exact`, `pillows - Exact`.
2. Start bid = harvested term's average CPC × 1.1–1.2 (it has proven it converts).
3. Add each harvested term as **Negative Exact** in the Auto/Broad ad group it came from.
4. Leave the Auto campaign running — it is the discovery engine.
5. Review after 7 days: CPC, ACoS per keyword, Top-of-Search share.

## Negatives that are almost always worth checking
- Marketplace navigation words ("amazon", "امازون") with no orders.
- Neighbor categories the brand does not sell (e.g. office chairs for a pillow brand).
- Competitor brand names with clicks and no orders.

Never negate a term that has orders just because its ACoS is high — lower its bid in Exact instead.
