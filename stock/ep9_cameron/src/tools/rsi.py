import pandas as pd, numpy as np
df=pd.read_csv('/mnt/project-files/stock/ep9_cameron/data/kospi_daily.csv',parse_dates=['date']).dropna(subset=['close'])
df=df[df.close>0].reset_index(drop=True)
df['open']=df.open.where(df.open>0,df.close)
def rsi(c,n):
    d=c.diff(); up=d.clip(lower=0); dn=-d.clip(upper=0)
    au=up.ewm(alpha=1/n,adjust=False).mean(); ad=dn.ewm(alpha=1/n,adjust=False).mean()
    return 100-100/(1+au/ad)
C=df.close; df['r14']=rsi(C,14); df['r2']=rsi(C,2); df['ma200']=C.rolling(200).mean(); df['ma5']=C.rolling(5).mean()
def run(rule,start='1997-12-22',end=None,fee=0.0003):
    d=df.copy(); O,Cl=d.open.values,d.close.values; D=d.date
    i0=int(np.searchsorted(D,pd.Timestamp(start))); i1=len(d) if not end else int(np.searchsorted(D,pd.Timestamp(end),side='right'))
    cash=1.0; u=0; tr=[]; curve=[]; inm=0; pend=None
    for i in range(i0,i1):
        if pend=='buy' and u==0: px=O[i]; u=cash*(1-fee)/px; ent=cash; ein=D[i]; epx=px; cash=0
        elif pend=='sell' and u>0: px=O[i]; cash=u*px*(1-fee); tr.append((ein,D[i],cash/ent-1,epx,px)); u=0
        pend=None
        v=cash+u*Cl[i]; curve.append((D[i],v)); inm+=u>0
        s=rule(d,i,u>0)
        if s: pend=s
    eq=pd.Series([x[1] for x in curve],index=[x[0] for x in curve])
    bh=Cl[i1-1]/Cl[i0]; mdd=(eq/eq.cummax()-1).min(); bmdd=(pd.Series(Cl[i0:i1])/pd.Series(Cl[i0:i1]).cummax()-1).min()
    t=pd.DataFrame(tr,columns=['in','out','ret','epx','xpx'])
    return dict(x=round(eq.iloc[-1],2),bh=round(bh,2),mdd=round(mdd*100,1),bmdd=round(bmdd*100,1),n=len(t),win=int((t.ret>0).sum()) if len(t) else 0,
                avgw=round(t.ret[t.ret>0].mean()*100,1) if len(t) else 0,avgl=round(t.ret[t.ret<=0].mean()*100,1) if len(t) else 0,inm=round(inm/(i1-i0)*100,1)),t,eq
R={
 'A_30buy_70sell':lambda d,i,h:('sell' if h and d.r14[i]>70 else ('buy' if not h and d.r14[i]<30 else None)),
 'B_70buy_50sell(momentum)':lambda d,i,h:('sell' if h and d.r14[i]<50 else ('buy' if not h and d.r14[i]>70 else None)),
 'C_30buy_50sell':lambda d,i,h:('sell' if h and d.r14[i]>50 else ('buy' if not h and d.r14[i]<30 else None)),
 'D_connors_rsi2':lambda d,i,h:('sell' if h and d.close[i]>d.ma5[i] else ('buy' if not h and d.r2[i]<10 and d.close[i]>d.ma200[i] else None)),
}
if __name__=='__main__':
    for k,f in R.items():
        for st in ['1997-12-22','2010-01-04','2026-01-02']:
            print(k,st,run(f,start=st)[0])
