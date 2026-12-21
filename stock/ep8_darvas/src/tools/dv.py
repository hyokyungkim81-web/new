import pandas as pd, numpy as np, sys
df=pd.read_csv('/mnt/project-files/stock/ep8_darvas/data/kospi_daily.csv',parse_dates=['date']).dropna(subset=['close'])
df=df[df.close>0].reset_index(drop=True)
for c in ['open','high','low']: df[c]=df[c].where(df[c]>0,df.close)
def run(n=3,ath=250,gap=0.002,init='top',fee=0.0003,start='1997-12-22',end=None,cash_rate=0.0,strict=False):
    O,H,L,C=df.open.values,df.high.values,df.low.values,df.close.values; D=df.date
    i0=int(np.searchsorted(D,pd.Timestamp(start))); i1=len(C) if not end else int(np.searchsorted(D,pd.Timestamp(end),side='right'))
    hh=pd.Series(H).rolling(ath).max().values if ath else None
    cash=1.0; units=0; stop=None; trades=[]; curve=[]; inm=[]
    # box state
    top=None; topi=None; bot=None; boti=None; state='seek'  # seek top -> seek bottom -> box ready
    entry=None; ein=None
    def reset(): return None,None,None,None,'seek'
    for i in range(max(i0,ath or 0),i1):
        # --- trading on today's bar using yesterday-confirmed levels
        if units>0 and stop is not None and L[i]<=stop:
            px=min(O[i],stop); val=units*px*(1-fee); trades.append((ein,D[i],val/entry-1,epx,px)); cash=val; units=0; stop=None
            if strict: top,topi,bot,boti,state=reset()
        elif units==0 and state=='ready' and H[i]>top*(1+gap):
            px=max(O[i],top*(1+gap)); entry=cash; epx=px; units=cash*(1-fee)/px; cash=0; ein=D[i]
            stop= top*(1-gap) if init=='top' else bot*(1-gap)
            top,topi,bot,boti,state=reset()
        cash*=(1+cash_rate)**(1/250)
        curve.append(cash+units*C[i]); inm.append(units>0)
        # --- update box with today's bar
        if state=='seek':
            if top is None or H[i]>top:
                if (not ath) or H[i]>=hh[i] or units>0: top,topi=H[i],i
            elif i-topi>=n: state='bot'; bot,boti=L[topi+1:i+1].min(),topi+1+int(np.argmin(L[topi+1:i+1]))
        elif state=='bot':
            if H[i]>top: top,topi,bot,boti,state=H[i],i,None,None,'seek'
            elif L[i]<bot: bot,boti=L[i],i
            elif i-boti>=n:
                state='ready'
                if units>0:  # box formed while holding: raise stop to box bottom, then look for next box
                    stop=max(stop,bot*(1-gap)); state='hold'
        elif state=='ready':
            if L[i]<bot: top,topi,bot,boti,state=reset()  # box broken down; start over
        if state=='hold':
            top,topi,bot,boti,state=H[i],i,None,None,'seek'
    s=pd.Series(curve,index=D[max(i0,ath or 0):i1].values); bh=pd.Series(C[max(i0,ath or 0):i1]/C[max(i0,ath or 0)],index=s.index)
    mdd=lambda x:(x/x.cummax()-1).min(); tr=pd.DataFrame(trades,columns=["in","out","ret","epx","xpx"])
    return dict(start=str(s.index[0])[:10],end=str(s.index[-1])[:10],strat=round(s.iloc[-1],2),bh=round(bh.iloc[-1],2),mdd=round(mdd(s),3),bh_mdd=round(mdd(bh),3),n=len(tr),win=round((tr.ret>0).mean(),2) if len(tr) else 0,inm=round(np.mean(inm),2),avgw=round(tr.ret[tr.ret>0].mean(),3),avgl=round(tr.ret[tr.ret<=0].mean(),3),maxw=round(tr.ret.max(),3)),s,bh,tr
if __name__=='__main__':
    for kw in [dict(),dict(init='bot'),dict(ath=0),dict(ath=0,init='bot'),dict(n=5),dict(gap=0.01),dict(start='2010-01-04'),dict(cash_rate=0.025)]:
        print(kw,run(**kw)[0])
