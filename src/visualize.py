"""Export a static KPI dashboard from generated SQL reports."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

ROOT=Path(__file__).resolve().parents[1]

def dashboard(root=ROOT):
    out=root/'outputs'
    k=pd.read_csv(out/'kpis.csv').iloc[0]
    m=pd.read_csv(out/'monthly_sales.csv')
    c=pd.read_csv(out/'category_performance.csv').sort_values('revenue_inr')
    r=pd.read_csv(out/'region_performance.csv').sort_values('revenue_inr')
    fig=plt.figure(figsize=(13,9),facecolor='#f6f8fb')
    gs=fig.add_gridspec(3,2,height_ratios=[.55,1,1],hspace=.58,wspace=.36)
    fig.suptitle('E-commerce sales analytics | 2025',x=.09,y=.96,ha='left',fontsize=23,fontweight='bold',color='#172940')
    fig.text(.09,.918,'Synthetic portfolio dataset  •  Delivered-order revenue  •  INR',fontsize=11,color='#52657a')
    a=fig.add_subplot(gs[0,:]); a.axis('off')
    for x,label,value in [(0,'NET REVENUE',f'INR {k.revenue_inr/1e6:.2f}M'),(.26,'ORDERS',f'{int(k.total_orders):,}'),(.52,'AVG ORDER VALUE',f'INR {k.average_delivered_order_value:,.0f}'),(.78,'RETURN RATE',f'{k.return_rate_pct:.2f}%')]:
        a.text(x,.70,label,fontsize=10,color='#52657a',transform=a.transAxes)
        a.text(x,.28,value,fontsize=22,fontweight='bold',color='#172940',transform=a.transAxes)
    fmt=FuncFormatter(lambda v,p:f'{v/1e6:.1f}M')
    a=fig.add_subplot(gs[1,:]); a.plot(m.month.str[-2:],m.revenue_inr,marker='o',color='#176b87',linewidth=2.5); a.yaxis.set_major_formatter(fmt); a.set_title('Monthly delivered revenue (INR)',loc='left',fontweight='bold'); a.set_xlabel('Month'); a.grid(axis='y',alpha=.2)
    a=fig.add_subplot(gs[2,0]); a.barh(c.category,c.revenue_inr,color='#176b87'); a.xaxis.set_major_formatter(fmt); a.set_title('Revenue by category',loc='left',fontweight='bold'); a.grid(axis='x',alpha=.2)
    a=fig.add_subplot(gs[2,1]); a.barh(r.region,r.revenue_inr,color='#6e9c99'); a.xaxis.set_major_formatter(fmt); a.set_title('Revenue by region',loc='left',fontweight='bold'); a.grid(axis='x',alpha=.2)
    for a in fig.axes[1:]:
        a.spines[['top','right']].set_visible(False); a.set_facecolor('#f6f8fb'); a.set_axisbelow(True)
    fig.subplots_adjust(left=.13,right=.95,top=.88,bottom=.08)
    fig.savefig(out/'dashboard.png',dpi=150,bbox_inches='tight'); plt.close(fig)

if __name__=='__main__': dashboard()
