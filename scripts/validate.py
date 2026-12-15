"""Reproduce the public CSV reconciliation and comparable-period metrics."""
import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'data' / 'inco-table-water.csv'
with path.open(encoding='utf-8', newline='') as handle:
    rows = list(csv.DictReader(handle))
assert len(rows) == 13673
assert len({r['transaction_id'] for r in rows}) == len(rows)
counts = Counter(); totals = Counter(); months = defaultdict(Counter)
channels = defaultdict(Counter); categories = defaultdict(Counter)
for r in rows:
    typ = r['transaction_type']; d = date.fromisoformat(r['date']); a = int(r['amount'])
    assert date(2021, 1, 1) <= d <= date(2026, 11, 30)
    assert a > 0 and r['payment_method'] in {'Cash','Transfer','POS'}
    assert typ in {'Income','Expenditure'}
    counts[typ] += 1; totals[typ] += a; m = months[r['date'][:7]]; m[typ] += a
    if typ == 'Income':
        assert r['transaction_id'].startswith('INC-') and not r['expense_category']
        q,p,g,discount,bags = map(int,(r['quantity'],r['unit_price'],r['gross_sales'],r['discount_amount'],r['bag_equivalent']))
        assert q>0 and p>0 and 0<=discount<=g and q*p==g and g-discount==a
        assert r['sales_type'] in {'Set','Bag'} and bags==q*(11 if r['sales_type']=='Set' else 1)
        assert r['unit_type']==('Set (11 bags)' if r['sales_type']=='Set' else 'Bag')
        assert all(not r[k] for k in ('expense_category','expense_subcategory','expense_type','description','recorded_by','notes'))
        totals['gross']+=g;totals['discount']+=discount; totals['bags']+=bags;m['bags']+=bags
        channels[r['sales_channel']]['revenue']+=a;channels[r['sales_channel']]['bags']+=bags
    else:
        assert r['transaction_id'].startswith('EXP-') and r['expense_category']
        assert all(not r[k] for k in ('sales_channel','sales_type','quantity','unit_type','unit_price','gross_sales','discount_amount','bag_equivalent','remarks'))
        if d.month<=11 and d.year in (2025,2026):categories[r['expense_category']][d.year]+=a
assert counts=={'Income':11641,'Expenditure':2032}
assert len(months)==71
assert totals=={'Income':264730975,'Expenditure':190000900,'gross':266695095,'discount':1964120,'bags':1266434}
profit=totals['Income']-totals['Expenditure']
print(f'PASS: {len(rows):,} transactions, {len(months)} months, unique IDs, reconciled amounts and units.')
print(f'Full period: revenue NGN {totals["Income"]:,}, expenses NGN {totals["Expenditure"]:,}, profit NGN {profit:,}, margin {profit/totals["Income"]:.2%}.')
periods={}
for year in (2025,2026):
    t=Counter()
    for k,v in months.items():
        if k.startswith(str(year)) and k[5:]!='12':t.update(v)
    t['profit']=t['Income']-t['Expenditure'];periods[year]=t
    print(f'Jan-Nov {year}: revenue {t["Income"]:,}; expenses {t["Expenditure"]:,}; profit {t["profit"]:,}; margin {t["profit"]/t["Income"]:.2%}; bags {t["bags"]:,}.')
for k in ('Income','Expenditure','profit','bags'):
    print(f'{k} growth: {periods[2026][k]/periods[2025][k]-1:.2%}')
print('Expense increases:')
for k,v in sorted(categories.items(),key=lambda x:x[1][2026]-x[1][2025],reverse=True):print(f'  {k}: {v[2026]-v[2025]:,}')
print('Channel revenue / bags:')
for k,v in sorted(channels.items(),key=lambda x:-x[1]['revenue']): print(f'  {k}: {v["revenue"]:,} / {v["bags"]:,}')
