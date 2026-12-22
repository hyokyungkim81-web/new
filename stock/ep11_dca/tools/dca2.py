import csv,sys,statistics as st,json
rows=[(r['date'],float(r['close'])) for r in csv.DictReader(open(sys.argv[1]))]
months=[];seen=set()
for d,c in rows:
    if d[:7] not in seen and d>='1997-01': seen.add(d[:7]); months.append((d,c))
yend={}
for d,c in rows: yend[d[:4]]=(d,c)
def run(ms,ep):
    sh=sum(1/c for d,c in ms); return sh*ep/len(ms)-1
out=[]
for y in range(1997,2027):
    ms=[m for m in months if m[0][:4]==str(y)]
    ep=yend[str(y)][1]
    r=run(ms,ep); lump=ep/ms[0][1]-1
    # keep going: start Jan y, continue to end of data
    ms2=[m for m in months if m[0][:4]>=str(y)]
    r2=run(ms2,rows[-1][1])
    out.append(dict(y=y,n=len(ms),dca1=round(r*100,1),lump1=round(lump*100,1),dca_to_now=round(r2*100,1),yrs=len(ms2)/12))
for o in out: print(o)
L=[o for o in out if o['y']<2026]
print("1y Jan-start DCA loss years:",sum(o['dca1']<0 for o in L),"/",len(L), [o['y'] for o in L if o['dca1']<0])
print("to-now loss:",[ (o['y'],o['dca_to_now']) for o in out if o['dca_to_now']<0])
# worst: start at 2026-06 peak
for st_ in ('2026-01','2026-06','2007-11','2021-07','2000-01'):
    ms=[m for m in months if m[0][:7]>=st_]
    print(st_, len(ms),"months -> now %.1f%%"%(run(ms,rows[-1][1])*100))
# max drawdown of DCA account value (value/invested) path, for 2007-11 start through 2009
def path(st_,en_):
    sh=0;inv=0;worst=(0,None)
    for d,c in rows:
        if d[:7]<st_ or d[:7]>en_: continue
        if (d,c) in months: sh+=1/c; inv+=1
        v=sh*c/inv-1
        if v<worst[0]: worst=(v,d)
    return worst
print("2007-11 start worst point",path('2007-11','2012-12'))
print("2026-01 start worst point",path('2026-01','2026-12'))
json.dump(out,open('data_yearly.json','w'),ensure_ascii=False)
