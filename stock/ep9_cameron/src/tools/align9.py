# ElevenLabs 단어 시각으로 문장 경계 → 화면용 문장에 비례 배분. 출력 ~/stk/ep9/raw_words.json
import json,re,subprocess,os
N='/mnt/project-files/stock/ep9_cameron/narration/'
D=json.load(open(N+'lines_display.json')); W=json.load(open(N+'words.json'))
def sents(t): return [s for s in re.split(r'(?<=[.?!])\s+',t.strip()) if s]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
out={}
for k,t in D:
    ws=[w for w in W[k] if w.get('type','word')=='word']; S=sents(t)
    spans=[]; st=None
    for w in ws:
        if st is None: st=w['start']
        if re.search(r'[.?!]$',w['text']): spans.append((st,w['end'])); st=None
    if st is not None: spans.append((st,ws[-1]['end']))
    assert len(spans)==len(S),(k,len(spans),len(S))
    words=[]
    for s,(a,b) in zip(S,spans):
        toks=s.split(); tl=sum(len(x) for x in toks); tt=a
        for x in toks:
            d=(b-a)*len(x)/tl; words.append({'text':x,'start':round(tt,3),'end':round(tt+d*0.92,3)}); tt+=d
    cuts=[(spans[i][1]+spans[i+1][0])/2 for i in range(len(spans)-1)]
    out[k]={'dur':dur(N+k+'.mp3'),'sents':[[s,a,b] for s,(a,b) in zip(S,spans)],'words':words,'cuts':cuts}
os.makedirs(os.path.expanduser('~/stk/ep9'),exist_ok=True)
json.dump(out,open(os.path.expanduser('~/stk/ep9/raw_words.json'),'w'),ensure_ascii=False)
print('ok',len(out))
