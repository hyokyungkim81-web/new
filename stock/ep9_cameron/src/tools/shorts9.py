exec(open('/mnt/project-files/stock/ep9_cameron/tools/shorts_head9.py').read())
TA = CD['tradesA']
def grid(prefix, x0, y0, sz, gap, cols):
    o = ''
    for i, tr in enumerate(TA):
        c, r = i % cols, i // cols; col = G if tr[2] > 0 else R
        o += f'<div class="pn" id="{prefix}{i}" style="left:{x0 + c*(sz+gap)}px;top:{y0 + r*(sz+gap)}px;width:{sz}px;height:{sz}px;border-radius:14px;background:{col};border-color:{col}"></div>'
    return o

# ================= SHORT 1: 승률 79%인데 7분의 1 =================
s = Short('s1_79', [('s00_cold', [0, 1]), ('s15_loss', [0, 1]), ('s16_why', [1]), ('s17_result', [1, 2, 3])],
          ['승률 79% 매매법', '29년 돌려 보니?'], '반전은 본편에서')
h = f'''<div class="g" id="a1">
 <div class="tx c num" id="a1n" style="top:60px;font-size:260px;color:{G}">0%</div>
 <div class="tx c" id="a1t" style="top:360px;font-size:70px;color:{MU};font-weight:600">RSI 30 사고 70 팔기</div>
 <div style="position:absolute;left:0;top:0">{grid('q1_', 75, 520, 86, 12, 10)}</div>
 <div class="tx c" id="a1s" style="top:880px;font-size:76px;color:{TX}">29번 중 <span style="color:{G}">23번</span> 승</div>
</div>
<div class="g" id="b1">
 <div class="tx c" style="top:110px;font-size:70px;color:{MU};font-weight:600">진 6번 평균</div>
 <div class="tx c num" id="b1n" style="top:230px;font-size:260px;color:{R}">0%</div>
 <div class="pn" id="b1c" style="left:90px;top:640px;width:900px;height:220px;border-color:{R}"><div class="tx c" style="width:900px;top:30px;font-size:60px;color:{MU};font-weight:600">이유</div><div class="tx c" style="width:900px;top:110px;font-size:80px;color:{TX}">손절이 없다</div></div>
</div>
<div class="g" id="c1">
 <div class="tx c" style="top:80px;font-size:64px;color:{MU};font-weight:600">1억 원 · 29년 뒤</div>
 <div class="tx" style="left:70px;top:230px;font-size:60px;color:{Y}">RSI 규칙</div><div class="bar" id="c1a" style="left:70px;top:320px;width:{940*1.91/12.79:.0f}px;height:100px;background:{Y}"></div>
 <div class="tx num" id="c1an" style="left:{110 + 940*1.91/12.79:.0f}px;top:326px;font-size:80px;color:{Y}">1.91억</div>
 <div class="tx" style="left:70px;top:480px;font-size:60px;color:{B}">그냥 들고 있기</div><div class="bar" id="c1b" style="left:70px;top:570px;width:940px;height:100px;background:{B}"></div>
 <div class="tx num" id="c1bn" style="left:560px;top:680px;font-size:100px;color:{B}">12.79억</div>
 <div class="stamp" id="c1s" style="left:160px;top:850px;width:760px;color:{R};border-color:{R};font-size:110px;transform:rotate(-5deg)">7분의 1</div>
</div>
{endcard('z1', 'RSI를 거꾸로 쓰면?', '로스 카메론 편 · 관련 동영상')}'''
s.html.append(h)
s.fade('#a1', 0, 0.01); s.count('a1n', 0.1, 1.2, 0, 79, '', '%'); s.big(0.2); s.up('#a1t', s.at(0, '열'))
s.A(f'tl.fromTo("[id^=q1_]",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.25,stagger:.05,immediateRender:false}},{s.at(0, "코스피에")});')
s.up('#a1s', s.at(0, '23번을'))
s.out('#a1', s.S(1) - 0.25, 0.25); s.fade('#b1', s.S(1) - 0.05, 0.01)
s.count('b1n', s.at(1, '평균'), 0.9, 0, -15.1, '', '%', 1); s.big(s.at(1, '평균')); s.pop('#b1c', s.S(2))
s.out('#b1', s.S(3) - 0.25, 0.25); s.fade('#c1', s.S(3) - 0.05, 0.01)
s.grow('#c1a', s.S(3) + 0.1, 0.6); s.pop('#c1an', s.at(3, '1억 9,100만')); s.grow('#c1b', s.at(3, '그냥'), 0.9); s.pop('#c1bn', s.at(3, '12억'))
s.stamp('#c1s', s.at(3, '7분의'))
s.out('#c1', s.START + s.VO, 0.3); s.fade('#z1', s.START + s.VO + 0.05, 0.3)
s.write(); S1 = s

# ================= SHORT 2: $583 → 100만 달러 강의, 배운 사람은? =================
s = Short('s2_74', [('s05_claim', [1]), ('s07_ftc', [0]), ('s08_verdict1', [1, 2]), ('s08_verdict1', [4, 5])],
          ['583달러 → 100만 달러', '배운 사람들은?'], 'RSI 규칙 29년 결과는 본편에서')
C = 2 * math.pi * 230
h = f'''<div class="g" id="a2">
 <div class="pn" id="a2p" style="left:90px;top:160px;width:900px;height:560px;border-color:{Y};background:rgba(255,210,60,.07)">
  <div class="tx c" style="width:900px;top:50px;font-size:52px;color:{MU};font-weight:600">광고 문구</div>
  <div class="tx c num" style="width:900px;top:160px;font-size:130px;color:{TX}">$583</div>
  <div class="tx c" style="width:900px;top:300px;font-size:80px;color:{Y}">↓</div>
  <div class="tx c num" style="width:900px;top:390px;font-size:110px;color:{G}">$1,000,000+</div></div>
 <div class="tx c" id="a2s" style="top:800px;font-size:56px;color:{MU};font-weight:600">"이 전략을 배우세요"</div>
</div>
<div class="g" id="b2">
 <div class="pn" id="b2d" style="left:140px;top:120px;width:800px;height:700px;background:#F4F5F8;border-color:#D0D4DD;transform:rotate(-1.5deg)">
  <div class="tx" style="left:50px;top:50px;font-size:46px;color:#1B2230">FTC v. Warrior Trading</div><div class="tx" style="left:50px;top:120px;font-size:36px;color:#5A6273;font-weight:600">미국 연방거래위원회 · 2022년 4월</div>
  {''.join(f'<div style="position:absolute;left:50px;top:{220 + i*56}px;width:{680 - (i%3)*120}px;height:18px;border-radius:9px;background:#C9CED8"></div>' for i in range(8))}</div>
 <div class="stamp" id="b2s" style="left:150px;top:520px;width:780px;color:{R};border-color:{R};font-size:96px;transform:rotate(-7deg)">과장 광고 고소</div>
</div>
<div class="g" id="c2">
 <div class="tx c" style="top:40px;font-size:60px;color:{MU};font-weight:600">모의 투자 계좌</div>
 <svg width="600" height="600" style="position:absolute;left:240px;top:150px"><circle cx="300" cy="300" r="230" stroke="#2A3A55" stroke-width="80" fill="none"/>
  <circle id="c2d" cx="300" cy="300" r="230" stroke="{R}" stroke-width="80" fill="none" stroke-dasharray="{C*0.74:.1f} {C:.1f}" transform="rotate(-90 300 300)"/></svg>
 <div class="tx c num" id="c2n" style="top:370px;font-size:150px;color:{R}">0%</div>
 <div class="tx c" style="top:800px;font-size:70px;color:{TX}">돈을 잃음</div>
</div>
<div class="g" id="d2">
 <div class="pn" id="d2p" style="left:90px;top:120px;width:900px;height:300px;border-color:{G}"><div class="tx c" style="width:900px;top:40px;font-size:54px;color:{MU};font-weight:600">합의 · 고객 환불</div><div class="tx c num" style="width:900px;top:120px;font-size:120px;color:{G}">$3,000,000</div></div>
 <div class="stamp" id="d2s" style="left:110px;top:560px;width:860px;color:{R};border-color:{R};font-size:110px;transform:rotate(-5deg)">거짓에 가까움</div>
</div>
{endcard('z2', '"로스 카메론 RSI", 진짜일까?', '로스 카메론 편 · 관련 동영상')}'''
s.html.append(h)
s.fade('#a2', 0, 0.01); s.pop('#a2p', 0.1); s.up('#a2s', s.at(0, '전략을'))
s.out('#a2', s.S(1) - 0.25, 0.25); s.fade('#b2', s.S(1) - 0.05, 0.01); s.pop('#b2d', s.S(1)); s.stamp('#b2s', s.at(1, '고소했어요'))
s.out('#b2', s.S(2) - 0.25, 0.25); s.fade('#c2', s.S(2) - 0.05, 0.01)
s.A(f'tl.set("#c2d",{{strokeDashoffset:{C*0.74:.1f}}},0);')
s.A(f'tl.fromTo("#c2d",{{strokeDashoffset:{C*0.74:.1f}}},{{strokeDashoffset:0,duration:1.2,ease:"power2.out",immediateRender:false}},{s.at(2, "74퍼센트가")});')
s.count('c2n', s.at(2, '74퍼센트가'), 1.2, 0, 74, '', '%'); s.big(s.at(2, '74퍼센트가'))
s.out('#c2', s.S(3) - 0.25, 0.25); s.fade('#d2', s.S(3) - 0.05, 0.01); s.pop('#d2p', s.S(3)); s.stamp('#d2s', s.at(3, '거짓에'))
s.out('#d2', s.START + s.VO, 0.3); s.fade('#z2', s.START + s.VO + 0.05, 0.3)
s.write(); S2 = s

if len(sys.argv) > 1 and sys.argv[1] == 'mix':
    for x in (S1, S2): mix(x)
    print('mixed')
