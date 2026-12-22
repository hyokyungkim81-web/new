exec(open('/mnt/project-files/stock/ep11_dca/tools/shorts_head11.py').read())
YY = CD['yearly']; M26 = CD['m26']

# ================= SHORT 1: 올해 매달 산 사람 −16.6% =================
s = Short('s1_166', [('s00_cold', [0, 1]), ('s07_2026why', [0, 1]), ('s09_loss11', [0, 1]), ('s10_verdict1', [1, 2])],
          ['적립식이면 무조건 번다?', '올해 코스피로 확인'], '나머지 판정은 본편에서')
cells = ''
for i, (d, v) in enumerate(M26):
    r = (5064.32 / v - 1) * 100; col = G if r > 0 else R
    c, rr = i % 4, i // 4
    cells += (f'<div class="pn" id="m1_{i}" style="left:{70 + c*240}px;top:{200 + rr*230}px;width:220px;height:210px;background:{col};border-color:{col}">'
              f'<div class="tx" style="left:0;width:220px;text-align:center;top:24px;font-size:44px;color:#08121F;font-weight:600">{int(d[5:7])}월</div>'
              f'<div class="tx num" style="left:0;width:220px;text-align:center;top:92px;font-size:72px;color:#08121F;text-shadow:none">{r:+.0f}%</div></div>')
L = [d for d in YY if d['y'] < 2026]
grid = ''
for i, d in enumerate(L):
    c, rr = i % 6, i // 6
    col = G if d['dca1'] > 0 else R
    grid += (f'<div class="pn" id="q1_{i}" style="left:{90 + c*155}px;top:{150 + rr*140}px;width:140px;height:128px;background:{col};border-color:{col}">'
             f'<div class="tx" style="left:0;width:140px;text-align:center;top:38px;font-size:52px;color:#08121F">{str(d["y"])[2:]}</div></div>')
h = f'''<div class="g" id="a1">
 <div class="pn" id="a1p" style="left:90px;top:80px;width:900px;height:400px;border-color:{R};background:rgba(255,90,90,.08)"><div class="tx c" style="width:900px;top:40px;font-size:64px">📅 매달 나눠 산 사람</div><div class="tx c num" id="a1n" style="width:900px;top:150px;font-size:190px;color:{R}">0%</div></div>
 <div class="pn" id="a1q" style="left:90px;top:540px;width:900px;height:400px;border-color:{G};background:rgba(56,217,138,.08)"><div class="tx c" style="width:900px;top:40px;font-size:64px">💰 1월에 한 번에</div><div class="tx c num" id="a1m" style="width:900px;top:150px;font-size:190px;color:{G}">0%</div></div>
</div>
<div class="g" id="b1">
 <div class="tx c" style="top:60px;font-size:68px;color:{MU};font-weight:600">달마다 산 값 → 지금 수익률</div>
 {cells}
 <div class="tx c" id="b1t" style="top:900px;font-size:80px">12번 중 <span style="color:{R}">9번</span> 비싸게</div>
</div>
<div class="g" id="c1">
 <div class="tx c" style="top:40px;font-size:66px">1월 시작 1년 적립 · 29번</div>
 {grid}
 <div class="tx c num" id="c1n" style="top:880px;font-size:100px;color:{R}">11번 손실</div>
</div>
<div class="g" id="d1">
 <div class="tx c" style="top:120px;font-size:84px">적립식이면 무조건 번다?</div>
 <div class="tx c" style="top:300px;font-size:330px;color:{R}">✕</div>
 <div class="stamp" id="d1s" style="left:290px;top:760px;width:500px;color:{R};border-color:{R};font-size:130px;transform:rotate(-5deg)">거짓</div>
</div>
{endcard('z1', '그럼 몇 년을 해야 안전할까?')}'''
s.html.append(h)
s.fade('#a1', 0, 0.01); s.pop('#a1p', 0.2); s.count('a1n', s.at(0, '마이너스'), 0.9, 0, -16.6, '', '%', 1); s.big(s.at(0, '마이너스'))
s.pop('#a1q', s.at(0, '그런데')); s.count('a1m', s.at(0, '플러스'), 0.9, 0, 17.5, '+', '%', 1); s.big(s.at(0, '플러스'))
s.out('#a1', s.S(1) - 0.25, 0.25); s.fade('#b1', s.S(1) - 0.05, 0.01)
s.A(f'tl.fromTo("[id^=m1_]",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.22,stagger:.07,immediateRender:false}},{s.S(1)});')
s.up('#b1t', s.at(1, '6월')); s.big(s.at(1, '6월'))
s.out('#b1', s.S(2) - 0.25, 0.25); s.fade('#c1', s.S(2) - 0.05, 0.01)
s.A(f'tl.fromTo("[id^=q1_]",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.2,stagger:.05,immediateRender:false}},{s.S(2)});')
s.pop('#c1n', s.at(2, '11번')); s.big(s.at(2, '11번'))
s.out('#c1', s.S(3) - 0.25, 0.25); s.fade('#d1', s.S(3) - 0.05, 0.01); s.stamp('#d1s', s.at(3, '거짓입니다'))
s.out('#d1', s.START + s.VO, 0.3); s.fade('#z1', s.START + s.VO + 0.05, 0.3)
s.write(); S1 = s

# ================= SHORT 2: 9년 부었는데 −29% =================
s = Short('s2_29', [('s12_long_q', [1]), ('s13_long_a', [0, 1]), ('s14_boxpi', [1, 2]), ('s15_verdict2', [2, 3])],
          ['적립식, 오래 하면', '무조건 번다?'], '나머지 판정은 본편에서')
rates = [('1년', 38), ('3년', 28), ('5년', 13), ('10년', 2), ('20년', 0)]
bars = ''.join(f'<div class="tx" id="l2_{i}" style="left:70px;top:{170 + i*150}px;font-size:64px">{y}</div>'
               f'<div class="bar" id="b2_{i}" style="left:270px;top:{178 + i*150}px;width:{max(r*15, 8)}px;height:80px;background:{R if r > 5 else (Y if r else G)}"></div>'
               f'<div class="tx num" id="v2_{i}" style="left:{300 + max(r*15, 8)}px;top:{170 + i*150}px;font-size:70px">{r}%</div>' for i, (y, r) in enumerate(rates))
h = f'''<div class="g" id="a2">
 <div class="tx c" style="top:60px;font-size:66px;color:{MU};font-weight:600">기간별 손실 확률</div>
 {bars}
</div>
<div class="g" id="b2">
 <div class="tx c" style="top:80px;font-size:72px;color:{MU};font-weight:600">2011년 1월 시작</div>
 <div class="tx c num" style="top:200px;font-size:110px">9년 · 111번 적립</div>
 <div class="tx c" style="top:380px;font-size:72px;color:{MU}">2020년 3월</div>
 <div class="tx c num" id="b2n" style="top:490px;font-size:280px;color:{R}">0%</div>
 <div class="tx c" id="b2t" style="top:860px;font-size:80px;color:{Y}">박스피 10년</div>
</div>
<div class="g" id="c2">
 <div class="tx c" style="top:120px;font-size:84px">오래 하면 번다?</div>
 <div class="stamp" id="c2s" style="left:140px;top:400px;width:800px;color:{G};border-color:{G};font-size:120px;transform:rotate(-5deg)">대체로 맞음</div>
 <div class="tx c" id="c2t" style="top:760px;font-size:72px;color:{TX}">10년도 완전한 보장은 아니다</div>
</div>
{endcard('z2', '적립식의 진짜 무기는 따로 있다')}'''
s.html.append(h)
s.fade('#a2', 0, 0.01)
s.up('#l2_0', 0.2); s.grow('#b2_0', 0.3); s.up('#v2_0', 0.5)
for i, ph in [(1, '3년이면'), (2, '5년이면'), (3, '10년은'), (4, '20년은')]:
    p = 0 if i == 1 else (1 if i >= 3 else 0)
    t = s.at(1 if False else 0, ph) if False else None
for i, (pc, ph) in enumerate([(1, '3년이면'), (1, '5년이면'), (1, '10년은'), (1, '20년은')], start=1):
    t = s.at(pc, ph); s.up(f'#l2_{i}', t); s.grow(f'#b2_{i}', t); s.up(f'#v2_{i}', t + 0.3)
s.big(s.at(1, '20년은'))
s.out('#a2', s.S(2) - 0.25, 0.25); s.fade('#b2', s.S(2) - 0.05, 0.01); s.count('b2n', s.at(2, '마이너스'), 0.9, 0, -29.3, '', '%', 1); s.big(s.at(2, '마이너스')); s.up('#b2t', s.at(2, '박스피'))
s.out('#b2', s.S(3) - 0.25, 0.25); s.fade('#c2', s.S(3) - 0.05, 0.01); s.stamp('#c2s', s.at(3, '대체로')); s.up('#c2t', s.at(3, '다만'))
s.out('#c2', s.START + s.VO, 0.3); s.fade('#z2', s.START + s.VO + 0.05, 0.3)
s.write(); S2 = s

if len(sys.argv) > 1 and sys.argv[1] == 'mix':
    for x in (S1, S2): mix(x)
    print('mixed')
