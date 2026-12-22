import csv,sys
rows=[(r['date'],float(r['close'])) for r in csv.DictReader(open(sys.argv[1]))]
months=set();seen=set()
for d,c in rows:
    if d[:7] not in seen and d>='1997-01': seen.add(d[:7]); months.add(d)
def path(st_):
    sh=0;inv=0;P=[]
    for d,c in rows:
        if d[:7]<st_: continue
        if d in months: sh+=1/c; inv+=1
        P.append((d,sh*c/inv-1,inv))
    return P
for s in ['2007-11','2000-01','2008-01','2011-01','2018-01','2021-07','2022-01','2024-01','2026-01','1997-01','2002-01','2014-01','2015-01']:
    P=path(s); i=min(range(len(P)),key=lambda k:P[k][1]); low=P[i]
    rec=next((p for p in P[i:] if p[1]>=0),None)
    print(s,"low %.1f%% %s (%d회 납입)"%(low[1]*100,low[0],low[2]),"-> 본전",rec[0] if rec else None, rec[2] if rec else "", "now %.1f%%"%(P[-1][1]*100))
