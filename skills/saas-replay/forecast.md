# Market ceiling and founder revenue

## Size the buyer pool

Use one currency and one paying unit throughout. Cite dated counts from official statistics, registries, marketplaces or industry bodies and link comparable prices. Align geography, company size, buying unit and year. Give ranges for uncertain filters and show multiplication.

- TAM = all relevant buying accounts × plausible annual spend per account.
- SAM = accounts eligible after geography, integration, language and budget filters × annual price. This is a theoretical annual ceiling for the chosen offer at full penetration.
- Show distinct qualified accounts reachable over 12 months, month-12 active accounts / eligible accounts and month-12 MRR × 12 as the obtainable annual run rate. Explain the limit imposed by support capacity. Keep first-year cumulative sales separate.
- If counts are missing, give a sourced lower bound or formula and mark the ceiling unknown. Use an explicit hypothetical pool for scenario arithmetic if necessary. Never convert a competitor’s revenue into market size or assume a fixed market share.

## Forecast from today

Build downside, base and upside cases. Give a source or an explicit assumption and rationale for every driver. Use measured sales from a comparable audience first. With no data, include zero sales in downside and label other cases illustrative. Avoid presenting a range as a guarantee or statistical confidence interval.

1. For each channel estimate monthly **new unique qualified accounts actually reached**. Example, 2,000 unique viewers × 10% buyer fit × 50% previously unreached = 100 accounts if each represents a separate company. Deduplicate across months and channels. Cap warm introductions by actual relationships and outbound by available hours. Deplete launch audiences. Require evidence for ongoing replenishment.
2. Multiply successive conditional rates from qualified reach through reply, demo and paid conversion. Use different rates for warm and cold. For example 20% reply × 50% demo × 20% close = 2% paid. Include build time, free trials and buying delays. Start from today, with zeros before outreach begins. Set lag to whole months until first payment for each cohort, splitting channels for different delays. Do not count prelaunch signups as payments.
3. Start at zero incremental customers. Each month add delayed wins to previous active × (1 − monthly churn), capped by active support capacity. Excess wins are lost. Multiply active by monthly price after discounts for exit MRR. Keep fractional expectations until display. Flag when fewer than one expected sale makes zero a common practical outcome.
4. Assume each active account pays once per monthly period including its first. Sum the 12 monthly billings for first-year subscription sales. This simplified model ignores proration, taxes, refunds and annual prepayments. For annual contracts separately model actual cash timing and normalize MRR. For usage or one-off sales adapt the arithmetic manually and separate nonrecurring sales. Estimate delivery and acquisition costs separately. Never label sales as take-home income.

## Calculator

Save private working JSON with top-level keys downside, base and upside. Use this fictional single case as a format example. Run `python3 scripts/forecast.py cases.json` from the skill directory with the actual input path. Only Python 3 standard library is needed. Without execution use the steps above.

```json
{"base":{"price":50,"market":1000,"capacity":30,"churn":0.05,"channels":[
  {"reach":[100,0,0,0,0,0,0,0,0,0,0,0],"conversion":0.02,"lag":0},
  {"reach":[0,50,50,50,50,50,50,50,50,50,50,50],"conversion":0.02,"lag":1}
]}}
```

Market and capacity are account counts. Rates are decimals. The example yields two expected customers and $100 in month one. Month two has $95 MRR because the second channel starts paying in month three.

| Case | Day 30 paid accounts | Day 30 MRR | First 30 days sales | Month 12 paid accounts | Month 12 MRR | First year sales |
|---|---:|---:|---:|---:|---:|---:|
| Downside / base / upside | | | | | | |

Show a worked base-case channel and recalculate without the most uncertain channel. To estimate time to ten active customers, find the first monthly row with active ≥ 10 or say it is beyond the modeled year. Check that MRR ≤ min(capacity, eligible accounts) × price. If the goal is monthly recurring revenue, round goal / price up to whole customers and compare with capacity and attainable wins.
