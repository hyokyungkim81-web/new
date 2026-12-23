# 11편(적립식) 세로 쇼츠 2개 빌더 — 1080x1920 전용 화면.
# python3 build_shorts.py        → ~/stk/ep7/shorts/<name>/ (HyperFrames 프로젝트)
# python3 build_shorts.py mix    → 각 프로젝트 audio/mix.wav
# 자막 규칙: 한 문장 = 한 화면. 길면 같은 화면에서 2~3줄(숫자·단위 안 쪼갬).
import json, re, os, subprocess, math, sys
from PIL import ImageFont
P = '/root/stk/ep11/project/'
NAR = '/mnt/project-files/stock/ep11_dca/narration/'
OUT = '/root/stk/ep11/shorts/'
RAW = json.load(open('/root/stk/ep11/raw_words.json'))
CD = json.load(open('/mnt/project-files/stock/ep11_dca/data/chart_data.json'))
SPD = 1.1; SG = 0.25
Y = '#FFD23C'; R = '#FF5A5A'; G = '#38D98A'; B = '#7FB2F0'; TX = '#EAF0FA'; MU = '#8A9BB8'
WX, WY, WW, WH = 0, 410, 1080, 725
SC = 0.688  # 1080x1054 장면을 창 안에 축소(가운데 810px, 오른쪽 버튼 줄 피함)
CAPF = P + 'assets/fonts/Pretendard-ExtraBold.woff2'
TTF = P + 'assets/fonts/Pretendard-ExtraBold.woff2'

def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def subfix(s):
    s = re.sub(r'(\d[\d,.]*)퍼센트', r'\1%', s)
    return s.rstrip('.').strip()

def fit_caption(text):
    """한 문장을 한 화면에: 글자 크기를 줄여 1~2줄, 그래도 넘치면 3줄. (text_with_\\n, size)"""
    MAXW = 960
    toks = text.split(' ')
    def w(s, f): return f.getlength(s)
    def splits(n):
        if n == 1: yield [text]; return
        idx = range(1, len(toks))
        if n == 2:
            for i in idx: yield [' '.join(toks[:i]), ' '.join(toks[i:])]
        else:
            for i in idx:
                for j in range(i + 1, len(toks)): yield [' '.join(toks[:i]), ' '.join(toks[i:j]), ' '.join(toks[j:])]
    for n, sizes, comma in ((1, range(80, 67, -2), False), (2, range(80, 57, -2), True), (2, range(80, 55, -2), False), (3, range(64, 47, -2), False)):
        for sz in sizes:
            f = ImageFont.truetype(CAPF, sz)
            best = None
            for ls in splits(n):
                if comma and not all(l.endswith(',') for l in ls[:-1]): continue
                ws = [w(l, f) for l in ls]
                if max(ws) > MAXW: continue
                # 쉼표 뒤에서 끊기면 가산점, 줄 길이 균형
                score = max(ws) - min(ws) - sum(300 for l in ls[:-1] if l.endswith(','))
                if best is None or score < best[0]: best = (score, ls)
            if best: return '\n'.join(best[1]), sz
    raise SystemExit('caption too long: ' + text)

def fit_title(t, maxw=1000, start=100):
    for sz in range(start, 60, -2):
        if ImageFont.truetype(TTF, sz).getlength(t) * 1.02 <= maxw: return sz
    return 60

def curve(key, col, d0='0', d1='9'): return [(r[0], r[col]) for r in CD[key] if d0 <= r[0] <= d1]
def path(pts, x0, y0, w, h, vmin, vmax, log=False):
    f = (lambda v: math.log(v)) if log else (lambda v: v); a, b = f(vmin), f(vmax); n = len(pts)
    return ''.join(('M' if i == 0 else 'L') + f'{x0 + w*i/(n-1):.1f},{y0 + h - h*(f(v) - a)/(b - a):.1f}' for i, (d, v) in enumerate(pts))
def xy(pts, i, x0, y0, w, h, vmin, vmax, log=False):
    f = (lambda v: math.log(v)) if log else (lambda v: v); a, b = f(vmin), f(vmax); n = len(pts)
    return x0 + w*i/(n-1), y0 + h - h*(f(pts[i][1]) - a)/(b - a)

class Short:
    def __init__(self, name, pieces, title, endcap):
        """pieces: [(seg_key, [문장 번호...]), ...] — 본편 녹음에서 문장 단위로 잘라 이어 붙임"""
        self.name = name; self.pieces = pieces; self.title = title; self.endcap = endcap
        self.dir = OUT + name + '/'
        os.makedirs(self.dir + 'compositions', exist_ok=True); os.makedirs(self.dir + 'audio', exist_ok=True)
        if not os.path.exists(self.dir + 'assets'): subprocess.run(['cp', '-r', P + 'assets', self.dir + 'assets'], check=True); subprocess.run(['rm', '-rf', self.dir + 'assets/voice'])
        self.off = []; self.sents = []; t = 0; ins = []; fc = []
        for i, (k, idx) in enumerate(pieces):
            ss = RAW[k]['sents']; a = max(0, ss[idx[0]][1] - 0.05); b = ss[idx[-1]][2] + 0.18
            self.off.append((t, a))
            for j in idx: self.sents.append((i, ss[j][0], ss[j][1]))
            ins += ['-i', NAR + f'{k}.mp3']
            fc.append(f'[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,apad=pad_dur={SG}[n{i}]')
            t += (b - a) + SG
        fc.append(''.join(f'[n{i}]' for i in range(len(pieces))) + f'concat=n={len(pieces)}:v=0:a=1,atempo={SPD}[o]')
        subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[o]', self.dir + 'audio/vo.wav'], check=True)
        self.VO = round(dur(self.dir + 'audio/vo.wav'), 3)
        self.START = 0.3
        self.TOTAL = round(self.START + self.VO + 3.2, 2)
        self.html = []; self.anim = []; self.cnt = []; self.sfx = []
    def T(self, i, raw_t):
        t0, a = self.off[i]; return round(self.START + (t0 + raw_t - a) / SPD, 3)
    def S(self, i): return self.T(i, self.off[i][1])
    def at(self, i, phrase, occ=0):
        k, idx = self.pieces[i]; ws = RAW[k]['words']
        lo = RAW[k]['sents'][idx[0]][1] - 0.01; ws = [w for w in ws if w['start'] >= lo]
        s = ''; m = []
        for j, w in enumerate(ws):
            if s: s += ' '; m.append(j - 1)
            for _ in w['text']: m.append(j)
            s += w['text']
        pos = -1
        for _ in range(occ + 1):
            pos = s.find(phrase, pos + 1)
            if pos < 0: raise SystemExit(f'{self.name} not found piece{i}: {phrase}')
        return self.T(i, ws[m[pos]]['start'])
    def A(self, s): self.anim.append(s)
    def pop(self, s, t, snd=True):
        self.A(f'pop("{s}",{t});')
        if snd: self.sfx.append(('sfx_002.mp3', t, 0.18))
    def up(self, s, t): self.A(f'up("{s}",{t});')
    def fade(self, s, t, d=0.4): self.A(f'fade("{s}",{t},{d});')
    def out(self, s, t, d=0.3): self.A(f'tl.to("{s}",{{opacity:0,duration:{d}}},{t});')
    def draw(self, s, t, d): self.A(f'draw("{s}",{t},{d});')
    def stamp(self, s, t): self.A(f'stamp("{s}",{t});'); self.sfx.append(('sfx_003.mp3', t, 0.5))
    def strike(self, s, t): self.A(f'tl.fromTo("{s}",{{scaleX:0}},{{scaleX:1,duration:0.35,ease:"power2.out",immediateRender:false}},{t});'); self.sfx.append(('sfx_scratch.mp3', t, 0.45))
    def grow(self, s, t, d=0.7): self.A(f'tl.fromTo("{s}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.out",immediateRender:false}},{t});')
    def count(self, id_, t0, d, a, b, pre='', suf='', dec=0): self.cnt.append([id_, t0, round(t0 + d, 3), a, b, pre, suf, dec])
    def big(self, t): self.sfx.append(('sfx_004.mp3', t, 0.22))

    def write(self):
        # 자막: 문장 하나 = 한 화면
        CU = []
        for n, (i, sent, a) in enumerate(self.sents):
            txt, sz = fit_caption(subfix(sent))
            CU.append([self.T(i, a), 0, txt, round(sz*0.85)])
        for n in range(len(CU)):
            nxt = CU[n + 1][0] if n + 1 < len(CU) else self.START + self.VO + 0.1
            CU[n][1] = round(nxt, 3)
        et, esz = fit_caption(self.endcap)
        CU.append([round(self.START + self.VO + 0.2, 3), self.TOTAL, et, round(esz*0.85)])
        hidden = set(); js0 = []
        for line in self.anim:
            m = re.match(r'(pop|up|fade|stamp)\("([^"]+)"', line)
            if m: hidden.update(m.group(2).split(','))
            m = re.match(r'draw\("([^"]+)"', line)
            if m: js0.append(f'tl.set("{m.group(1)}",{{strokeDasharray:1,strokeDashoffset:1}},0);')
            m = re.match(r'tl\.fromTo\("([^"]+)",\{scaleX:0\}', line)
            if m: js0.append(f'tl.set("{m.group(1)}",{{scaleX:0}},0);')
        if hidden: js0.append('tl.set(' + json.dumps(','.join(sorted(hidden))) + ',{opacity:0},0);')
        t1, t2 = fit_title(self.title[0]), fit_title(self.title[1])
        css = f'''
@font-face {{ font-family:"Pretendard"; src:url("assets/fonts/Pretendard-ExtraBold.woff2") format("woff2"); font-weight:800; }}
@font-face {{ font-family:"Pretendard"; src:url("assets/fonts/Pretendard-SemiBold.woff2") format("woff2"); font-weight:600; }}
@font-face {{ font-family:"Cafe24"; src:url("assets/fonts/Pretendard-ExtraBold.woff2") format("woff2"); }}
#root {{ position:absolute; inset:0; overflow:hidden; font-family:"Pretendard",sans-serif; background:#0A0E16; }}
#win {{ position:absolute; left:{WX}px; top:{WY}px; width:{WW}px; height:{WH}px; overflow:hidden; background:radial-gradient(ellipse at 50% 40%, #13233F 0%, #0A1426 60%, #060B16 100%); }}
#grid {{ position:absolute; left:-100px; top:-100px; width:1280px; height:1260px; opacity:.5; background-image:linear-gradient(rgba(120,150,200,.07) 1px, transparent 1px), linear-gradient(90deg, rgba(120,150,200,.07) 1px, transparent 1px); background-size:60px 60px; }}
.g {{ position:absolute; inset:0; }}
.pn {{ position:absolute; background:rgba(255,255,255,.05); border:3px solid rgba(255,255,255,.14); border-radius:28px; }}
.tx {{ position:absolute; white-space:nowrap; letter-spacing:-0.02em; line-height:1.2; font-weight:800; color:{TX}; }}
.c {{ left:0; width:{WW}px; text-align:center; }}
.num {{ text-shadow:0 4px 18px rgba(0,0,0,.6); }}
.bar {{ position:absolute; border-radius:14px; transform-origin:left center; }}
.stamp {{ position:absolute; font-weight:800; border:10px solid; border-radius:22px; padding:6px 36px 12px; white-space:nowrap; background:rgba(6,11,22,.6); text-align:center; }}
.chip {{ position:absolute; font-size:42px; font-weight:800; padding:14px 30px; border:4px solid; border-radius:60px; white-space:nowrap; background:rgba(255,255,255,.04); }}
#tag {{ position:absolute; left:50%; top:92px; transform:translateX(-50%); height:60px; line-height:60px; padding:0 28px; border-radius:30px; background:#C82828; color:#fff; font-size:40px; font-weight:600; white-space:nowrap; }}
.tt {{ position:absolute; left:0; width:1080px; text-align:center; font-weight:800; transform:skewX(-10deg); white-space:nowrap; letter-spacing:-0.03em; }}
#cap {{ position:absolute; left:0; width:1000px; top:1152px; text-align:center; font-family:"Cafe24"; color:#fff; line-height:1.14; transform-origin:50% 0;
       -webkit-text-stroke:16px #000; paint-order:stroke fill; text-shadow:4px 6px 4px rgba(0,0,0,.45); white-space:nowrap; }}
#cap.y {{ color:{Y}; }}
#chn {{ position:absolute; left:0; width:1080px; top:1768px; text-align:center; }}
'''
        logo = f'''<svg width="96" height="96" viewBox="0 0 150 150" style="vertical-align:middle"><circle cx="75" cy="75" r="74" fill="#0E1A2E" stroke="{Y}" stroke-width="5"/>
<path d="M18 82 L42 82 L52 52 L64 110 L76 34 L88 98 L98 70 L108 82 L132 82" stroke="{G}" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="75" cy="122" r="7" fill="{R}"/></svg>'''
        body = f'''
<div id="tag">매매법 거짓말탐지기</div>
<div class="tt" style="top:{170 + (100-t1)*0.6:.0f}px;font-size:{t1}px;color:#fff">{self.title[0]}</div>
<div class="tt" style="top:{285 + (100-t2)*0.6:.0f}px;font-size:{t2}px;color:{Y}">{self.title[1]}</div>
<div id="win"><div id="grid"></div><div id="inn" style="position:absolute;left:{(1080-1080*SC)/2:.0f}px;top:0;width:1080px;height:1054px;transform:scale({SC});transform-origin:0 0">{''.join(self.html)}</div></div>
<div id="cap"></div>'''
        js = [f'const TOTAL={self.TOTAL};', 'const tl = gsap.timeline({ paused: true });',
              'function pop(s,t){tl.fromTo(s,{opacity:0,scale:0.6},{opacity:1,scale:1,duration:0.4,ease:"back.out(2.2)",immediateRender:false},t);}',
              'function up(s,t){tl.fromTo(s,{opacity:0,y:40},{opacity:1,y:0,duration:0.45,ease:"power3.out",immediateRender:false},t);}',
              'function fade(s,t,d){tl.fromTo(s,{opacity:0},{opacity:1,duration:d,immediateRender:false},t);}',
              'function draw(s,t,d){tl.fromTo(s,{strokeDasharray:1,strokeDashoffset:1},{strokeDashoffset:0,duration:d,ease:"none",immediateRender:false},t);}',
              'function stamp(s,t){tl.fromTo(s,{opacity:0,scale:1.35},{opacity:1,scale:1,duration:0.3,ease:"power4.in",immediateRender:false},t);}',
              'tl.to("#grid",{x:60,y:30,duration:TOTAL,ease:"none"},0);'] + js0 + self.anim
        js.append('const CU=' + json.dumps(CU, ensure_ascii=False) + ';')
        js.append('const CNT=' + json.dumps(self.cnt, ensure_ascii=False) + ';')
        js.append('''const cap=document.getElementById("cap"); const LAST=CU.length-1;
function fmt(v,d){ return v.toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d}); }
tl.eventCallback("onUpdate", function(){ const t=tl.time(); let s="", k=-1;
  for(let i=0;i<CU.length;i++){ if(t>=CU[i][0] && t<CU[i][1]){ s=CU[i][2]; k=i; break; } }
  if(cap.dataset.t!==s){ cap.dataset.t=s; cap.innerHTML=s.split("\\n").join("<br>"); cap.className=(k===LAST)?"y":""; if(k>=0) cap.style.fontSize=CU[k][3]+"px"; }
  if(k>=0){ const u=Math.min(1,(t-CU[k][0])/0.3); const f=0.92+0.08*(1-Math.pow(1-u,2)); cap.style.transform="scale("+f.toFixed(3)+")"; }
  for(const c of CNT){ const el=document.getElementById(c[0]); if(!el) continue; let p=(t-c[1])/(c[2]-c[1]); p=Math.max(0,Math.min(1,p)); p=1-Math.pow(1-p,3);
    const v=c[3]+(c[4]-c[3])*p; const s2=c[5]+fmt(c[7]?v:Math.round(v),c[7])+c[6]; if(el.dataset.v!==s2){el.dataset.v=s2; el.textContent=s2;} } });''')
        js.append('tl.set({}, {}, TOTAL); window.__timelines["short"] = tl;')
        comp = f'<template><style>{css}</style><div id="root" data-composition-id="short" data-width="1080" data-height="1920">{body}</div><script>(function(){{\n' + '\n'.join(js) + '\n})();</script></template>'
        open(self.dir + 'compositions/short.html', 'w').write(comp)
        index = f'''<!doctype html><html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" /><script src="assets/gsap.min.js"></script>
<style>* {{ margin:0; padding:0; box-sizing:border-box; }} html, body {{ width:1080px; height:1920px; overflow:hidden; background:#0A0E16; }}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{self.TOTAL}" data-width="1080" data-height="1920">
<div id="short" class="clip" data-composition-id="short" data-composition-src="compositions/short.html" data-start="0" data-duration="{self.TOTAL}" data-track-index="0" data-width="1080" data-height="1920"></div>
</div><script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{ paused: true }});</script></body></html>'''
        open(self.dir + 'index.html', 'w').write(index)
        open(self.dir + 'package.json', 'w').write('{"name":"%s","private":true,"type":"module"}' % self.name)
        open(self.dir + 'hyperframes.json', 'w').write('{"paths":{"blocks":"compositions","components":"compositions/components","assets":"assets"}}')
        self.sfx.append(('sfx_whoosh2.mp3', self.START + self.VO + 0.05, 0.5))
        json.dump({'TOTAL': self.TOTAL, 'START': self.START, 'VO': self.VO, 'sfx': self.sfx, 'caps': CU}, open(self.dir + 'plan.json', 'w'), ensure_ascii=False, indent=1)
        print(self.name, 'TOTAL', self.TOTAL, 'caps', len(CU), [c[3] for c in CU])

def mix(sh):
    pl = json.load(open(sh.dir + 'plan.json')); T = pl['TOTAL']
    ins = ['-i', sh.dir + 'audio/vo.wav', '-i', '/root/stk/ep11/project/assets/audio/bgm_v6.mp3']
    fc = [f'[0:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(pl["START"]*1000)}|{int(pl["START"]*1000)}[v]',
          f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{T},volume=0.16,afade=t=in:d=0.5,afade=t=out:st={T-1.5}:d=1.5[b]']
    lab = ['[v]', '[b]']
    for i, (f, t, v) in enumerate(pl['sfx']):
        ins += ['-i', P + 'assets/audio/' + f]
        fc.append(f'[{i+2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={v},adelay={int(t*1000)}|{int(t*1000)}[s{i}]'); lab.append(f'[s{i}]')
    fc.append(''.join(lab) + f'amix=inputs={len(lab)}:normalize=0:dropout_transition=0,atrim=0:{T},loudnorm=I=-14:TP=-1.5[o]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[o]', '-ar', '48000', sh.dir + 'audio/mix.wav'], check=True)

def endcard(id_, q, sub='적립식 편 · 관련 동영상'):
    return f'''<div class="g" id="{id_}"><div style="position:absolute;left:-400px;top:-20px;width:1880px;height:1100px;background:rgba(6,11,22,.93)"></div><div class="tx c" style="top:300px;font-size:56px;color:{MU}">{q}</div>
<div class="tx c" style="top:420px;font-size:100px;color:{Y}">본편에서 ▶</div><div class="tx c" style="top:590px;font-size:44px;font-weight:600">{sub}</div></div>'''

