import json,subprocess,re
N='/mnt/project-files/stock/ep12_forecast/narration/'
P='/root/stk/ep12/project/'
TEMPO=0.95; SGAP=0.3
W=json.load(open('/root/stk/ep12/raw_words.json'))
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
out={}
for k,v in W.items():
    f=N+k+'.mp3'; D=v['dur']; cuts=v['cuts']
    bounds=[0]+cuts+[D]; n=len(bounds)-1
    filt=[f"[0:a]atrim={bounds[j]:.3f}:{bounds[j+1]:.3f},asetpts=PTS-STARTPTS[p{j}]" for j in range(n)]
    zs=[f"anullsrc=r=44100:cl=mono,atrim=0:{SGAP}[z{j}]" for j in range(n-1)]
    chain=''.join(f"[p{j}]"+(f"[z{j}]" if j<n-1 else '') for j in range(n))
    fc=';'.join(filt+zs)+';'+chain+f"concat=n={2*n-1}:v=0:a=1,aformat=sample_rates=44100:channel_layouts=mono,atempo={TEMPO}[o]"
    o=P+f'assets/voice/slow/{k}.mp3'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-filter_complex',fc,'-map','[o]','-ar','44100','-b:a','192k',o],check=True)
    def tm(t): return round((t+sum(1 for c in cuts if c<=t)*SGAP)/TEMPO,3)
    out[k]={'dur':round(dur(o),3),'words':[{'text':w['text'],'start':tm(w['start']),'end':tm(w['end'])} for w in v['words']],
            'sents':[[s,tm(a),tm(b)] for s,a,b in v['sents']]}
json.dump(out,open(P+'tools/slow_words.json','w'),ensure_ascii=False)
print('total',round(sum(x['dur'] for x in out.values()),1))
