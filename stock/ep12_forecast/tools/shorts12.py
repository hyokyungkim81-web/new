exec(open('/mnt/project-files/stock/ep12_forecast/tools/shorts_head12.py').read())
TB = CD['table']; Y26 = CD['y26']; Y25 = CD['y25']
mid = lambda a: s.S(a) - 0.25
def sw(o, n, i): s.out(o, s.S(i) - 0.25, 0.25); s.fade(n, s.S(i) - 0.05, 0.01)
def ci(d): return next(i for i, r in enumerate(Y26) if r[0] >= d)

# ================= SHORT 1: 1만 2,600 부른 날 샀더니 −43% =================
s = Short('s1_43', [('s10_raise_q', [1, 2]), ('s11_raise_a', [0, 1]), ('s12_buy', [0, 1]), ('s13_verdict2', [2])],
          ['1만 2,600 간다던 날', '코스피를 샀다면?'], '나머지 판정은 본편에서')
bx = (60, 330, 960, 640, 3800, 13400); PX = lambda i: bx[0] + bx[2] * i / (len(Y26) - 1); PY = lambda v: bx[1] + bx[3] - bx[3] * (v - bx[4]) / (bx[5] - bx[4])
i1, i2, i3, ip, L = ci('2026-05-04'), ci('2026-05-26'), ci('2026-06-25'), ci('2026-06-22'), len(Y26) - 1
seg = ''.join(f'<line id="g1_{k}" x1="{PX(a):.0f}" y1="{PY(v):.0f}" x2="{PX(b):.0f}" y2="{PY(v):.0f}" stroke="{Y}" stroke-width="14" stroke-linecap="round"/>' for k, (a, b, v) in enumerate([(i1, i2, 8400), (i2, i3, 11000), (i3, L, 12600)]))
h = f'''<div class="g" id="a1">
 <div class="tx c" style="top:120px;font-size:72px;color:{MU}">목표치를 올리면</div>
 <div class="tx c" id="a1t" style="top:260px;font-size:170px;color:{Y}">살 때다?</div>
 <div class="tx c" id="a1u" style="top:620px;font-size:300px">📈</div>
</div>
<div class="g" id="b1">
 <div class="tx c num" id="b1n" style="top:20px;font-size:190px;color:{Y}">8,400</div>
 <div class="tx c" style="top:240px;font-size:44px;color:{MU};font-weight:600">노랑 = 부른 전망 · 파랑 = 실제 코스피 (2026)</div>
 <svg width="1080" height="1054" style="position:absolute;left:0;top:0"><path id="ln1" d="{path(Y26, *bx)}" stroke="{B}" stroke-width="10" fill="none" pathLength="1" stroke-linejoin="round"/>{seg}<circle id="pk1" cx="{PX(ip):.0f}" cy="{PY(9114):.0f}" r="24" fill="{R}" stroke="#fff" stroke-width="6"/></svg>
 <div class="tx" id="pt1" style="left:{PX(ip)+40:.0f}px;top:{PY(9114)-60:.0f}px;font-size:58px;color:{R}">6/22 꼭대기</div>
</div>
<div class="g" id="c1">
 <div class="pn" id="c1p" style="left:90px;top:60px;width:900px;height:440px;border-color:{R};background:rgba(255,90,90,.08)"><div class="tx c" style="width:900px;top:36px;font-size:60px">1만 2,600 부른 날</div><div class="tx c num" id="c1n" style="width:900px;top:140px;font-size:240px;color:{R}">0%</div></div>
 <div class="pn" id="c1q" style="left:90px;top:560px;width:900px;height:420px;border-color:{R};background:rgba(255,90,90,.08)"><div class="tx c" style="width:900px;top:36px;font-size:60px">8,400 부른 날</div><div class="tx c num" id="c1m" style="width:900px;top:130px;font-size:220px;color:{R}">0%</div></div>
</div>
<div class="g" id="d1">
 <div class="tx c" style="top:120px;font-size:84px">올릴 때가 살 때?</div>
 <svg width="330" height="330" viewBox="0 0 100 100" style="position:absolute;left:375px;top:330px"><path d="M14 14L86 86M86 14L14 86" stroke="{R}" stroke-width="20" stroke-linecap="round"/></svg>
 <div class="stamp" id="d1s" style="left:165px;top:760px;width:750px;color:{R};border-color:{R};font-size:104px;transform:rotate(-5deg)">2026년엔 거짓</div>
</div>
{endcard('z1', '그럼 거꾸로 가면 벌까?', '증권사 전망 편 · 관련 동영상')}'''
s.html.append(h)
s.fade('#a1', 0, 0.01); s.pop('#a1t', s.at(0, '그때가')); s.up('#a1u', 0.3)
sw('#a1', '#b1', 1); s.draw('#ln1', s.S(1), 2.0)
for k, ph in enumerate(['5월 4일엔', '5월 26일엔', '6월 25일엔']): s.fade(f'#g1_{k}', s.at(1, ph), .3)
s.pop('#pk1', s.at(1, '꼭대기는')); s.up('#pt1', s.at(1, '사흘')); s.big(s.at(1, '사흘'))
sw('#b1', '#c1', 2); s.pop('#c1p', s.S(2)); s.count('c1n', s.at(2, '마이너스'), .9, 0, -43, '', '%'); s.big(s.at(2, '마이너스')); s.pop('#c1q', s.at(2, '5월')); s.count('c1m', s.at(2, '마이너스', 1), .8, 0, -27, '', '%')
sw('#c1', '#d1', 3); s.stamp('#d1s', s.at(3, '거짓이었습니다'))
s.out('#d1', s.START + s.VO, .3); s.fade('#z1', s.START + s.VO + .05, .3)
# b1n 두 단계를 하나의 함수로: 8,400 → 11,000 → 12,600
t2 = s.at(1, '1만 2,600까지')
t1 = s.at(1, '1만 1,000')
s.html[0] = s.html[0].replace(f'<div class="tx c num" id="b1n" style="top:20px;font-size:190px;color:{Y}">8,400</div>', ''.join(f'<div class="tx c num" id="bn{k}" style="top:20px;font-size:190px;color:{Y}">{v}</div>' for k, v in enumerate(['8,400', '11,000', '12,600'])))
s.fade('#bn0', s.at(1, '8,400'), .1); s.out('#bn0', t1 - .1, .1); s.pop('#bn1', t1); s.out('#bn1', t2 - .1, .1); s.pop('#bn2', t2); s.big(t2)
s.write(); S1 = s

# ================= SHORT 2: 증권사 전망 10년 중 7번 빗나감 =================
s = Short('s2_7of10', [('s01_hook', [1]), ('s04_rule', [1]), ('s05_ten', [0, 1]), ('s07_2025', [0, 1]), ('s08_verdict1', [1, 2])],
          ['증권사 코스피 전망', '10년 채점 결과'], '나머지 판정은 본편에서')
g = ''
for i, t in enumerate(TB):
    bad = t['up'] or t['dn']; c = R if bad else G; x, y = 60 + (i % 4) * 243, 150 + (i // 4) * 245
    if i >= 8: x += 243
    g += f'<div class="pn" id="{"kb" if bad else "kg"}_{i}" style="left:{x}px;top:{y}px;width:228px;height:230px;background:{c};border-color:{c}"><div class="tx c" style="width:228px;top:16px;font-size:52px;color:#08121F">{t["y"]}</div><div class="tx c" style="width:228px;top:76px;font-size:110px;color:#08121F">{"✕" if bad else "✓"}</div></div>'
b2 = (60, 330, 960, 640, 2100, 4400); yy = b2[1] + b2[3] - b2[3] * (3206 - b2[4]) / (b2[5] - b2[4])
h = f'''<div class="g" id="a2">
 <div class="tx c" style="top:150px;font-size:80px;color:{MU}">전문가 말이니까</div>
 <div class="tx c" id="a2t" style="top:330px;font-size:170px;color:{Y}">믿어도 될까?</div>
 <div class="tx c" style="top:640px;font-size:260px">🤔</div>
</div>
<div class="g" id="b2">
 <div class="tx c" style="top:150px;font-size:80px">가장 낮은 전망</div>
 <div class="tx c" style="top:290px;font-size:130px;color:{MU}">~</div>
 <div class="tx c" id="b2h" style="top:470px;font-size:80px">가장 높은 전망</div>
 <div class="stamp" id="b2s" style="left:190px;top:700px;width:700px;color:{G};border-color:{G};font-size:104px;transform:rotate(-4deg)">전부 정답 ✓</div>
</div>
<div class="g" id="c2"><div class="tx c" style="top:30px;font-size:76px">그런데도 10년 중 <span style="color:{R}">7년 ✕</span></div>{g}</div>
<div class="g" id="d2">
 <div class="tx c num" id="d2y" style="top:360px;font-size:230px;color:{Y}">2025년</div>
 <div class="tx c num" id="d2n" style="top:20px;font-size:200px;color:{G}">3,206</div>
 <div class="tx c" id="d2l" style="top:245px;font-size:48px;color:{MU};font-weight:600">2025년 실제 코스피</div>
 <svg width="1080" height="1054" style="position:absolute;left:0;top:0"><line id="tp2" x1="60" y1="{yy:.0f}" x2="1020" y2="{yy:.0f}" stroke="{Y}" stroke-width="9" stroke-dasharray="26 16"/><path id="ln2" d="{path(Y25, *b2)}" stroke="{G}" stroke-width="11" fill="none" pathLength="1" stroke-linejoin="round"/></svg>
 <div class="tx" id="d2t" style="left:70px;top:{yy-80:.0f}px;font-size:54px;color:{Y}">가장 높은 전망 3,206</div>
</div>
<div class="g" id="e2">
 <div class="tx c" style="top:120px;font-size:84px">전망은 대체로 맞는다?</div>
 <svg width="330" height="330" viewBox="0 0 100 100" style="position:absolute;left:375px;top:330px"><path d="M14 14L86 86M86 14L14 86" stroke="{R}" stroke-width="20" stroke-linecap="round"/></svg>
 <div class="stamp" id="e2s" style="left:165px;top:760px;width:750px;color:{R};border-color:{R};font-size:110px;transform:rotate(-5deg)">거짓에 가까움</div>
</div>
{endcard('z2', '전망 숫자에 숨은 규칙은?', '증권사 전망 편 · 관련 동영상')}'''
s.html.append(h)
s.fade('#a2', 0, .01); s.pop('#a2t', s.at(0, '믿고'))
sw('#a2', '#b2', 1); s.up('#b2h', s.at(1, '가장 높은')); s.stamp('#b2s', s.at(1, '전부'))
sw('#b2', '#c2', 2)
for sel, t0, st in (('[id^=kb_]', s.at(2, '10년'), .22),): s.A(f'tl.fromTo("{sel}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.22,stagger:{st},immediateRender:false}},{t0});'); s.A(f'tl.set("{sel}",{{opacity:0}},0);')
s.big(s.at(2, '벗어났어요'))
for i, y in [(2, '2019년'), (6, '2023년'), (7, '2024년')]: s.pop(f'#kg_{i}', s.at(2, y))
sw('#c2', '#d2', 3); s.pop('#d2y', s.S(3)); s.out('#d2y', s.at(3, '가장') - .2, .2); s.up('#d2l', s.at(3, '가장')); s.fade('#tp2', s.at(3, '가장')); s.up('#d2t', s.at(3, '가장')); s.draw('#ln2', s.at(3, '실제'), 1.9); s.count('d2n', s.at(3, '실제') + .8, 1.2, 3206, 4221); s.big(s.at(3, '4,221까지'))
s.fade('#d2n', s.at(3, '실제') + .4, .2)
sw('#d2', '#e2', 4); s.stamp('#e2s', s.at(4, '거짓에'))
s.out('#e2', s.START + s.VO, .3); s.fade('#z2', s.START + s.VO + .05, .3)
s.write(); S2 = s
if len(sys.argv) > 1 and sys.argv[1] == 'mix':
    for x in (S1, S2): mix(x)
    print('mixed')
