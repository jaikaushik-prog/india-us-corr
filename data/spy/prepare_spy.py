"""Rebuild SPY's N-PORT and combined flows, quarterly flows, error CSVs and graph.

Requires Python 3 and Matplotlib. Reads the SEC filing extracts in
sources/sec-nport-extracted.csv and the included issuer-estimate CSV.
No downloads or other ETF files are needed; the Word report is provided.
"""
from pathlib import Path
from decimal import Decimal as D
import calendar,csv,math,statistics,json,argparse
from collections import defaultdict
from datetime import date
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

BASE=Path(__file__).resolve().parent
TICKER='SPY'
PARSER=argparse.ArgumentParser(description=__doc__)
PARSER.add_argument('--output',type=Path,default=BASE,help='Output directory (default: this ETF folder)')
ARGS=PARSER.parse_args()

def records(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def month_end(m):
    y,n=map(int,m.split('-'))
    return f'{y}-{n:02}-{calendar.monthrange(y,n)[1]:02}'

def dump(path,rows,fields):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

def money(x):return format(x.quantize(D('0.01')),'f')

def flow_csv(path,values,ticker):
    dump(path,[dict(date=d,market=ticker,net_flow=money(f),unit='USD') for d,f in sorted(values.items())],['date','market','net_flow','unit'])

def quarter(values):
    group=defaultdict(list)
    for d,x in values.items():
        y,m=map(int,d.split('-')[:2]);group[y,(m-1)//3+1].append((m,x))
    return {month_end(f'{y}-{3*q:02}'):sum(x for _,x in rows)
            for (y,q),rows in sorted(group.items())
            if sorted(m for m,_ in rows)==list(range(3*q-2,3*q+1))}

def errors(ref,est,path):
    pairs=[(d,ref[d],est[d]) for d in sorted(ref.keys()&est.keys())]
    rows=[]
    for d,x,y in pairs:
        e=y-x
        rows.append(dict(date=d,nport_flow=money(x),issuer_flow=money(y),signed_error=money(e),absolute_error=money(abs(e)),percentage_error=format(100*e/abs(x),'.8f') if x else ''))
    dump(path,rows,['date','nport_flow','issuer_flow','signed_error','absolute_error','percentage_error'])
    return pairs

def metrics(pairs):
    n=len(pairs)
    e=[y-x for d,x,y in pairs]
    pct=[abs(D(100)*(y-x)/x) for d,x,y in pairs if x]
    zs=[(d,y) for d,x,y in pairs if not x]
    lim=[D('0.25'),D('0.5'),D(1),D(2),D(3),D(5),D(10),D(20)]
    return dict(n=n,nonzero=len(pct),zero=len(zs),zero_match=sum(y==0 for d,y in zs),
                sign_match=sum((x>0)-(x<0)==(y>0)-(y<0) for d,x,y in pairs),
                mae=float(sum(map(abs,e))/D(n)),rmse=math.sqrt(float(sum(x*x for x in e)/D(n))),
                nrmse=100*math.sqrt(float(sum(x*x for x in e)/sum(x*x for d,x,y in pairs))),
                median_ape=float(statistics.median(pct)),
                tolerance=[(str(t),sum(z<=t for z in pct),float(100*D(sum(z<=t for z in pct))/D(len(pct)))) for t in lim],
                worst_pct=sorted([(d,float(abs(100*(y-x)/x)),float(x),float(y)) for d,x,y in pairs if x],key=lambda x:x[1],reverse=True)[:3],
                worst_abs=sorted([(d,float(abs(y-x))) for d,x,y in pairs],key=lambda x:x[1],reverse=True)[:3])

def plot(root,ticker,monthly,m):
    dates=[date.fromisoformat(d) for d,x,y in monthly]
    perc=[float(100*(y-x)/abs(x)) if x else float('nan') for d,x,y in monthly]
    absusd=[float(abs(y-x)/D(1000000)) for d,x,y in monthly]
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#17263b','xtick.color':'#49566a','ytick.color':'#49566a'})
    fig,(ax,bx)=plt.subplots(2,1,figsize=(13,8),sharex=True,gridspec_kw={'height_ratios':[1.05,1]})
    fig.subplots_adjust(top=.855,bottom=.14,hspace=.25,left=.10,right=.97)
    fig.patch.set_facecolor('white')
    fig.text(.10,.95,f'{ticker} | Monthly issuer estimation error',fontsize=22,fontweight='bold',color='#17263b')
    fig.text(.10,.905,f'{m["n"]} matched months, July 2019 – September 2026 | N-PORT reference',fontsize=12,color='#546175')
    ax.axhspan(-5,5,color='#dceee8',alpha=.9,label='±5% tolerance')
    ax.axhline(0,color='#6f7b8a',linewidth=.8)
    ax.axhline(5,color='#528773',linestyle='--',lw=.9)
    ax.axhline(-5,color='#528773',linestyle='--',lw=.9)
    ax.plot(dates,perc,lw=1.1,color='#285b86',marker='o',markersize=3.2)
    # Stagger labels for adjacent outliers to avoid collision.
    offsets={'2020-04-30':(-5,-14),'2020-06-30':(5,7),'2020-07-31':(4,9),'2020-09-30':(4,-14),'2021-07-31':(8,9),'2022-02-28':(5,-13),'2023-01-31':(-4,8),'2023-04-30':(4,-14),'2024-10-31':(-4,-13),'2025-04-30':(5,-13)}
    for d,v in zip(dates,perc):
        if math.isfinite(v) and abs(v)>5:
            ax.scatter(d,v,s=30,color='#b04738',zorder=4)
            dx,dy=offsets.get(d.isoformat(),(5,7 if v>0 else -12))
            ax.annotate(f'{v:+.1f}%',(d,v),xytext=(dx,dy),ha='right' if dx<0 else 'left',textcoords='offset points',fontsize=9,color='#94382b')
    ax.set_ylim(min(-10,min(v for v in perc if math.isfinite(v))-25),max(10,max(v for v in perc if math.isfinite(v))+25))
    ax.set_xlim(date(2019,7,10),date(2026,10,20))
    ax.set_ylabel('Signed % error')
    ax.set_title('A. Percentage error (undefined at zero reference flow)',loc='left',fontweight='bold',fontsize=13,pad=10)
    ax.legend(loc='upper right',frameon=False,fontsize=10)
    ax.grid(axis='y',color='#e6eaee',lw=.6)
    bx.bar(dates,absusd,width=20,color='#597d9f')
    bx.set_title('B. Absolute monetary error',loc='left',fontweight='bold',fontsize=13,pad=10)
    bx.set_ylabel('USD millions')
    bx.set_ylim(bottom=0)
    bx.grid(axis='y',color='#e6eaee',lw=.6);bx.set_axisbelow(True)
    bx.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1,7]))
    bx.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    plt.setp(bx.get_xticklabels(),rotation=35,ha='right')
    fig.text(.10,.035,'All reference flows are nonzero. Historical comparisons are not prediction intervals.',fontsize=9,color='#546175')
    fig.savefig(root/'error/error_graph.jpg',dpi=240,pil_kwargs={'quality':95})
    plt.close(fig)

def read_monthly(path):
    rows=records(path)
    assert rows and list(rows[0])==['date','market','net_flow','unit']
    assert all(r['market']==TICKER and r['unit']=='USD' for r in rows)
    assert len({r['date'] for r in rows})==len(rows)
    assert all(r['date']==month_end(r['date'][:7]) for r in rows)
    return {r['date']:D(r['net_flow']) for r in rows}

def load_sec_source(path):
    raw=records(path)
    assert len(raw)==87 and len({r['date'] for r in raw})==87
    assert all(r['market']==TICKER and r['unit']=='USD' for r in raw)
    values={}
    for r in raw:
        d=r['date']
        assert d==month_end(d[:7])
        assert r['source_url'].startswith('https://www.sec.gov/Archives/edgar/data/')
        sale,red=D(r['sales_usd']),D(r['redemptions_usd'])
        assert sale>=0 and red>=0
        net=sale-red
        # Distribution reinvestment is a separate reported field, not added.
        assert net==D(r['net_flow_usd'])
        values[d]=net.quantize(D('0.01'))
    return values

def main():
    ticker=TICKER
    t=ticker.lower()
    nport=load_sec_source(BASE/'sources/sec-nport-extracted.csv')
    issuer=read_monthly(BASE/f'{t}-issuer.csv')
    root=ARGS.output.resolve()
    root.mkdir(parents=True,exist_ok=True)
    (root/'error').mkdir(exist_ok=True)
    (root/'quarterly').mkdir(exist_ok=True)
    def months_between(start,end):
        y,m=map(int,start.split('-')[:2])
        end_y,end_m=map(int,end.split('-')[:2])
        dates=set()
        while (y,m)<=(end_y,end_m):
            dates.add(month_end(f'{y}-{m:02}'))
            y,m=(y+1,1) if m==12 else (y,m+1)
        return dates
    assert set(nport)==months_between('2019-07','2026-09')
    assert set(issuer)==months_between('2015-01','2026-11')
    assert set(nport)<=set(issuer)
    best={**issuer,**nport}
    nq,iq,bq=map(quarter,(nport,issuer,best))
    assert (len(nq),len(iq),len(bq))==(29,47,47)
    for k,values,qvalues in [('nport',nport,nq),('issuer',issuer,iq),('best',best,bq)]:
        flow_csv(root/f'{t}-{k}.csv',values,ticker)
        flow_csv(root/'quarterly'/f'{t}-{k}-quarterly.csv',qvalues,ticker)
    monthly=errors(nport,issuer,root/'error/error_monthly.csv')
    quarterly=errors(nq,iq,root/'quarterly/error_quarterly.csv')
    M,Q=metrics(monthly),metrics(quarterly)
    assert M['zero']==M['zero_match']
    plot(root,ticker,monthly,M)
    print(json.dumps({'fund':ticker,'month':M,'quarter':Q},indent=2))

if __name__=='__main__':
    main()
