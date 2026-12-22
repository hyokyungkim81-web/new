import json,re
P='/root/stk/ep12/project/'
SW=json.load(open(P+'tools/slow_words.json')); T=json.load(open(P+'tools/timing.json'))['T']
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}'.replace(',1000',',999')
cues=[]
for k in SW:
    ss=SW[k]['sents']
    for i,(s,a,b) in enumerate(ss):
        nxt=ss[i+1][1] if i+1<len(ss) else None
        end=nxt if (nxt is not None and nxt-b<0.7) else b+0.2
        cues.append((T[k]+a,T[k]+end,re.sub(r'(\d)퍼센트',r'\1%',s)))
out=''.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(cues))
open('/mnt/project-files/stock/ep12_forecast/upload/forecast_ep12_ko.srt','w').write(out)
print(len(cues))
