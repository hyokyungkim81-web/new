import sys,json; sys.path.insert(0,'/mnt/project-files/stock/ep9_cameron/tools')
from rsi import run,R,df
import pandas as pd
sA,tA,eA=run(R['A_30buy_70sell']); sB,tB,eB=run(R['B_70buy_50sell(momentum)'])
d=df.set_index('date'); c=d.close['1997-12-22':]; bh=c/c.iloc[0]
W=pd.DataFrame({'bh':bh,'A':eA,'B':eB}).resample('W-FRI').last().dropna()
long=[[i.strftime('%Y-%m-%d'),round(r.bh,4),round(r.A,4),round(r.B,4)] for i,r in W.iterrows()]
y=d['2026-01-02':]; y26=[[i.strftime('%Y-%m-%d'),round(r.close,2),round(r.r14,1)] for i,r in y.iterrows()]
w08=d['2008-05-01':'2009-05-01']; c08=[[i.strftime('%Y-%m-%d'),round(r.close,2),round(r.r14,1)] for i,r in w08.iterrows()]
tr=lambda t:[[a.strftime('%Y-%m-%d'),b.strftime('%Y-%m-%d'),round(x,4)] for a,b,x in zip(t['in'],t['out'],t.ret)]
json.dump(dict(long=long,y2026=y26,c08=c08,tradesA=tr(tA),tradesB=tr(tB)),open('/mnt/project-files/stock/ep9_cameron/data/chart_data.json','w'))
print(len(long),len(y26),len(c08),len(tA),len(tB))
