import csv,sys,json
rows=[(r['date'],float(r['close'])) for r in csv.DictReader(open(sys.argv[1]))]
months=set();seen=set()
for d,c in rows:
    if d[:7] not in seen and d>='1997-01': seen.add(d[:7]); months.add(d)
Y=json.load(open('data_yearly.json'))
print("1y Jan DCA beat lump:",sum(o['dca1']>o['lump1'] for o in Y if o['y']<2026),"/29", [o['y'] for o in Y if o['y']<2026 and o['dca1']>o['lump1']])
def recover(st_):
    sh=0;inv=0;low=(0,None);wasneg=False
    for d,c in rows:
        if d[:7]<st_: continue
        if d in months: sh+=1/c; inv+=1
        v=sh*c/inv-1
        if v<low[0]: low=(v,d,inv)
        if v<0: wasneg=True
        elif wasneg and d>low[1] if low[1] else False: return low,(d,inv)
    return low,None
for s in ['2007-11','1997-01','2000-01','2002-01','2008-01','2011-01','2018-01','2021-07','2022-01','2024-01']:
    print(s,recover(s))
