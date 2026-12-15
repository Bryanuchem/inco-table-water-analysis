# INCO Table Water | Sales are up. Is the business actually doing better?

An Excel and Power BI case study of a fictional Nigerian table water business, tracking revenue, operating costs and profitability from **January 2021 to November 2026** (71 months).

The purpose is to show how a small manufacturer can move beyond tracking sales and use everyday transaction records to understand business performance.

> **Data disclosure:** All transactions and operating-cost assumptions are simulated, not actual INCO financial statements. Prices, truck availability, seasonality and volume patterns were designed to reflect plausible business operations. Expenditure was calibrated to approximately ₦190 million. The findings demonstrate an analytical workflow rather than verified conditions at a real business.

![Business performance dashboard, all reporting periods](screenshots/performance-overview.png)

## Results at a glance

| Metric | Jan 2021–Nov 2026 |
|---|---:|
| Net revenue | ₦264,730,975 |
| Operating expenditure | ₦190,000,900 |
| Modeled operating profit | ₦74,730,075 |
| Operating margin | 28.23% |
| Equivalent bags sold | 1,266,434 |
| Transactions | 13,673 |

![Comparable annual revenue, expense and profit trends](figures/revenue-cost-profit.png)

**The central finding:** Between January–November 2025 and January–November 2026, revenue grew by 37.2%, while operating expenditure grew by 45.1%. Profit still grew by 14.0%, but margin fell from 25.43% to 21.13%. The business generated more profit in absolute terms, while retaining less of every naira of revenue.

Production materials, distribution and energy together accounted for approximately 74.4% of the increase in costs. These are the first areas the owner should investigate.

## Business questions

- Are revenue, expenditure and profit rising together?
- Which months show revenue growth alongside declining margins?
- Which categories explain increases in expenditure?
- Which sales channels contribute the most revenue and volume?
- What should the owner investigate or change?

See [questions.md](questions.md) and [answers.md](answers.md) for the evidence and recommendations.

## Approach

1. Model historical effective-date pricing, temporary price decreases, negotiated orders, 11-bag sets, phased truck commissioning and downtime.
2. Simulate clean transaction-level sales with dry/rainy-season demand, festive peaks, school-calendar variation and evolving cash, transfer and POS use. Model operating expenses using sales volume as a proxy for production, fleet activity and recurring overhead.
3. Validate transaction IDs, price periods, truck volumes and availability, discounts, gross-to-net arithmetic and source totals. Retain identical-looking purchases with distinct transaction IDs rather than treating them as confirmed duplicates.
4. Build Power BI revenue, expenditure and performance pages with shared reporting dates for profitability, adaptive daily/weekly/monthly/quarterly revenue and expenditure trends, monthly or quarterly margin trends and ratio-of-totals measures.
5. Consolidate the approved income and expense ledgers into one CSV and reproduce the financial results independently.

## Report pages

| Page | Analysis |
|---|---|
| Business performance | Revenue, costs, profit, margin, cost per bag, cost drivers and lowest-margin months |
| Income | Sales trends, channel mix, sales type, payment behavior and high-value sales groups |
| Expenditure | Operating costs, expense categories, payment methods and cost trends |

### Business performance | 2026 (January–November)

![Business performance dashboard, 2026](screenshots/performance-2026.png)

The monthly view highlights the variability in profitability during 2026 and identifies low-margin months for investigation.

### Revenue | 2026 (January–November)

![Revenue overview dashboard, 2026](screenshots/revenue-2026.png)

### Expenditure | full reporting period

![Expenditure overview dashboard, all reporting periods](screenshots/expenditure-overview.png)

See [all seven Power BI dashboard captures](screenshots/README.md) for additional views and filter selections. The charts in `figures/` are independently generated analytical figures; the PNGs in `screenshots/` are genuine report captures supplied after reviewing the final Power BI project.

## Dataset and reproduction

- [Consolidated CSV](data/inco-table-water.csv): 11,641 income rows and 2,032 expenditure rows, one row per transaction; currency is NGN.
- [Data dictionary](data-dictionary.md): field definitions, blank handling and modeling limitations.
- [Validation script](scripts/validate.py): standard-library Python; no packages required. From the repository root run `python scripts/validate.py`.

In Power BI, import the CSV as UTF-8, set `date` to Date, monetary and quantity fields to numeric, and create a common date dimension related to `date`. Use the transaction type to distinguish revenue from expenses; never sum `amount` across both types as revenue. For a new model, example measures (assuming a table named `Transactions`):

```dax
Net Revenue = CALCULATE(SUM(Transactions[amount]), Transactions[transaction_type] = "Income")
Operating Expenses = CALCULATE(SUM(Transactions[amount]), Transactions[transaction_type] = "Expenditure")
Operating Profit = [Net Revenue] - [Operating Expenses]
Operating Margin = DIVIDE([Operating Profit], [Net Revenue])
Bags Sold = CALCULATE(SUM(Transactions[bag_equivalent]), Transactions[transaction_type] = "Income")
Operating Cost per Bag = DIVIDE([Operating Expenses], [Bags Sold])
```

Format margin as a percentage. Compare equal periods when 2026 is involved; December 2026 is outside the dataset. The private Excel workbooks, pricing reference and PBIX/PBIP project are not distributed in this repository.

## Limitations

The ledger is a synthetic cash-out expense model, not an audited accrual income statement. Capital expenditure, tax, finance charges, depreciation and inventory movements are not modeled. Operating profit is therefore a modeled measure before those items. Cost per bag uses bags sold, not actual production volume; no channel-level profit is claimed because shared costs have not been allocated. The data is deliberately clean and is not intended to demonstrate extensive raw-data cleaning.
