exec(open('/mnt/project-files/stock/ep8_darvas/tools/shorts_head8.py').read())
_sf = subfix
def subfix(x): return _sf(x).replace('세 배', '세\u00a0배')
def bookcov(s=260):
    return (f'<svg viewBox="0 0 180 250" width="{s}" height="{s*1.39:.0f}"><rect x="6" y="6" width="168" height="238" rx="8" fill="#F2EBDD" stroke="{Y}" stroke-width="5"/>'
            f'<rect x="6" y="6" width="20" height="238" fill="{Y}"/>'
            f'<text x="100" y="62" font-size="17" font-weight="600" fill="#3A3226" text-anchor="middle" font-family="Pretendard">HOW I MADE</text>'
            f'<text x="100" y="112" font-size="25" font-weight="800" fill="#1F7A4A" text-anchor="middle" font-family="Pretendard">$2,000,000</text>'
            f'<text x="100" y="148" font-size="13" font-weight="600" fill="#3A3226" text-anchor="middle" font-family="Pretendard">IN THE STOCK MARKET</text>'
            f'<text x="100" y="214" font-size="13" font-weight="800" fill="#3A3226" text-anchor="middle" font-family="Pretendard">NICOLAS DARVAS · 1960</text></svg>')

# ================= SHORT 1: 200만 달러 vs 21만 6천 달러 =================
s = Short('s1_216k', [('s00_cold', [0, 1, 2]), ('s07_verdict1', [3, 4, 5]), ('s07_verdict1', [6]), ('s09_twist', [1, 2])],
          ['200만 달러 벌었다는 책', '검찰이 확인한 돈은?'], '그 방법, 코스피에 돌려 보니?')
h = f'''<div class="g" id="a1">
 <div style="position:absolute;left:370px;top:40px">{bookcov(340)}</div>
 <div class="tx c num" id="a1n" style="top:560px;font-size:190px;color:{G}">$0</div>
 <div class="tx c" id="a1s" style="top:800px;font-size:64px;color:{MU};font-weight:600">미국에서 12만 부</div>
</div>
<div class="g" id="b1">
 <div class="tx c" id="b1t" style="top:120px;font-size:70px;color:{MU};font-weight:600">뉴욕주 검찰 확인</div>
 <div class="tx c num" id="b1n" style="top:260px;font-size:230px;color:{R}">$0</div>
 <div class="tx c" id="b1x" style="top:600px;font-size:84px;color:{TX}"><span style="text-decoration:line-through;color:{MU}">$2,000,000</span></div>
</div>
<div class="g" id="c1">
 <div class="tx c" style="top:110px;font-size:64px;color:{MU};font-weight:600">타임지(1960)</div>
 <div class="pn" id="c1a" style="left:80px;top:250px;width:920px;height:150px;border-color:{Y}"><div class="tx c" style="width:920px;top:38px;font-size:68px">맨해튼 계좌 ?</div></div>
 <div class="pn" id="c1b" style="left:80px;top:440px;width:920px;height:150px;border-color:{Y}"><div class="tx c" style="width:920px;top:38px;font-size:68px">파나마 계좌 ?</div></div>
 <div class="pn" id="c1c" style="left:80px;top:630px;width:920px;height:150px;border-color:{Y}"><div class="tx c" style="width:920px;top:38px;font-size:68px">스위스 계좌 ?</div></div>
 <div class="stamp" id="c1s" style="left:150px;top:380px;width:780px;color:{R};border-color:{R};font-size:130px;transform:rotate(-6deg)">확인 안 됨</div>
</div>
<div class="g" id="d1">
 <div class="tx" style="left:70px;top:150px;font-size:56px;color:{MU};font-weight:600">시작</div><div class="bar" id="d1a" style="left:70px;top:230px;width:{940*37/216:.0f}px;height:90px;background:{B}"></div>
 <div class="tx num" style="left:{110 + 940*37/216:.0f}px;top:236px;font-size:70px">$37,000</div>
 <div class="tx" style="left:70px;top:420px;font-size:56px;color:{MU};font-weight:600">검찰 확인</div><div class="bar" id="d1b" style="left:70px;top:500px;width:940px;height:90px;background:{Y}"></div>
 <div class="tx c num" id="d1n" style="top:660px;font-size:200px;color:{Y}">약 6배</div>
</div>
{endcard('z1', '그 방법, 코스피에 돌려 보니?', '니콜라스 다바스 편 · 관련 동영상')}'''
s.html.append(h)
s.fade('#a1', 0, 0.01); s.count('a1n', 0.1, 1.4, 0, 2000000, '$', ''); s.big(0.2); s.up('#a1s', s.at(0, '12만'))
s.out('#a1', s.at(0, '그런데') - 0.25, 0.25); s.fade('#b1', s.at(0, '그런데') - 0.05, 0.01); s.up('#b1t', s.at(0, '그런데'))
s.pop('#b1n', s.at(0, '확인되는')); s.count('b1n', s.at(0, '확인되는'), 1.0, 0, 216000, '$', ''); s.big(s.at(0, '21만')); s.fade('#b1x', s.at(0, '21만'), 0.4)
s.out('#b1', s.S(1) - 0.25, 0.25); s.fade('#c1', s.S(1) - 0.05, 0.01)
s.up('#c1a', s.at(1, '맨해튼,')); s.up('#c1b', s.at(1, '파나마,')); s.up('#c1c', s.at(1, '스위스'))
s.stamp('#c1s', s.at(2, '확인 안'))
s.out('#c1', s.S(3) - 0.25, 0.25); s.fade('#d1', s.S(3) - 0.05, 0.01)
s.grow('#d1a', s.S(3) + 0.1, 0.5); s.grow('#d1b', s.at(3, '3만'), 0.8); s.pop('#d1n', s.at(3, '여섯')); s.big(s.at(3, '여섯'))
s.out('#d1', s.START + s.VO, 0.3); s.fade('#z1', s.START + s.VO + 0.05, 0.3)
s.write(); S1 = s

# ================= SHORT 2: 올해 +56%, 29년은? =================
s = Short('s2_56', [('s01_hook', [0, 1]), ('s01_hook', [2]), ('s12_crash', [1]), ('s15_result', [0, 1, 2, 3])],
          ['코스피 +17% 때', '이 규칙은 +56%'], '왜 졌을까? 답은 본편에서')
L = CD['long']
pb = [(r[0], r[1]) for r in L]; pr = [(r[0], r[2]) for r in L]
cx, cy, cw, ch = 70, 120, 940, 560
h = f'''<div class="g" id="a2">
 <svg width="1080" height="1054" style="position:absolute;left:0;top:0">
  <rect id="a2r" x="300" y="300" width="420" height="230" fill="rgba(255,210,60,.10)" stroke="{Y}" stroke-width="7" stroke-dasharray="18 12"/>
  <path id="a2p" d="M60 860 L200 700 L300 380 L380 520 L460 330 L540 500 L620 340 L700 420 L780 180 L900 90 L1020 40" stroke="{TX}" stroke-width="10" fill="none" stroke-linejoin="round" pathLength="1"/></svg>
 <div class="tx" id="a2b" style="left:740px;top:240px;font-size:60px;color:{G}">뚫으면 산다</div>
 <div class="tx" id="a2s" style="left:330px;top:570px;font-size:60px;color:{R}">떨어지면 판다</div>
 <div class="tx c" style="top:900px;font-size:60px;color:{MU};font-weight:600">다바스 박스 이론</div>
</div>
<div class="g" id="b2">
 <div class="tx c" style="top:80px;font-size:60px;color:{MU};font-weight:600">2026년 코스피</div>
 <div class="pn" id="b2a" style="left:70px;top:200px;width:450px;height:460px;border-color:{B}"><div class="tx c" style="width:450px;top:50px;font-size:54px;color:{MU};font-weight:600">코스피</div><div class="tx c num" id="b2an" style="width:450px;top:170px;font-size:150px;color:{B}">0%</div></div>
 <div class="pn" id="b2b" style="left:560px;top:200px;width:450px;height:460px;border-color:{Y};background:rgba(255,210,60,.08)"><div class="tx c" style="width:450px;top:50px;font-size:54px;color:{MU};font-weight:600">박스 규칙</div><div class="tx c num" id="b2bn" style="width:450px;top:170px;font-size:150px;color:{Y}">0%</div></div>
</div>
<div class="g" id="c2">
 <div class="tx c" style="top:110px;font-size:64px;color:{MU};font-weight:600">닷컴 폭락 2000~01</div>
 <div class="tx" style="left:90px;top:300px;font-size:64px;color:{B}">코스피</div><div class="tx num" id="c2a" style="left:520px;top:270px;font-size:140px;color:{B}">−56%</div>
 <div class="tx" style="left:90px;top:560px;font-size:64px;color:{Y}">박스 규칙</div><div class="tx num" id="c2b" style="left:520px;top:530px;font-size:140px;color:{Y}">0%</div>
</div>
<div class="g" id="d2">
 <svg width="1080" height="1054" style="position:absolute;left:0;top:0"><line x1="{cx}" y1="{cy+ch}" x2="{cx+cw}" y2="{cy+ch}" stroke="#2A3A55" stroke-width="3"/>
  <path id="d2p" d="{path(pb, cx, cy, cw, ch, 0.35, 14, True)}" pathLength="1" stroke="{B}" stroke-width="7" fill="none"/>
  <path id="d2q" d="{path(pr, cx, cy, cw, ch, 0.35, 14, True)}" pathLength="1" stroke="{Y}" stroke-width="8" fill="none"/></svg>
 <div class="tx c" id="d2t" style="top:20px;font-size:56px;color:{MU};font-weight:600">29년 · 1억 원으로 시작</div>
 <div class="tx num" id="d2a" style="left:80px;top:740px;font-size:110px;color:{B}">12.79억</div>
 <div class="tx num" id="d2b" style="left:620px;top:740px;font-size:110px;color:{Y}">1.98억</div>
 <div class="stamp" id="d2s" style="left:190px;top:300px;width:700px;color:{R};border-color:{R};font-size:110px;transform:rotate(-6deg)">6배 넘게 짐</div>
</div>
{endcard('z2', '왜 졌을까?', '니콜라스 다바스 편 · 관련 동영상')}'''
s.html.append(h)
s.fade('#a2', 0, 0.01); s.draw('#a2p', 0.1, 3.5); s.fade('#a2r', s.at(0, '박스'), 0.4)
s.pop('#a2b', s.at(0, '뚫고')); s.pop('#a2s', s.at(0, '떨어지면'))
s.out('#a2', s.S(1) - 0.25, 0.25); s.fade('#b2', s.S(1) - 0.05, 0.01)
s.pop('#b2a', s.at(1, '코스피가')); s.count('b2an', s.at(1, '코스피가'), 0.8, 0, 17, '+', '%')
s.pop('#b2b', s.at(1, '56퍼센트를')); s.count('b2bn', s.at(1, '56퍼센트를'), 0.8, 0, 56, '+', '%'); s.big(s.at(1, '56퍼센트를'))
s.out('#b2', s.S(2) - 0.25, 0.25); s.fade('#c2', s.S(2) - 0.05, 0.01)
s.pop('#c2a', s.at(2, '코스피는')); s.pop('#c2b', s.at(2, '규칙은'))
s.out('#c2', s.S(3) - 0.25, 0.25); s.fade('#d2', s.S(3) - 0.05, 0.01); s.up('#d2t', s.S(3))
s.draw('#d2p', s.S(3) + 0.2, 2.5); s.draw('#d2q', s.S(3) + 0.2, 2.5)
s.pop('#d2a', s.at(3, '12억')); s.pop('#d2b', s.at(3, '박스')); s.stamp('#d2s', s.at(3, '여섯'))
s.out('#d2', s.START + s.VO, 0.3); s.fade('#z2', s.START + s.VO + 0.05, 0.3)
s.write(); S2 = s

if len(sys.argv) > 1 and sys.argv[1] == 'mix':
    for x in (S1, S2): mix(x)
    print('mixed')
