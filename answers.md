# Findings and recommendations

## 1. Growth is real in the simulation, but margin is under pressure

| Metric | Jan–Nov 2025 | Jan–Nov 2026 | Change |
|---|---:|---:|---:|
| Net revenue | ₦61,589,620 | ₦84,484,425 | +37.2% |
| Operating expenses | ₦45,929,600 | ₦66,636,100 | +45.1% |
| Operating profit | ₦15,660,020 | ₦17,848,325 | +14.0% |
| Operating margin | 25.43% | 21.13% | −4.30 percentage points |
| Equivalent bags sold | 248,334 | 290,068 | +16.8% |
| Net revenue per bag | ₦248.01 | ₦291.26 | +17.4% |
| Operating cost per bag sold | ₦184.95 | ₦229.73 | +24.2% |

Revenue growth reflects both greater volume and higher realized revenue per bag, which combines pricing, discounts and channel mix. The increase in operating cost per bag outpaced the increase in revenue per bag. The business earns more in total, but its margin is narrowing.

![Comparable revenue, operating expenses and profit](figures/revenue-cost-profit.png)

## 2. Look at the months where revenue growth did not protect margins

Seven 2026 months had higher revenue and lower margin than their 2025 counterparts: January, February, March, July, September, October and November.

| Month | Net revenue 2025 | Net revenue 2026 | Margin 2025 | Margin 2026 |
|---|---:|---:|---:|---:|
| March | ₦4,202,105 | ₦5,205,645 | 20.57% | 2.57% |
| October | ₦5,742,890 | ₦6,800,100 | 29.26% | 9.77% |

In March, operating expenses increased from ₦3,337,700 to ₦5,071,800. Production materials (+₦591,900) and maintenance (+₦458,800) were the largest category increases. In October, maintenance alone rose by ₦946,400, while materials increased by ₦409,000 and distribution by ₦357,600. October volume fell from 22,889 to 22,226 bags despite higher revenue. These are associations in simulated records, not evidence that one cost category caused lower demand.

April 2021 was a loss-making month: ₦426,400 revenue, ₦458,300 expenses, a modeled loss of ₦31,900 (−7.48% margin). It is an example of why the margin trend needs to be monitored alongside sales.

## 3. The biggest increases in operating costs

| Category | Jan–Nov 2025 | Jan–Nov 2026 | Increase |
|---|---:|---:|---:|
| Production Materials | ₦18,098,400 | ₦26,445,200 | ₦8,346,800 |
| Distribution | ₦7,040,200 | ₦10,641,100 | ₦3,600,900 |
| Energy & Utilities | ₦7,699,700 | ₦11,163,400 | ₦3,463,700 |
| Personnel | ₦7,987,500 | ₦10,584,400 | ₦2,596,900 |
| Maintenance | ₦3,703,600 | ₦5,953,300 | ₦2,249,700 |
| Administration | ₦575,200 | ₦803,700 | ₦228,500 |
| Premises | ₦825,000 | ₦1,045,000 | ₦220,000 |
| **Total** | **₦45,929,600** | **₦66,636,100** | **₦20,706,500** |

The three largest categories explain ₦15,411,400 (74.4%) of the increase. Separate unit-price inflation, usage, production volume and route efficiency before attributing these increases to waste.

![Change in operating costs by category](figures/cost-drivers.png)

## 4. Revenue and volume by channel

| Channel | Net revenue | Equivalent bags |
|---|---:|---:|
| Truck Supply A | ₦58,460,930 | 318,681 |
| Truck Supply B | ₦52,500,310 | 247,038 |
| Truck Supply C | ₦46,483,920 | 182,765 |
| Depot | ₦45,673,030 | 262,821 |
| Truck Supply D | ₦31,162,330 | 123,024 |
| Factory | ₦15,761,340 | 69,474 |
| Cold H | ₦6,056,420 | 17,924 |
| Custom | ₦5,607,915 | 24,742 |
| Cold Room | ₦3,024,780 | 19,965 |

The four truck channels together generate 71.2% of net revenue. Depot is the second-largest channel by equivalent volume, despite only 421 transactions; median depot set orders contain 63 sets versus one set at the factory. The volume makes preferential bulk pricing plausible, but revenue alone cannot establish the profitability of that discount.

Across 2021–2025 (complete calendar years), November–February averaged 21,933 equivalent bags per month versus 13,443 for March–October, approximately 63% higher. This supports seasonal planning within the simulation. Cash represented 75.4% of income transactions overall, declining from 88.3% in 2021 to 65.9% in January–November 2026. Transfer and POS increased; those are transaction shares, not revenue shares.

## 5. Recommended actions

| Priority | Action | Track |
|---|---|---|
| 1 | Review packaging and energy consumption; compare supplier rates and actual production yield. | Material and energy cost per bag produced, scrap rate |
| 2 | Review delivery route efficiency, loads, downtime and repair frequency before adding trucks. | Cost per route, bags per trip, fleet availability |
| 3 | Reassess bulk and negotiated pricing against measurable incremental costs. Avoid blanket price increases without checking volume response. | Net revenue per bag, contribution margin after defensible allocation |
| 4 | Plan production, staffing and preventive maintenance ahead of the November–February peak. | Seasonal forecast, capacity, stockout rate |
| 5 | Track net revenue by payment method and reconcile bank/cash receipts. | Payment reconciliation exceptions, net receipts |

These are proposed investigations, not verified savings opportunities. A real owner would need production, inventory, route, supplier and customer records to quantify their impact.

## Metric controls

- Gross sales ₦266,695,095 less ₦1,964,120 discounts = ₦264,730,975 net revenue.
- Operating profit is net revenue less modeled operating expenditure, not a statutory net-profit measure.
- Margin is the ratio of total profit to total net revenue, never the mean of monthly or transaction margins.
- Cost per bag is operating expenses divided by equivalent bags sold; actual manufacturing unit cost is unavailable.
- Expenditure amounts are positive outflows. Revenue and expenses must be filtered by transaction type before aggregation.
