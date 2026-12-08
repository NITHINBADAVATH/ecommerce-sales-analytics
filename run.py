from src.generate_data import generate, ROOT
from src.pipeline import run
from src.visualize import dashboard

if __name__=='__main__':
    (ROOT/'data').mkdir(exist_ok=True)
    generate().to_csv(ROOT/'data'/'raw_orders.csv',index=False)
    run(ROOT)
    dashboard(ROOT)
    print('Done. See outputs/dashboard.png and SQL report CSVs.')
