import re,json
B='/mnt/project-files/stock/ep12_forecast/'
s=open(B+'script_draft.md').read(); body=s[s.index('**s00'):]
disp=[[k,t.strip()] for k,t in re.findall(r'\*\*(s\w+)\*\*\n(.+?)(?=\n\n|\Z)',body,re.S)]
D='영일이삼사오육칠팔구'
def num(n):
    o=''
    for u,name in ((10000,'만'),(1000,'천'),(100,'백'),(10,'십'),(1,'')):
        q,n=divmod(n,u)
        if q: o+=('' if q==1 and u>1 else D[q])+name
    return o
R=[('10년 치','십 년 치'),('12번 중 12번이','열두 번 중 열두 번이'),('12번','열두 번'),('6월','유월'),('9.6퍼센트','구 점 육 퍼센트'),('1만 ','만 ')]
tts=[]
for k,t in disp:
    for a,b in R: t=t.replace(a,b)
    t=re.sub(r'(\d+(?:,\d{3})*)(년|월|일|퍼센트)?',lambda m:num(int(m.group(1).replace(',','')))+(' '+m.group(2) if m.group(2) else ''),t)
    t=t.replace(' 월 ','월 ').replace('육 일 땐','육일 땐').replace('칠 일 땐','칠일 땐')
    tts.append([k,t]); print(k,t)
json.dump(disp,open(B+'narration/lines_display.json','w'),ensure_ascii=False,indent=0)
json.dump(tts,open(B+'narration/lines.json','w'),ensure_ascii=False,indent=0)
print(len(tts),sum(len(t) for k,t in tts))
