"""ETL: extract CSV, validate and transform, load SQLite, export KPI reports."""
from pathlib import Path
import json
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ['order_id','order_date','customer_id','region','category','quantity','unit_price','discount_pct','status']


def clean_orders(raw):
    missing = set(REQUIRED) - set(raw.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')
    df = raw[REQUIRED].copy()
    for col in ['order_id','customer_id','region','category','status']:
        df[col] = df[col].astype('string').str.strip()
    duplicate = df.duplicated(subset=['order_id'],keep='first') & df['order_id'].notna() & df['order_id'].ne('')
    duplicate_rows = df[duplicate].assign(rejection_reason='duplicate_order_id')
    df = df[~duplicate].copy()
    df['order_date'] = pd.to_datetime(df['order_date'],format='%Y-%m-%d',errors='coerce')
    for col in ['quantity','unit_price','discount_pct']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    invalid = (df[REQUIRED].isna().any(axis=1) | (df[['order_id','customer_id','region','category']]=='').any(axis=1) |
               (df['quantity']<=0) | (df['quantity']%1!=0) | (df['unit_price']<=0) |
               ~df['discount_pct'].between(0,100) | ~df['status'].isin(['Delivered','Cancelled','Returned']))
    rejected = pd.concat([duplicate_rows,df[invalid].assign(rejection_reason='invalid_or_missing_field')],ignore_index=True)
    clean = df[~invalid].copy()
    clean['quantity'] = clean['quantity'].astype(int)
    clean['order_date'] = clean['order_date'].dt.strftime('%Y-%m-%d')
    clean['gross_value'] = (clean['quantity']*clean['unit_price']).round(2)
    clean['net_value'] = (clean['gross_value']*(1-clean['discount_pct']/100)).round(2)
    clean['revenue'] = clean['net_value'].where(clean['status'].eq('Delivered'),0)
    report = {'raw_rows':len(raw),'duplicate_rows':len(duplicate_rows),'invalid_rows':int(invalid.sum()),'clean_rows':len(clean),'rejected_rows':len(rejected)}
    assert report['raw_rows']==report['clean_rows']+report['rejected_rows']
    return clean, rejected, report


def run(root=ROOT):
    data, out = root/'data',root/'outputs'
    out.mkdir(exist_ok=True)
    clean,rejected,report = clean_orders(pd.read_csv(data/'raw_orders.csv'))
    clean.to_csv(data/'clean_orders.csv',index=False)
    rejected.to_csv(out/'rejected_orders.csv',index=False)
    with sqlite3.connect(out/'sales.db') as conn:
        clean.to_sql('orders',conn,if_exists='replace',index=False)
        conn.execute('CREATE UNIQUE INDEX IF NOT EXISTS idx_order_id ON orders(order_id)')
        for path in sorted((root/'sql').glob('*.sql')):
            pd.read_sql_query(path.read_text(),conn).to_csv(out/f'{path.stem}.csv',index=False)
    (out/'data_quality.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    return report

if __name__ == '__main__':
    run()
