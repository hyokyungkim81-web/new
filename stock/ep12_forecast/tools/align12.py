# 무음 구간으로 문장 경계 찾기(단어 시각 대신) → 화면용 문장에 비례 배분. 출력 ~/stk/ep12/raw_words.json
import json,re,subprocess,os
N='/mnt/project-files/stock/ep12_forecast/narration/'
D=json.load(open(N+'lines_display.json'))
def sents(t): return [s for s in re.split(r'(?<=[.?!])\s+',t.strip()) if s]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def sil(f):
    e=subprocess.run(['ffmpeg','-v','info','-i',f,'-af','silencedetect=noise=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    return list(zip(st,en))
out={}
for k,t in D:
    f=N+k+'.mp3'; L=dur(f); S=sents(t); ss=sil(f)
    head=ss[0][1] if ss and ss[0][0]<0.05 else 0.0
    tail=ss[-1][0] if ss and ss[-1][1]>L-0.05 else L
    inner=[(a,b) for a,b in ss if a>head+0.3 and b<tail-0.3]
    # 문장 수-1 개의 가장 긴 무음, 단 글자 비례 예상 위치에 가까운 것 우선
    need=len(S)-1; chars=[len(s) for s in S]; tot=sum(chars)
    exp=[head+(tail-head)*sum(chars[:i+1])/tot for i in range(need)]
    cuts=[]; pool=inner[:]
    for e in exp:
        if not pool: break
        best=max(pool,key=lambda p:(p[1]-p[0])-abs((p[0]+p[1])/2-e)*0.25)
        cuts.append(best); pool.remove(best)
    cuts.sort()
    assert len(cuts)==need,(k,need,len(inner))
    spans=[]; a=head
    for c in cuts: spans.append((a,c[0])); a=c[1]
    spans.append((a,tail))
    words=[]
    for s,(a,b) in zip(S,spans):
        toks=s.split(); tl=sum(len(x) for x in toks); tt=a
        for x in toks:
            d=(b-a)*len(x)/tl; words.append({'text':x,'start':round(tt,3),'end':round(tt+d*0.92,3)}); tt+=d
    out[k]={'dur':L,'sents':[[s,round(a,3),round(b,3)] for s,(a,b) in zip(S,spans)],'words':words,'cuts':[(c[0]+c[1])/2 for c in cuts]}
    print(k,[(round(a,2),round(b,2)) for a,b in spans])
json.dump(out,open(os.path.expanduser('~/stk/ep12/raw_words.json'),'w'),ensure_ascii=False)
