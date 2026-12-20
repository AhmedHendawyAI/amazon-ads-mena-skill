<div align="center">

<img src="assets/social-preview.png" alt="Amazon Ads MENA - Claude Skill" width="100%">

# 🛒 Amazon Ads MENA — Claude Skill

**Turn Claude into an Amazon PPC manager for amazon.eg · amazon.sa · amazon.ae**

Built from a real Egyptian FBA brand's account — not from a blog post.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Claude Skill](https://img.shields.io/badge/Claude-Skill-d97757)
![Markets](https://img.shields.io/badge/markets-EG%20%7C%20SA%20%7C%20AE-blue)
![Arabic + English](https://img.shields.io/badge/keywords-Arabic%20%2B%20English-orange)

[العربية](README.ar.md) · [Install](#-install) · [What it does](#-what-it-does) · [Scripts](#-scripts)

</div>

---

Most Amazon PPC advice is written for amazon.com. MENA marketplaces behave differently:
shoppers search in **Arabic, English and Franco**, most small sellers run **Auto-only**
campaigns, and deals get suppressed because of a **sibling SKU** or **your own website's**
discount. This skill packs the playbook that fixed those problems in a live account.

## ⚡ What it does

| Ask Claude… | It will… |
|---|---|
| "Audit my Amazon ads" + your reports | Map structure, ACoS/ROAS per campaign, find the money leaks first |
| "Clean my search terms" | Split terms into **Harvest → Exact**, **Negate (waste)**, **Negate (off-catalog)**, **Watch** — in Arabic and English |
| "Prepare my budgets for White Friday" | Move budget from campaigns over your ACoS cap to the efficient ones, keep deal-day headroom |
| "Price my deal for all ASINs" | Price **every FBA SKU on each ASIN**, so no sibling SKU steals the Buy Box |
| "Why did I lose the Buy Box?" | Walk Pricing Health → price parity → honest fixes (no fake "was" prices) |
| "Weekly review" | Run the 8-step checklist and log every change |

### The rules it follows
- 🎯 **One hard cap:** target ACoS (default **9%**). Nothing it recommends breaks it.
- 🧱 **Structure before bids:** Auto discovers → Exact converts → negatives stop the cannibalization.
- 💾 **Backup before every bulk change**, and it asks before touching your live account.
- 🔤 **Arabic ≠ English:** `car backrest` and `مسند ظهر للسيارة` are two keywords. Negatives go in both languages.
- 📍 **Placement truth:** +85% Top-of-Search with 2% share means your **base bid** is low — a bigger multiplier won't fix it.

## 📦 Install

**Claude Code (plugin marketplace)**
```
/plugin marketplace add AhmedHendawyAI/amazon-ads-mena-skill
/plugin install amazon-ads-mena@amazon-ads-mena
```

**Claude Code (manual)**
```bash
git clone https://github.com/AhmedHendawyAI/amazon-ads-mena-skill
cp -r amazon-ads-mena-skill/skills/amazon-ads-mena ~/.claude/skills/
```

**Claude.ai / Claude desktop app** — download the repo as ZIP, zip the
`skills/amazon-ads-mena` folder, and upload it under *Settings → Capabilities → Skills*.

Then just talk: *"Here's my search term report, target ACoS 9%, we don't sell office chairs."*

## 🧰 Scripts

Plain Python 3, no dependencies (add `openpyxl` for .xlsx). Works with Amazon's raw exports.

```bash
cd skills/amazon-ads-mena/scripts

# 1) Search terms → harvest / negate / watch
python search_terms.py ../../../examples/search_terms_sample.csv \
  --target-acos 9 --off-catalog "office chair,كرسي مكتب"

# 2) Budget plan vs ACoS cap (deal mode keeps 2 pts of headroom)
python budget_reallocator.py ../../../examples/campaigns_sample.csv --deal-mode

# 3) Deal prices for every FBA SKU on each ASIN
python deal_price.py ../../../examples/prices_sample.csv ../../../examples/inventory_sample.csv \
  --discount 11 --offset 2
```

Sample output (search terms):
```
Terms: 10 | spend 1,715.00
  NEGATE_WASTE         2
  NEGATE_OFF_CATALOG   2
  HARVEST_EXACT        3
  HARVEST_ASIN         1
  WATCH                2
Spend on terms to negate: 293.00 (17.1% of spend)
```

## 🗂 Structure
```
skills/amazon-ads-mena/
├── SKILL.md                     # workflows Claude follows
├── references/
│   ├── budget-and-acos.md       # ACoS bands, deal-day headroom, placements
│   ├── search-term-harvesting.md
│   ├── deals-and-pricing.md     # multi-SKU ASINs, Buy Box & price parity
│   ├── arabic-keywords.md
│   └── weekly-checklist.md
└── scripts/                     # search_terms.py · budget_reallocator.py · deal_price.py
```

## 🤝 Contributing
Sellers on amazon.sa / .ae / .com.tr / .com.be: open an issue with what works in your market
(thresholds, seasonal events, keyword quirks). PRs welcome.

## 👤 Author
**Ahmed Adly Hendawy** — freelancer: e-commerce, Amazon & Meta/Google ads, web & apps.
[LinkedIn](https://www.linkedin.com/in/ahmed-adly-hendawy/) · [GitHub](https://github.com/AhmedHendawyAI)

If this saved you money, ⭐ the repo — it helps other MENA sellers find it.

<sub>Not affiliated with Amazon. Numbers are defaults — tune them to your margins.</sub>
