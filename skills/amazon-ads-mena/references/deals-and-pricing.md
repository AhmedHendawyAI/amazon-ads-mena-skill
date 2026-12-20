# Deals & pricing

## Deal price formula (Egypt-tested default)
```
deal_price = max_price × (1 − 11%) − 2 EGP
```
Both the discount (11%) and the offset (2) are parameters. Set `max_price` and the
minimum price on **every** SKU of the ASIN.

## One ASIN, many SKUs
An ASIN often has several SKUs (old listing, FBA + merchant, relabels). If you only reprice
the SKU in your sheet, another SKU on the same ASIN may sit at a lower price, win the Buy
Box, and get the deal suppressed. Rules:
- Only **FBA** SKUs matter for deals. Merchant-fulfilled SKUs with zero stock can be ignored.
- Apply the same max / min to every active FBA SKU of the ASIN.
- `scripts/deal_price.py` takes an all-SKUs inventory export and outputs one row per SKU.

## Buy Box suppression from price parity
Amazon compares your price to prices elsewhere — **including your own website**.
Checklist:
1. Seller Central → Pricing → Pricing Health: read which offer is flagged and why.
2. Check your own site for sitewide discounts / coupons below the Amazon price.
3. Back up all sale prices before changing them.
4. Honest fixes: remove the undercut, match the discount on both channels for the same
   dates, or move value into free shipping instead of a lower price.
5. **Never** raise the regular price right before a sale to fake a bigger discount —
   it breaks consumer-protection law (e.g. Egypt's) and Google Shopping policy.
