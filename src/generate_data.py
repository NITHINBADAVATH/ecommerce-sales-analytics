"""Generate reproducible synthetic order-level data; no real customer information."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def generate(n=12000, seed=42):
    rng = np.random.default_rng(seed)
    categories = ['Electronics', 'Home & Kitchen', 'Fashion', 'Books', 'Sports']
    category = rng.choice(categories, n, p=[.25,.22,.25,.13,.15])
    bases = np.array([3500,1200,850,400,1500])
    prices = np.round(bases[[categories.index(c) for c in category]] * rng.uniform(.5,1.5,n),2)
    orders = pd.DataFrame({
        'order_id': [f'ORD-{i:06d}' for i in range(1,n+1)],
        'order_date': (pd.Timestamp('2025-01-01') + pd.to_timedelta(rng.integers(0,365,n),unit='D')).strftime('%Y-%m-%d'),
        'customer_id': [f'CUST-{i:05d}' for i in rng.integers(1,2501,n)],
        'region': rng.choice(['North','South','East','West','Central'],n),
        'category': category,
        'quantity': rng.integers(1,6,n),
        'unit_price': prices,
        'discount_pct': rng.choice([0,5,10,15,20],n),
        'status': rng.choice(['Delivered','Cancelled','Returned'],n,p=[.86,.09,.05])
    })
    # Inject distinct invalid records to demonstrate data quality controls.
    idx = rng.choice(n, size=90, replace=False)
    orders.loc[idx[:30],'unit_price'] = np.nan
    orders.loc[idx[30:60],'quantity'] = -1
    orders.loc[idx[60:],'order_date'] = 'invalid-date'
    orders = pd.concat([orders, orders.sample(60, random_state=seed)],ignore_index=True)
    return orders.sample(frac=1,random_state=seed).reset_index(drop=True)

if __name__ == '__main__':
    path = ROOT / 'data' / 'raw_orders.csv'
    path.parent.mkdir(exist_ok=True)
    generate().to_csv(path,index=False)
    print(f'Generated {path}')
