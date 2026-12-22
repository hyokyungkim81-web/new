import csv,sys,statistics as st,json
rows=[(r['date'],float(r['close'])) for r in csv.DictReader(open(sys.argv[1]))]
# first trading day of each month (close price buy), from 1997-01
months=[];seen=set()
for d,c in rows:
    k=d[:7]
    if k not in seen and d>='1997-01': seen.add(k); months.append((d,c))
last=rows[-1]
def dca(i0,n,endprice=None,endidx=None):
    sh=0;inv=0
    for d,c in months[i0:i0+n]: sh+=1/c; inv+=1
    ep=endprice if endprice else (months[i0+n][1] if i0+n<len(months) else last[1])
    return sh*ep/inv-1
# full period
n=len(months); print("months",n,months[0],months[-1],"last",last)
full=dca(0,n,last[1]); print("full 1997-01..: DCA %.1f%%  invested %d"%(full*100,n))
print("lump 1997-01: %.1f%%"%((last[1]/months[0][1]-1)*100))
res={}
for yrs in (1,3,5,10,20):
    N=12*yrs; out=[]
    for i in range(0,n-N+1):
        endp = months[i+N][1] if i+N<n else last[1]
        r=dca(i,N,endp); 
        lump=endp/months[i][1]-1
        out.append((months[i][0],r,lump))
    loss=[o for o in out if o[1]<0]
    lumpl=[o for o in out if o[2]<0]
    worst=min(out,key=lambda o:o[1]); best=max(out,key=lambda o:o[1])
    beat=sum(o[1]>o[2] for o in out)
    res[yrs]=dict(cnt=len(out),loss=len(loss),lumploss=len(lumpl),worst=worst,best=best,beat=beat,med=st.median(o[1] for o in out))
    print(yrs,"y: windows",len(out),"DCA loss",len(loss),"%.0f%%"%(100*len(loss)/len(out)),"| lump loss",len(lumpl),"%.0f%%"%(100*len(lumpl)/len(out)),
      "| DCA>lump",beat,"| worst",worst[0],"%.1f"%(worst[1]*100),"best",best[0],"%.1f"%(best[1]*100),"median %.1f"%(res[yrs]['med']*100))
    if yrs==10: print("  10y losses:",[(o[0],round(o[1]*100,1)) for o in loss][:40])
