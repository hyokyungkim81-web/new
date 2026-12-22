import csv,json
B='/mnt/project-files/stock/'
D=[(x['date'],float(x['close'])) for x in csv.DictReader(open(B+'ep8_darvas/data/kospi_daily.csv'))]
W=[(2017,1870,2350),(2018,2350,3060),(2019,1850,2532),(2020,1850,2500),(2021,2400,3300),(2022,2610,3600),(2023,1900,2930),(2024,1900,2900),(2025,2100,3206),(2026,3500,5500)]
T=[]
for y,l,h in W:
    v=[c for d,c in D if d[:4]==str(y)]; p=[c for d,c in D if d[:4]==str(y-1)][-1]
    T.append(dict(y=y,lo=l,hi=h,mn=min(v),mx=max(v),end=v[-1],prev=p,up=max(v)>h,dn=min(v)<l,ratio=(h/p-1)*100))
def yr(y): return [r for r in D if r[0][:4]==str(y)]
json.dump({'table':T,'y22':yr(2022)[::2]+yr(2022)[-1:],'y25':yr(2025)[::2]+yr(2025)[-1:],'y26':yr(2026)},open(B+'ep12_forecast/data/chart_data.json','w'))
print(sum(t['up'] or t['dn'] for t in T),[round(t['ratio']) for t in T])
