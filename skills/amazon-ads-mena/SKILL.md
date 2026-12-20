---
name: amazon-ads-mena
description: Run and optimize Amazon Sponsored Products / Sponsored Brands for sellers on amazon.eg, amazon.sa and amazon.ae — ACoS caps, search-term harvesting into Exact campaigns, Arabic + English negative keywords, budget reallocation for deal days, deal pricing across every FBA SKU on an ASIN, and Buy Box suppression caused by cheaper prices on your own site. Use when the user shares Amazon Ads or Seller Central reports, asks to audit campaigns, cut wasted spend, prepare for White Friday / Prime Day / Ramadan deals, or fix a lost Buy Box.
---

# Amazon Ads for MENA sellers

A field-tested playbook from running a real Egyptian brand's Amazon account (memory-foam
pillows and back supports, FBA, Arabic + English search traffic). It is opinionated:
one hard profitability cap, structure before bids, and no change without a backup.

## Ground rules (apply to every task)

1. **One hard cap: target ACoS.** Default **9%** of ad sales. Ask the user for theirs if they
   haven't given it; never let a recommendation push account ACoS over it.
   See `references/budget-and-acos.md`.
2. **Read before you change.** Pull the Campaign report and the Search Term report (last
   14–30 days) before touching anything. Never optimize from the dashboard summary alone.
3. **Back up first.** Before bulk edits (bids, budgets, prices, negatives) export or write down
   the current values so every change can be reverted.
4. **Confirm with the user before applying** any change in the live account. Show a table:
   campaign → current → proposed → why.
5. **Only sell what you sell.** Negatives come from the user's real catalog boundaries
   (e.g. "we sell memory foam, not office chairs"). Ask for those boundaries once.
6. **Arabic and English are two different keyword universes** on .eg/.sa/.ae. Treat each
   term separately; check that English Exact targets actually catch the Arabic queries.
   See `references/arabic-keywords.md`.

## Workflows

### A. Account audit (start here for a new account)
1. Get Campaign report + Search Term report + Business report (sales, sessions).
2. Map structure: which campaigns are Auto, Manual Broad/Phrase/Exact, SB, SD.
   A common finding in MENA accounts: **everything is Auto, nothing is Exact.**
3. Compute per campaign: spend, sales, ACoS, ROAS, CPC, CVR. Flag:
   - ACoS > target → cut budget / bids or add negatives
   - ACoS well under target and budget-capped → scale
4. Run `scripts/search_terms.py` on the Search Term report → harvest / negate / watch lists.
5. Deliver: findings table + prioritized action list (biggest money first).

### B. Search-term harvesting → Exact campaigns
Follow `references/search-term-harvesting.md`. Summary:
- Harvest converting terms into a **Manual Exact** campaign per product family.
- Add the same terms as **Negative Exact** in the source Auto/Broad ad group so campaigns
  don't compete with each other.
- Negate terms with clicks ≥ threshold and zero orders, and anything outside the catalog.

### C. Budget reallocation (weekly, and before deal days)
Run `scripts/budget_reallocator.py` on the campaign report. Move money from campaigns
above target ACoS to those comfortably below it. Expect ACoS to rise during deals because
prices drop — keep headroom (aim ~1.5–2 pts under the cap going in).
Check placements: a high Top-of-Search multiplier with a tiny Top-of-Search impression share
means the **base bid** is too low — raising the multiplier further won't fix it.

### D. Deal-day pricing (White Friday, Prime Day, Ramadan, etc.)
Follow `references/deals-and-pricing.md`. Key point: **an ASIN can carry several SKUs.**
Price every FBA SKU on that ASIN, or the cheapest SKU wins the Buy Box and the deal gets
suppressed. Use `scripts/deal_price.py`.

### E. Lost / suppressed Buy Box
Check Seller Central → Pricing Health first. The usual culprit is not the competitor
marketplace you suspect — it is often **your own website** running a sitewide discount
below the Amazon price. Fix the price parity honestly (see references). Never raise a
"was" price artificially to fake a discount.

### F. Weekly review
Use `references/weekly-checklist.md`.

## Output style
- Lead with the money: what is wasted, what can scale, expected ACoS after the change.
- Tables over prose. Currency in the marketplace's currency (EGP / SAR / AED).
- Reply in the user's language; Egyptian Arabic users expect Egyptian Arabic.
