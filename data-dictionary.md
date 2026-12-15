# Data dictionary

**File:** `data/inco-table-water.csv`  
**Grain:** one fictional transaction per row. **Period:** 2021-01-01 to 2026-11-30 inclusive. **Currency:** Nigerian naira (NGN). **Encoding:** UTF-8. Dates use ISO 8601 (`YYYY-MM-DD`).

| Column | Type | Applicability | Meaning |
|---|---|---|---|
| transaction_id | Text | Both | Unique ID; `INC-` or `EXP-` prefix |
| date | Date | Both | Transaction date |
| transaction_type | Text | Both | `Income` or `Expenditure` |
| amount | Integer | Both | Net sales for income; positive cash-out amount for expenditure |
| payment_method | Text | Both | Cash, Transfer, POS |
| sales_channel | Text | Income | Factory, Truck Supply A–D, Depot, Cold Room, Cold H, Custom |
| sales_type | Text | Income | Set or Bag |
| quantity | Integer | Income | Number of units sold |
| unit_type | Text | Income | Bag or Set (11 bags) |
| unit_price | Integer | Income | Selling price per unit before transaction discount |
| gross_sales | Integer | Income | Quantity × unit price |
| discount_amount | Integer | Income | Additional discount subtracted from gross sales |
| bag_equivalent | Integer | Income | Quantity × 11 for sets; quantity for bags |
| remarks | Text | Income | Generic simulated sale description |
| expense_category | Text | Expenditure | Production Materials, Personnel, Energy & Utilities, Distribution, Maintenance, Premises, Administration |
| expense_subcategory | Text | Expenditure | More specific operating expense classification |
| expense_type | Text | Expenditure | Production or Overhead, as classified in the fictional source ledger |
| description | Text | Expenditure | Generic expense description |
| recorded_by | Text | Expenditure | Generic recording role (Accounts), not an individual |
| notes | Text | Expenditure | Simulation assumptions or context |

## Blank and aggregation rules

Sales-specific fields are blank for expenditure; expense-specific fields are blank for income. These are structurally inapplicable values, not missing records or zero amounts. `discount_amount=0` denotes an income sale with no additional discount. Month is derived from `date` rather than duplicated from the original source. The consolidation preserves all other source fields under snake_case names, without changing transaction values. Amounts remain positive; to compute modeled operating profit, subtract expenditure from income.

## Data quality and simulation design

- 11,641 income and 2,032 expenditure transactions. Transaction IDs are unique.
- Identical-looking same-day sales are permitted: 751 income rows were flagged by an earlier attribute-matching audit but retained because distinct purchases can share date, quantity, price and payment method. No timestamps or customer identifiers are modeled. Distinct IDs identify fictional transactions, not proof of independent real-world events.
- Fixed-price income was audited against a private effective-date price list, including temporary price dips and recoveries. Custom negotiated prices were documented within normal 90–115% and exceptional 85–130% of the factory reference price, with temporary pricing considerations. These are simulation rules, not observed commercial policies.
- Four trucks are introduced over time, with simulated periods out of commission; active selling days carry 8–40 sets per truck. Depot orders are modeled as high-volume purchases. All sets are 11 bags.
- Fifteen days without sales were designated simulated closures; no real closure causes are asserted.
- Revenue seasonality and payment mix were generated deliberately. Expenditure follows assumed material, energy, fleet, payroll and overhead patterns and was calibrated to approximately ₦190m. Sales volume proxies for production; no actual inventory or production quantity is recorded.
- The original gross-based cash summary would overstate net cash revenue by ₦1,421,295; use net `amount` for payment revenue.
- No deliberately corrupted records are included. This is the clean analytical dataset, not a raw ledger.
- No capital acquisitions, depreciation, tax or financing costs are modeled. Cost allocation by channel is unavailable; modeled operating profit is business-level only.

Internal source workbooks, pricing schedule, truck availability history and report files remain private. The public CSV permits arithmetic and aggregate checks; independent reproduction of the original effective-date pricing and fleet-availability audit requires those internal references.
