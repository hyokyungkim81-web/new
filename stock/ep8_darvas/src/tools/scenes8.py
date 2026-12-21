# ======================= SCENES (8편 니콜라스 다바스 박스 이론) =======================
import math
TR = CD['trades']
def axis(cx, cy, cw, ch): return f'<line x1="{cx}" y1="{cy+ch}" x2="{cx+cw}" y2="{cy+ch}" stroke="#2A3A55" stroke-width="2"/>'
def legend(x, y, id_, a='그냥 들고 있기', b='다바스 박스 규칙', cb=B, cy_=Y):
    return f'<div class="tx" id="{id_}" style="left:{x}px;top:{y}px;font-size:34px;color:{MU};font-weight:600"><span style="color:{cb}">━ {a}</span>   <span style="color:{cy_}">━ {b}</span></div>'
def hbar(id_, x, y, w, col, h=46):
    return f'<div class="bar" id="{id_}" style="left:{x}px;top:{y}px;width:{w:.0f}px;height:{h}px;background:{col}"></div>'
def grow(sel, t, d=0.7, stg=0.0):
    A(f'tl.fromTo("{sel}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.out",stagger:{stg},immediateRender:false}},{t});')
    sfx.append(('sfx_001.mp3', t, 0.25))
def growy(sel, t, d=0.6, stg=0.0):
    A(f'tl.fromTo("{sel}",{{scaleY:0}},{{scaleY:1,duration:{d},ease:"power2.out",stagger:{stg},immediateRender:false}},{t});')
def dancer(col=TX, s=220):
    return (f'<svg viewBox="0 0 120 200" width="{s*0.6:.0f}" height="{s}"><circle cx="62" cy="22" r="14" fill="{col}"/>'
            f'<path d="M60 38 L56 100 L30 170 M56 100 L84 160 L110 150 M60 50 L20 30 M60 50 L100 70" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
def bookcov(s=260):
    return (f'<svg viewBox="0 0 180 250" width="{s}" height="{s*1.39:.0f}"><rect x="6" y="6" width="168" height="238" rx="8" fill="#F2EBDD" stroke="{Y}" stroke-width="5"/>'
            f'<rect x="6" y="6" width="20" height="238" fill="{Y}"/>'
            f'<text x="100" y="62" font-size="17" font-weight="600" fill="#3A3226" text-anchor="middle" font-family="Pretendard">HOW I MADE</text>'
            f'<text x="100" y="112" font-size="25" font-weight="800" fill="#1F7A4A" text-anchor="middle" font-family="Pretendard">$2,000,000</text>'
            f'<text x="100" y="148" font-size="13" font-weight="600" fill="#3A3226" text-anchor="middle" font-family="Pretendard">IN THE STOCK MARKET</text>'
            f'<text x="100" y="214" font-size="13" font-weight="800" fill="#3A3226" text-anchor="middle" font-family="Pretendard">NICOLAS DARVAS · 1960</text></svg>')
def tele(lines, w=760, h=330, id_='', x=0, y=0, rot=-2):
    inner = ''.join(f'<div class="tx" id="{id_}l{i}" style="left:46px;top:{96 + i*70}px;font-size:52px;color:#1A1712;font-family:monospace;font-weight:800">{t}</div>' for i, t in enumerate(lines))
    return (f'<div class="pn" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#F3E7B8;border-color:#C9B470;transform:rotate({rot}deg)">'
            f'<div class="tx" style="left:46px;top:26px;font-size:34px;color:#5A4A1E;font-weight:800;letter-spacing:.2em">TELEGRAM · 전보</div>{inner}</div>')

# 1 s00 cold -------------------------------------------
n = 1
h = f'''
<div id="bk1" style="position:absolute;left:250px;top:170px">{bookcov(290)}</div>
<div class="tx" id="t1a" style="left:640px;top:200px;font-size:48px;color:{MU};font-weight:600">벌었다고 쓴 돈 · 미국에서 12만 부</div>
<div class="tx num" id="n1a" style="left:640px;top:260px;font-size:150px;color:{G}">$0</div>
<div class="pn" id="d1" style="left:640px;top:470px;width:1040px;height:250px;border-color:{R};background:rgba(255,90,90,.07)">
 <div class="tx" style="left:46px;top:30px;font-size:40px;color:{MU};font-weight:600">뉴욕주 검찰 · 1960년 12월</div>
 <div class="tx" style="left:46px;top:110px;font-size:48px;color:{TX}">확인되는 이익</div><div class="tx num" id="n1d" style="left:420px;top:90px;font-size:100px;color:{R}">$0</div></div>
<div class="chip" id="c1" style="left:50%;top:790px;transform:translateX(-50%);font-size:52px;border-color:{Y};color:{Y}">춤추던 무용수, 니콜라스 다바스</div>'''
scenes.append((n, h))
pop('#bk1', S(1) + 0.1); up('#t1a', at(1, '200만')); count('n1a', at(1, '200만'), 1.4, 0, 2000000, '$', ''); big(at(1, '200만'))
pop('#d1', at(1, '그런데')); count('n1d', at(1, '확인되는'), 1.0, 0, 216000, '$', '')
pop('#c1', at(1, '춤추던'))

# 2 s01 hook -------------------------------------------
n = 2
h = f'''
<svg id="bx2" width="900" height="380" style="position:absolute;left:510px;top:90px">
 <rect id="bx2r" x="250" y="110" width="330" height="150" fill="rgba(255,210,60,.08)" stroke="{Y}" stroke-width="5" stroke-dasharray="14 10"/>
 <path id="bx2p" d="M20 330 L120 250 L250 140 L310 230 L380 130 L450 240 L520 150 L580 200 L640 90 L720 40 L860 10" stroke="{TX}" stroke-width="7" fill="none" stroke-linejoin="round" pathLength="1"/>
 <text x="600" y="100" font-size="34" font-weight="800" fill="{G}" font-family="Pretendard">뚫으면 산다</text>
 <text x="300" y="300" font-size="34" font-weight="800" fill="{R}" font-family="Pretendard">떨어지면 판다</text></svg>
<div class="tx" id="t2c" style="left:0;width:1920px;top:500px;font-size:42px;color:{MU};text-align:center;font-weight:600">2026년 코스피 (1월 2일 → 12월 11일)</div>
<div class="pn" id="a2" style="left:300px;top:570px;width:620px;height:290px;border-color:{B}"><div class="tx" style="left:0;width:620px;top:30px;font-size:42px;color:{MU};text-align:center;font-weight:600">코스피</div><div class="tx num" id="n2a" style="left:0;width:620px;top:100px;font-size:150px;color:{B};text-align:center">0%</div></div>
<div class="pn" id="b2" style="left:1000px;top:570px;width:620px;height:290px;border-color:{Y};background:rgba(255,210,60,.08)"><div class="tx" style="left:0;width:620px;top:30px;font-size:42px;color:{MU};text-align:center;font-weight:600">다바스 박스 규칙</div><div class="tx num" id="n2b" style="left:0;width:620px;top:100px;font-size:150px;color:{Y};text-align:center">0%</div></div>'''
scenes.append((n, h))
fade('#bx2', S(2) + 0.1); draw('#bx2p', at(2, '주가가'), 3.0)
up('#t2c', at(2, '이 규칙을')); pop('#a2', at(2, '코스피가')); count('n2a', at(2, '코스피가'), 0.9, 0, 17, '+', '%')
pop('#b2', at(2, '56퍼센트를')); count('n2b', at(2, '56퍼센트를'), 0.9, 0, 56, '+', '%'); big(at(2, '56퍼센트를'))

# 3 s02 promise ----------------------------------------
n = 3
h = f'''
<div class="tx" id="t3a" style="left:0;width:1920px;top:170px;font-size:110px;color:{TX};text-align:center">그런데 <span style="color:{Y}">29년</span> 전체로 보면?</div>
<div class="pn" id="a3" style="left:260px;top:440px;width:640px;height:300px;border-color:{G}"><div class="tx" style="left:0;width:640px;top:60px;font-size:44px;color:{MU};text-align:center;font-weight:600">전설 검증</div><div class="tx" style="left:0;width:640px;top:140px;font-size:64px;color:{G};text-align:center">200만 달러, 사실?</div></div>
<div class="pn" id="b3" style="left:1020px;top:440px;width:640px;height:300px;border-color:{Y}"><div class="tx" style="left:0;width:640px;top:60px;font-size:44px;color:{MU};text-align:center;font-weight:600">규칙 검증</div><div class="tx" style="left:0;width:640px;top:140px;font-size:58px;color:{TX};text-align:center">시장에 <span style="color:{R}">6%</span>만?</div></div>'''
scenes.append((n, h))
up('#t3a', S(3) + 0.1); pop('#a3', at(3, '끝까지')); pop('#b3', at(3, '그리고'))

# 4 s03 disclaimer -------------------------------------
n = 4
h = f'''
<div id="w4" style="position:absolute;left:880px;top:250px">{ic('warn', 160)}</div>
<div class="tx" id="t4a" style="left:0;width:1920px;top:460px;font-size:64px;color:{TX};text-align:center">종목 추천이 아닙니다</div>
<div class="tx" id="t4b" style="left:0;width:1920px;top:570px;font-size:44px;color:{MU};text-align:center;font-weight:600">투자 판단은 본인 몫 · 과거 결과가 미래를 보장하지 않습니다</div>'''
scenes.append((n, h))
pop('#w4', S(4) + 0.1); up('#t4a', at(4, '이 영상은')); up('#t4b', at(4, '투자'))

# 5 s04 who — 보완① 무대 실루엣 + 연표 ---------------------
n = 5
h = f'''
{header(5, '니콜라스 다바스는 누구?')}
<div class="pn" id="st5" style="left:180px;top:290px;width:560px;height:560px;background:radial-gradient(ellipse at 50% 10%, rgba(255,230,160,.35) 0%, rgba(255,230,160,.05) 55%, rgba(0,0,0,0) 70%);border-color:rgba(255,230,160,.3)">
 <div id="dc5" style="position:absolute;left:200px;top:120px">{dancer('#F5E6C0', 330)}</div></div>
<div class="pn" id="tl5" style="left:820px;top:290px;width:920px;height:560px">
 <div class="tx" id="y5a" style="left:50px;top:50px;font-size:54px;color:{MU}">1920 <span style="color:{TX};font-size:46px">헝가리 출생</span></div>
 <div class="tx" id="y5b" style="left:50px;top:190px;font-size:54px;color:{MU}">1943 <span style="color:{TX};font-size:46px">23살, 가짜 출국 비자 + <span style="color:{Y}">£50</span></span></div>
 <div class="tx" id="y5c" style="left:250px;top:265px;font-size:40px;color:{MU};font-weight:600">→ 이스탄불로 탈출</div>
 <div class="tx" id="y5d" style="left:50px;top:400px;font-size:54px;color:{MU}">이후 <span style="color:{TX};font-size:46px">이복누이와 세계 투어 댄서</span></div></div>'''
scenes.append((n, h))
up('#h5', S(5) + 0.1); up('#y5a', at(5, '1920년')); up('#y5b', at(5, '1943년,')); up('#y5c', at(5, '이스탄불로'))
pop('#st5', at(5, '그 뒤')); up('#y5d', at(5, '이복누이와'))

# 6 s05 telegram — 보완① 전보 타자 ------------------------
n = 6
cities = [('뉴욕', 520, 300), ('파리', 930, 250), ('카이로', 1050, 380), ('홍콩', 1460, 360), ('도쿄', 1560, 300)]
cdots = ''.join(f'<div class="tx" id="cy6_{i}" style="left:{x}px;top:{y}px;font-size:32px;color:{TX};font-weight:600"><span class="dot" style="background:{Y};box-shadow:0 0 14px {Y}"></span>{c}</div>' for i, (c, x, y) in enumerate(cities))
h = f'''
<div class="tx" id="t6a" style="left:0;width:1920px;top:110px;font-size:56px;color:{TX};text-align:center">공연 투어 중에도 매매</div>
<div class="tx" id="t6b" style="left:0;width:1920px;top:190px;font-size:36px;color:{MU};text-align:center;font-weight:600">일주일 늦게 도착한 경제 주간지 → 전보로 주문</div>
{cdots}
{tele(['BUY ABOVE 35¼', 'SELL BELOW 34⅞'], 820, 290, 'tg6', 550, 480)}
<div class="tx" id="t6c" style="left:1420px;top:560px;font-size:34px;color:{MU};font-weight:600">(숫자는 예시)</div>
<div class="chip" id="c6" style="left:50%;top:840px;transform:translateX(-50%);font-size:44px;border-color:{Y};color:{Y}">화면도 뉴스도 없이, 가격만</div>'''
scenes.append((n, h))
up('#t6a', S(6) + 0.1); up('#t6b', at(6, '일주일'))
A(f'tl.fromTo("[id^=cy6_]",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,stagger:.35,immediateRender:false}},{S(6) + 0.6});')
pop('#tg6', at(6, '뉴욕'))
A(f'tl.fromTo("#tg6l0",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.0,ease:"steps(14)",immediateRender:false}},{at(6, "이 값을 넘으면")});')
A(f'tl.fromTo("#tg6l1",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.0,ease:"steps(14)",immediateRender:false}},{at(6, "이 값 아래로")});')
A(f'tl.set("#tg6l0,#tg6l1",{{clipPath:"inset(0 100% 0 0)"}},0);')
sfx.append(('sfx_scratch.mp3', at(6, '이 값을 넘으면'), 0.3)); sfx.append(('sfx_scratch.mp3', at(6, '이 값 아래로'), 0.3))
fade('#t6c', at(6, '이 값을 넘으면')); pop('#c6', at(6, '화면도'))

# 7 s06 claim ------------------------------------------
n = 7
h = f'''
{header(7, '책이 말하는 숫자')}
<div class="pn" id="a7" style="left:180px;top:300px;width:620px;height:300px;border-color:{B}"><div class="tx" style="left:0;width:620px;top:40px;font-size:42px;color:{MU};text-align:center;font-weight:600">시작</div><div class="tx num" id="n7a" style="left:0;width:620px;top:110px;font-size:120px;color:{TX};text-align:center">$0</div></div>
<svg id="ar7" width="180" height="80" style="position:absolute;left:830px;top:410px"><path d="M5 40 H150 M120 12 L160 40 L120 68" stroke="{Y}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="pn" id="b7" style="left:1040px;top:300px;width:700px;height:300px;border-color:{G};background:rgba(56,217,138,.07)"><div class="tx" style="left:0;width:700px;top:40px;font-size:42px;color:{MU};text-align:center;font-weight:600">1959년 7월까지</div><div class="tx num" id="n7b" style="left:0;width:700px;top:110px;font-size:120px;color:{G};text-align:center">$0</div></div>
<div class="chip" id="c7a" style="left:300px;top:690px;font-size:42px">1959 타임지: "200만 달러 넘게"</div>
<div class="chip" id="c7b" style="left:1060px;top:690px;font-size:42px;border-color:{Y};color:{Y}">1960 책 → 베스트셀러</div>'''
scenes.append((n, h))
up('#h7', S(7) + 0.1); pop('#a7', at(7, '3만')); count('n7a', at(7, '3만'), 0.8, 0, 37000, '$', '')
pop('#ar7', at(7, '1959년', 0)); pop('#b7', at(7, '225만')); count('n7b', at(7, '225만'), 1.2, 0, 2250000, '$', ''); big(at(7, '225만'))
pop('#c7a', at(7, '타임지도')); pop('#c7b', at(7, '이듬해'))

# 8 s07 verdict1 ---------------------------------------
n = 8
rows = [('x', '뉴욕주 검찰총장', '"전혀 사실이 아니다"', R), ('warn', '확인된 이익', '$216,000', Y), ('warn', '타임지(1960.12)', '맨해튼·파나마·스위스 계좌 다 못 찾음', Y), ('check', '다바스', '"출판물 화형식" 반박', G)]
rh = ''.join(f'<div class="tx" id="r8_{i}" style="left:60px;top:{40 + i * 100}px;font-size:46px;color:{TX}"><span style="vertical-align:middle;margin-right:18px">{ic(a, 50)}</span>{b} <span style="color:{c};font-size:40px">· {d}</span></div>' for i, (a, b, d, c) in enumerate(rows))
h = f'''
{header(8, '판정 ① 3만 7천 달러로 200만 달러를 벌었다?')}
<div class="pn" id="p8" style="left:180px;top:280px;width:1560px;height:440px">{rh}</div>
{stampdiv('sp8', 660, 745, '확인 안 됨', R, 100, -4)}'''
scenes.append((n, h))
up('#h8', S(8) + 0.1); pop('#p8', at(8, '1960년'))
up('#r8_0', at(8, '뉴욕주')); up('#r8_1', at(8, '확인할')); up('#r8_2', at(8, '그런데')); up('#r8_3', at(8, '다바스는'))
stamp('#sp8', at(8, '확인 안'))

# 9 s08 verdict2 ---------------------------------------
n = 9
h = f'''
{header(9, '판정 ② 빚 없이 내 돈으로만?')}
<div class="pn" id="a9" style="left:180px;top:300px;width:700px;height:380px;border-color:{B}"><div class="tx" style="left:50px;top:40px;font-size:42px;color:{MU};font-weight:600">책</div><div class="tx" style="left:50px;top:130px;font-size:66px;color:{TX};line-height:1.3">"내 돈으로만<br>했다"</div></div>
<div class="pn" id="b9" style="left:1000px;top:300px;width:740px;height:380px;border-color:{R};background:rgba(255,90,90,.06)"><div class="tx" style="left:50px;top:40px;font-size:42px;color:{MU};font-weight:600">검찰 서류(1960)에 따르면</div>
 <div class="tx" style="left:50px;top:120px;font-size:50px;color:{TX}">대부업자·은행 대출 <span style="color:{R}">30번+</span></div>
 <div class="tx num" id="n9" style="left:50px;top:210px;font-size:100px;color:{R}">$0</div></div>
{stampdiv('sp9', 560, 740, '검찰 서류와 어긋남', Y, 80, -4)}'''
scenes.append((n, h))
up('#h9', S(9) + 0.1); pop('#a9', at(9, '책은')); pop('#b9', at(9, '하지만')); count('n9', at(9, '107만'), 1.0, 0, 1074053, '$', '')
stamp('#sp9', at(9, '어긋나요.'))

# 10 s08b court ----------------------------------------
n = 10
h = f'''
{header(10, '법정 싸움')}
<div class="pn" id="a10" style="left:180px;top:300px;width:700px;height:330px"><div class="tx" style="left:50px;top:40px;font-size:46px;color:{Y}">1960.12.30 · 1심</div><div class="tx" style="left:50px;top:130px;font-size:52px;color:{TX};line-height:1.35">"투자 조언 아니다"<br>→ 검찰 조사 막음</div></div>
<svg id="ar10" width="180" height="80" style="position:absolute;left:880px;top:420px"><path d="M5 40 H150 M120 12 L160 40 L120 68" stroke="{Y}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="pn" id="b10" style="left:1060px;top:300px;width:680px;height:330px"><div class="tx" style="left:50px;top:40px;font-size:46px;color:{Y}">1961.7 · 항소법원</div><div class="tx" style="left:50px;top:130px;font-size:52px;color:{TX};line-height:1.35">1심을 뒤집음<br>→ 조사 계속</div></div>
<div class="pn" id="c10" style="left:380px;top:690px;width:1160px;height:150px;border-color:{Y}"><div class="tx" style="left:0;width:1160px;top:44px;font-size:48px;color:{TX};text-align:center">다툰 것: 숫자 진짜냐 <span style="color:{R}">✕</span>  ·  투자 조언이냐 <span style="color:{G}">✓</span></div></div>'''
scenes.append((n, h))
up('#h10', S(10) + 0.1); pop('#a10', at(10, '1960년')); pop('#ar10', at(10, '이듬해')); pop('#b10', at(10, '이듬해')); pop('#c10', at(10, '다만'))

# 11 s09 twist -----------------------------------------
n = 11
mx = 2250000; W0 = 1300
h = f'''
<div class="tx" id="t11a" style="left:0;width:1920px;top:120px;font-size:72px;color:{TX};text-align:center">"거짓"이라던 숫자도 <span style="color:{Y}">작지 않다</span></div>
<div class="tx" style="left:180px;top:330px;font-size:42px;color:{MU};font-weight:600">시작</div>{hbar('b11a', 420, 330, W0 * 37000 / mx, B, 56)}<div class="tx num" id="v11a" style="left:{440 + W0*37000/mx:.0f}px;top:322px;font-size:56px;color:{TX}">$37,000</div>
<div class="tx" style="left:180px;top:470px;font-size:42px;color:{MU};font-weight:600">검찰 확인</div>{hbar('b11b', 420, 470, W0 * 216000 / mx, Y, 56)}<div class="tx num" id="v11b" style="left:{440 + W0*216000/mx:.0f}px;top:462px;font-size:56px;color:{Y}">$216,000 <span style="font-size:44px">(약 6배)</span></div>
<div class="tx" style="left:180px;top:610px;font-size:42px;color:{MU};font-weight:600">책 주장</div>{hbar('b11c', 420, 610, W0, 'rgba(56,217,138,.35)', 56)}<div class="tx num" id="v11c" style="left:1440px;top:680px;font-size:56px;color:{G}">$2,250,000?</div>
<div class="chip" id="c11" style="left:50%;top:820px;transform:translateX(-50%);font-size:48px;border-color:{Y};color:{Y}">그래서 직접 돌려 봤습니다</div>'''
scenes.append((n, h))
up('#t11a', S(11) + 0.1); grow('#b11a', at(11, '3만')); fade('#v11a', at(11, '3만')); grow('#b11b', at(11, '거짓이라던')); fade('#v11b', at(11, '여섯')); big(at(11, '여섯'))
grow('#b11c', at(11, '숫자는')); fade('#v11c', at(11, '숫자는')); pop('#c11', at(11, '그래서'))

# 12 s10 box rule — 보완② 상자 그리기 ----------------------
n = 12
h = f'''
{header(12, '다바스 박스 규칙')}
<svg id="g12" width="1560" height="620" style="position:absolute;left:180px;top:270px">
 <line x1="0" y1="600" x2="1560" y2="600" stroke="#2A3A55" stroke-width="2"/>
 <path id="p12" d="M0 560 L120 470 L220 330 L290 180 L340 240 L400 200 L460 280 L520 230 L580 300 L640 250 L700 210 L760 140 L820 90 L880 170 L940 130 L1000 190 L1060 150 L1120 120 L1180 60 L1260 30 L1300 140 L1360 250 L1420 300 L1560 380" stroke="{TX}" stroke-width="6" fill="none" stroke-linejoin="round" pathLength="1"/>
 <rect id="bx12a" x="290" y="180" width="440" height="120" fill="rgba(255,210,60,.08)" stroke="{Y}" stroke-width="5"/>
 <rect id="bx12b" x="820" y="90" width="340" height="100" fill="rgba(255,210,60,.08)" stroke="{Y}" stroke-width="5"/>
 <line id="sl12a" x1="700" y1="190" x2="1160" y2="190" stroke="{R}" stroke-width="5" stroke-dasharray="14 10"/>
 <line id="sl12b" x1="1160" y1="196" x2="1420" y2="196" stroke="{R}" stroke-width="5" stroke-dasharray="14 10"/>
 <circle id="bp12" cx="760" cy="140" r="16" fill="{G}"/><circle id="sp12" cx="1300" cy="160" r="16" fill="{R}"/>
</svg>
<div class="tx" id="l12a" style="left:300px;top:395px;font-size:34px;color:{Y}">천장 (3일 못 넘음)</div>
<div class="tx" id="l12b" style="left:470px;top:585px;font-size:34px;color:{Y}">바닥 (3일 안 깨짐)</div>
<div class="tx" id="l12c" style="left:560px;top:330px;font-size:36px;color:{G}">천장 뚫으면 매수</div>
<div class="tx" id="l12d" style="left:900px;top:520px;font-size:34px;color:{R}">손절선 = 뚫은 천장 바로 아래</div>
<div class="tx" id="l12e" style="left:980px;top:300px;font-size:34px;color:{Y}">새 상자 → 손절선도 올림</div>
<div class="tx" id="l12f" style="left:1500px;top:410px;font-size:34px;color:{R}">닿으면 매도</div>
<div class="chip" id="c12" style="left:50%;top:790px;transform:translateX(-50%);font-size:40px;border-color:{G};color:{G}">손절로 나와도, 마지막 상자 천장을 다시 뚫으면 재매수</div>'''
scenes.append((n, h))
up('#h12', S(12) + 0.1); draw('#p12', S(12) + 0.3, 6.5)
fade('#bx12a', at(12, '사흘', 0)); up('#l12a', at(12, '천장입니다.')); up('#l12b', at(12, '바닥이에요.'))
pop('#bp12', at(12, '천장을 뚫으면')); up('#l12c', at(12, '천장을 뚫으면')); fade('#sl12a', at(12, '손절은')); up('#l12d', at(12, '손절은'))
fade('#bx12b', at(12, '새 상자가')); fade('#sl12b', at(12, '손절선도')); up('#l12e', at(12, '손절선도'))
pop('#sp12', at(12, '올립니다.', end=True)); up('#l12f', at(12, '올립니다.', end=True)); pop('#c12', at(12, '손절로 나온'))

# 13 s11 setup -----------------------------------------
n = 13
h = f'''
<div class="tx" id="t13a" style="left:0;width:1920px;top:200px;font-size:84px;color:{TX};text-align:center">코스피 지수에 그대로</div>
<div class="chip" id="c13a" style="left:260px;top:440px">📈 코스피 일봉</div>
<div class="chip" id="c13b" style="left:700px;top:440px">1997.12 → 2026.12.11</div>
<div class="chip" id="c13c" style="left:1290px;top:440px">사고팔 때 비용 0.03%</div>
<div class="tx" id="t13b" style="left:0;width:1920px;top:640px;font-size:40px;color:{MU};text-align:center;font-weight:600">시작 1억 원 · 쉬는 돈 이자 0</div>'''
scenes.append((n, h))
up('#t13a', S(13) + 0.1); pop('#c13a', at(13, '코스피')); pop('#c13b', at(13, '기간은')); pop('#c13c', at(13, '사고팔')); up('#t13b', at(13, '사고팔'))

# 14 s12 crash -----------------------------------------
n = 14
cr = [('닷컴 폭락 2000~01', -55.7), ('금융위기 2007~08', -54.5), ('코로나 2020', -35.7), ('하락장 2021~22', -34.7)]
rows = ''
for i, (lab, v) in enumerate(cr):
    y = 300 + i * 140
    rows += (f'<div class="tx" style="left:180px;top:{y + 6}px;font-size:42px;color:{TX}">{lab}</div>'
             f'{hbar(f"b14_{i}", 700, y, 900 * (-v) / 60, B, 44)}<div class="tx num" id="v14_{i}" style="left:{720 + 900 * (-v) / 60:.0f}px;top:{y - 4}px;font-size:48px;color:{B}">{v}%</div>'
             f'<div class="tx num" id="z14_{i}" style="left:700px;top:{y + 54}px;font-size:44px;color:{Y}">규칙 0%</div>')
h = f'''
{header(14, '폭락장 성적', '코스피 vs 다바스 박스 규칙')}
{rows}'''
scenes.append((n, h))
up('#h14', S(14) + 0.1); up('#hs14', S(14) + 0.3)
grow('#b14_0', at(14, '닷컴')); fade('#v14_0', at(14, '닷컴')); pop('#z14_0', at(14, '규칙은'))
for i, ph in enumerate(['금융위기도,', '코로나도,', '2022년']):
    grow(f'#b14_{i+1}', at(14, ph)); fade(f'#v14_{i+1}', at(14, ph)); pop(f'#z14_{i+1}', at(14, ph) + 0.4)
big(at(14, '아예'))

# 15 s13 2026 ------------------------------------------
n = 15
P26 = [(d, v, 0) for d, v in CD['y2026']]
cx, cy, cw, ch = 180, 280, 1560, 400; vmin, vmax = 4000, 9500
pth = path(P26, cx, cy, cw, ch, vmin, vmax)
ib = idx_of = None
def ix(d):
    for i, q in enumerate(P26):
        if q[0] >= d: return i
    return len(P26) - 1
bx, by = xy(P26, ix('2026-04-14'), cx, cy, cw, ch, vmin, vmax)
sx, sy = xy(P26, ix('2026-07-02'), cx, cy, cw, ch, vmin, vmax)
lx, ly = xy(P26, ix('2026-11-25'), cx, cy, cw, ch, vmin, vmax)
hx, hy = xy(P26, ix('2026-06-22'), cx, cy, cw, ch, vmin, vmax)
h = f'''
{header(15, '2026년 코스피, 박스 규칙은?')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{axis(cx, cy, cw, ch)}
 <rect id="hold15" x="{bx:.0f}" y="{cy}" width="{sx - bx:.0f}" height="{ch}" fill="rgba(56,217,138,.10)"/>
 <path id="p15" d="{pth}" stroke="{B}" stroke-width="5" fill="none" pathLength="1"/>
 <circle id="bd15" cx="{bx:.0f}" cy="{by:.0f}" r="15" fill="{G}"/><circle id="sd15" cx="{sx:.0f}" cy="{sy:.0f}" r="15" fill="{R}"/><circle id="ld15" cx="{lx:.0f}" cy="{ly:.0f}" r="12" fill="{MU}"/></svg>
<div class="tx num" id="bl15" style="left:{bx - 200:.0f}px;top:{by + 30:.0f}px;font-size:36px;color:{G}">4/14 매수 5,960</div>
<div class="tx num" id="sl15" style="left:{sx + 24:.0f}px;top:{sy + 20:.0f}px;font-size:36px;color:{R}">7/2 매도 7,933 <span style="color:{Y}">+33%</span></div>
<div class="tx num" id="hl15" style="left:{hx - 120:.0f}px;top:{hy - 60:.0f}px;font-size:32px;color:{MU}">6/22 고점 9,115</div>
<div class="tx num" id="ll15" style="left:{lx - 140:.0f}px;top:{ly + 26:.0f}px;font-size:34px;color:{MU}">11/25 4,698</div>
<div class="pn" id="a15" style="left:420px;top:715px;width:500px;height:170px;border-color:{B}"><div class="tx" style="left:0;width:500px;top:22px;font-size:36px;color:{MU};text-align:center;font-weight:600">2026 코스피</div><div class="tx num" style="left:0;width:500px;top:70px;font-size:80px;color:{B};text-align:center">+17%</div></div>
<div class="pn" id="b15" style="left:1000px;top:715px;width:500px;height:170px;border-color:{Y};background:rgba(255,210,60,.08)"><div class="tx" style="left:0;width:500px;top:22px;font-size:36px;color:{MU};text-align:center;font-weight:600">박스 규칙</div><div class="tx num" style="left:0;width:500px;top:70px;font-size:80px;color:{Y};text-align:center">+56%</div></div>'''
scenes.append((n, h))
up('#h15', S(15) + 0.1); draw('#p15', S(15) + 0.3, 5.0)
pop('#bd15', at(15, '4월')); up('#bl15', at(15, '4월')); fade('#hold15', at(15, '7월'), 0.8)
pop('#sd15', at(15, '7월')); up('#sl15', at(15, '7월')); up('#hl15', at(15, '33퍼센트')); big(at(15, '33퍼센트'))
pop('#ld15', at(15, '코스피는')); up('#ll15', at(15, '코스피는'))
pop('#a15', at(15, '올해 전체로는')); pop('#b15', at(15, '규칙'))

# 16 s14 small losses ----------------------------------
n = 16
dots = ''
xs0, yb = 230, 600
for i, t in enumerate(TR):
    r = t[2] * 100
    hgt = max(6, abs(r) * 10)
    col = G if r > 0 else R
    top = yb - hgt if r > 0 else yb
    dots += f'<div class="bar" id="tb16_{i}" style="left:{xs0 + i * 47}px;top:{top:.0f}px;width:30px;height:{hgt:.0f}px;background:{col};transform-origin:center {"bottom" if r > 0 else "top"}"></div>'
h = f'''
{header(16, '31번 매매, 지는 방법', '초록 = 이긴 매매 · 빨강 = 진 매매 (막대 높이 = 수익률)')}
<div style="position:absolute;left:200px;top:{yb}px;width:1520px;height:3px;background:#2A3A55"></div>
{dots}
<div class="pn" id="a16" style="left:260px;top:680px;width:640px;height:200px;border-color:{R}"><div class="tx" style="left:0;width:640px;top:26px;font-size:38px;color:{MU};text-align:center;font-weight:600">진 23번 평균</div><div class="tx num" style="left:0;width:640px;top:82px;font-size:90px;color:{R};text-align:center">−0.8%</div></div>
<div class="pn" id="b16" style="left:1020px;top:680px;width:640px;height:200px;border-color:{G}"><div class="tx" style="left:0;width:640px;top:26px;font-size:38px;color:{MU};text-align:center;font-weight:600">이긴 8번 평균</div><div class="tx num" style="left:0;width:640px;top:82px;font-size:90px;color:{G};text-align:center">+12%</div></div>'''
scenes.append((n, h))
up('#h16', S(16) + 0.1); up('#hs16', S(16) + 0.3)
growy('[id^=tb16_]', at(16, '31번'), 0.3, 0.06); sfx.append(('sfx_001.mp3', at(16, '31번'), 0.25))
pop('#a16', at(16, '평균')); pop('#b16', at(16, '이긴')); big(at(16, '작게'))

# 17 s14b worst ----------------------------------------
n = 17
h = f'''
<div class="tx" id="t17a" style="left:0;width:1920px;top:160px;font-size:56px;color:{MU};text-align:center;font-weight:600">31번 중 가장 크게 진 매매</div>
<div class="tx num" id="n17" style="left:0;width:1920px;top:250px;font-size:220px;color:{R};text-align:center">0%</div>
<div class="chip" id="c17" style="left:50%;top:560px;transform:translateX(-50%);font-size:46px">2007년 9월 27일 매수 → 10월 22일 매도</div>
<div class="pn" id="p17" style="left:360px;top:680px;width:1200px;height:170px;border-color:{Y}"><div class="tx" style="left:0;width:1200px;top:52px;font-size:50px;color:{TX};text-align:center">손절선이 천장 바로 아래 → <span style="color:{Y}">틀리면 금방 나온다</span></div></div>'''
scenes.append((n, h))
up('#t17a', S(17) + 0.1); count('n17', S(17) + 0.4, 1.2, 0, -2.3, '', '%', 1); big(at(17, '2.3퍼센트'))
pop('#c17', at(17, '2007년')); pop('#p17', at(17, '손절선을'))

# 18 s15 result — 반전 ---------------------------------
n = 18
L = CD['long']
cx, cy, cw, ch = 180, 300, 1000, 520
pb = [(r[0], r[1], 0) for r in L]; pr = [(r[0], r[2], 0) for r in L]
vmin, vmax = 0.35, 14
h = f'''
{header(18, '29년 전체 결과', '1997년 12월 1억 원으로 시작 (로그 눈금)')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{axis(cx, cy, cw, ch)}
 <path id="pb18" d="{path(pb, cx, cy, cw, ch, vmin, vmax, True)}" stroke="{B}" stroke-width="5" fill="none" pathLength="1"/>
 <path id="pr18" d="{path(pr, cx, cy, cw, ch, vmin, vmax, True)}" stroke="{Y}" stroke-width="6" fill="none" pathLength="1"/></svg>
{legend(180, 850, 'lg18')}
<div class="pn" id="a18" style="left:1250px;top:300px;width:520px;height:230px;border-color:{B}"><div class="tx" style="left:0;width:520px;top:28px;font-size:38px;color:{MU};text-align:center;font-weight:600">그냥 들고 있기</div><div class="tx num" id="n18a" style="left:0;width:520px;top:90px;font-size:84px;color:{B};text-align:center">0억</div></div>
<div class="pn" id="b18" style="left:1250px;top:580px;width:520px;height:230px;border-color:{Y}"><div class="tx" style="left:0;width:520px;top:28px;font-size:38px;color:{MU};text-align:center;font-weight:600">박스 규칙</div><div class="tx num" id="n18b" style="left:0;width:520px;top:90px;font-size:84px;color:{Y};text-align:center">0억</div></div>
{stampdiv('sp18', 1300, 850, '6배 넘게 짐', R, 70, -5)}'''
scenes.append((n, h))
up('#h18', S(18) + 0.1); up('#hs18', S(18) + 0.3); fade('#lg18', S(18) + 0.4)
draw('#pb18', S(18) + 0.4, 3.0); draw('#pr18', S(18) + 0.4, 3.0)
pop('#a18', at(18, '1억을')); count('n18a', at(18, '12억'), 1.0, 1, 12.79, '', '억', 2)
pop('#b18', at(18, '박스')); count('n18b', at(18, '박스'), 1.0, 1, 1.98, '', '억', 2)
stamp('#sp18', at(18, '여섯'))

# 19 s16 why — 보완③ 시장에 있던 날 띠 -------------------
n = 19
band = ''
nW = len(L); bw = 1560 / nW
runs = []; st = None
for i, r in enumerate(L):
    if r[4] and st is None: st = i
    if (not r[4] or i == nW - 1) and st is not None: runs.append((st, i)); st = None
band = ''.join(f'<rect x="{180 + a * bw:.1f}" y="330" width="{max(3, (b - a) * bw):.1f}" height="110" fill="{G}"/>' for a, b in runs)
yrs = ''.join(f'<text x="{180 + i * bw:.0f}" y="480" font-size="28" fill="{MU}" font-family="Pretendard" font-weight="600" text-anchor="middle">{r[0][:4]}</text>' for i, r in enumerate(L) if r[0][5:7] == '01' and int(r[0][8:10]) <= 7 and int(r[0][:4]) % 4 == 2)
pk = [(r[0], r[1], 0) for r in L if '1998-09-01' <= r[0] <= '2000-01-10']
pkr = [(r[0], r[2], 0) for r in L if '1998-09-01' <= r[0] <= '2000-01-10']
h = f'''
{header(19, '왜 졌나: 너무 적게 탄다')}
<svg id="bd19" width="1920" height="520" style="position:absolute;left:0;top:0"><rect x="180" y="330" width="1560" height="110" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.15)"/>{band}{yrs}</svg>
<div class="tx" id="t19a" style="left:180px;top:250px;font-size:40px;color:{MU};font-weight:600">29년 중 <span style="color:{G}">시장에 들어가 있던 날</span></div>
<div class="tx num" id="n19" style="left:1450px;top:200px;font-size:110px;color:{G}">0%</div>
<div class="pn" id="p19" style="left:180px;top:520px;width:900px;height:330px">
 <div class="tx" style="left:40px;top:24px;font-size:36px;color:{MU};font-weight:600">1998년 가을 ~ 1999년 말</div>
 <svg width="900" height="260" style="position:absolute;left:0;top:64px"><path id="pk19a" d="{path(pk, 40, 10, 820, 230, 0.7, 2.8, True)}" stroke="{B}" stroke-width="6" fill="none" pathLength="1"/><path id="pk19b" d="{path(pkr, 40, 10, 820, 230, 0.7, 2.8, True)}" stroke="{Y}" stroke-width="6" fill="none" pathLength="1"/></svg></div>
<div class="tx num" id="v19a" style="left:1130px;top:540px;font-size:56px;color:{B}">코스피 +236%</div>
<div class="tx num" id="v19b" style="left:1130px;top:630px;font-size:56px;color:{Y}">규칙 −1.7%</div>
<div class="chip" id="c19" style="left:1130px;top:740px;font-size:40px;border-color:{R};color:{R}">촘촘한 손절 → 탔다가 닷새 만에 내림</div>'''
scenes.append((n, h))
up('#h19', S(19) + 0.1); up('#t19a', at(19, '29년')); fade('#bd19', at(19, '29년'), 1.2); count('n19', at(19, '29년'), 1.0, 0, 6, '', '%'); big(at(19, '6퍼센트뿐이었어요.'))
pop('#p19', at(19, '1998년')); draw('#pk19a', at(19, '1998년'), 2.0); draw('#pk19b', at(19, '1998년'), 2.0)
up('#v19a', at(19, '세 배')); up('#v19b', at(19, '규칙은')); pop('#c19', at(19, '손절이'))

# 20 s17 loose -----------------------------------------
n = 20
bars = [('그냥 들고 있기', 12.79, B, '12.79억'), ('규칙 풀기 (신고가 ✕ · 손절 = 바닥)', 9.29, G, '9.29억'), ('다바스 원형', 1.98, Y, '1.98억')]
rows = ''.join(f'<div class="tx" style="left:180px;top:{300 + i * 130}px;font-size:40px;color:{TX}">{a}</div>{hbar(f"b20_{i}", 900, 300 + i * 130, 700 * v / 12.79, c, 50)}<div class="tx num" id="v20_{i}" style="left:{920 + 700 * v / 12.79:.0f}px;top:{292 + i * 130}px;font-size:52px;color:{c}">{s}</div>' for i, (a, v, c, s) in enumerate(bars))
h = f'''
{header(20, '규칙을 풀어 보면')}
{rows}
<div class="pn" id="p20" style="left:360px;top:660px;width:1200px;height:200px;border-color:{G}"><div class="tx" style="left:0;width:1200px;top:30px;font-size:40px;color:{MU};text-align:center;font-weight:600">가장 크게 물렸을 때 손실</div><div class="tx num" style="left:0;width:1200px;top:90px;font-size:70px;color:{TX};text-align:center"><span style="color:{B}">−56%</span> → <span style="color:{G}">−39%</span></div></div>'''
scenes.append((n, h))
up('#h20', S(20) + 0.1); grow('#b20_2', S(20) + 0.3); fade('#v20_2', S(20) + 0.5)
grow('#b20_1', at(20, '9억')); fade('#v20_1', at(20, '9억')); big(at(20, '9억'))
grow('#b20_0', at(20, '훨씬')); fade('#v20_0', at(20, '훨씬')); pop('#p20', at(20, '대신'))

# 21 s17b more -----------------------------------------
n = 21
h = f'''
{header(21, '조건을 바꿔도')}
<div class="pn" id="a21" style="left:180px;top:320px;width:760px;height:380px"><div class="tx" style="left:50px;top:40px;font-size:42px;color:{MU};font-weight:600">쉬는 돈에 연 2.5% 이자</div><div class="tx num" style="left:50px;top:140px;font-size:96px;color:{Y}">3.83억</div><div class="tx num" style="left:50px;top:270px;font-size:44px;color:{B}">보유 12.79억</div></div>
<div class="pn" id="b21" style="left:980px;top:320px;width:760px;height:380px"><div class="tx" style="left:50px;top:40px;font-size:42px;color:{MU};font-weight:600">2010년부터 시작</div><div class="tx num" style="left:50px;top:140px;font-size:96px;color:{Y}">1.81억</div><div class="tx num" style="left:50px;top:270px;font-size:44px;color:{B}">보유 2.99억</div></div>
<div class="chip" id="c21" style="left:50%;top:780px;transform:translateX(-50%);font-size:48px;border-color:{R};color:{R}">결론은 같다</div>'''
scenes.append((n, h))
up('#h21', S(21) + 0.1); pop('#a21', at(21, '쉬는')); pop('#b21', at(21, '2010년부터')); pop('#c21', at(21, '결론은'))

# 22 s18 verdict3 --------------------------------------
n = 22
h = f'''
{header(22, '판정 ③ 박스만 지키면 시장을 이긴다?')}
<div class="pn" id="a22" style="left:180px;top:290px;width:760px;height:340px;border-color:{G}"><div style="position:absolute;left:50px;top:40px">{ic('check', 80)}</div><div class="tx" style="left:160px;top:50px;font-size:56px;color:{G}">지키기</div><div class="tx" style="left:50px;top:170px;font-size:42px;color:{TX};line-height:1.4">닷컴·금융위기·코로나<br>손실 0%</div></div>
<div class="pn" id="b22" style="left:980px;top:290px;width:760px;height:340px;border-color:{R}"><div style="position:absolute;left:50px;top:40px">{ic('x', 80)}</div><div class="tx" style="left:160px;top:50px;font-size:56px;color:{R}">벌기</div><div class="tx" style="left:50px;top:170px;font-size:42px;color:{TX};line-height:1.4">29년 1.98억 vs 12.79억<br>6배 넘게 짐</div></div>
{stampdiv('sp22', 700, 650, '반만 맞음', Y, 100, -4)}
<div class="tx" id="t22" style="left:0;width:1920px;top:820px;font-size:38px;color:{MU};text-align:center;font-weight:600">※ 다바스는 지수가 아니라 신고가 성장주를 골라 매매</div>'''
scenes.append((n, h))
up('#h22', S(22) + 0.1); pop('#a22', at(22, '지키는')); pop('#b22', at(22, '하지만')); stamp('#sp22', at(22, '판정은')); up('#t22', at(22, '다만'))

# 23 s19 app -------------------------------------------
n = 23
h = f'''
<div class="tx" id="t23a" style="left:0;width:1920px;top:130px;font-size:80px;color:{TX};text-align:center">사기 전에 <span style="color:{Y}">팔 곳</span>부터</div>
{tele(['BUY  ____', 'STOP ____'], 760, 290, 'tg23', 580, 330)}
<div class="chip" id="c23" style="left:50%;top:760px;transform:translateX(-50%);font-size:46px;border-color:{G};color:{G}">이것 하나로 큰 폭락은 피할 수 있다</div>'''
scenes.append((n, h))
up('#t23a', S(23) + 0.1); pop('#tg23', at(23, '다바스는')); A(f'tl.set("#tg23l0,#tg23l1",{{opacity:1}},0);'); pop('#c23', at(23, '그것'))

# 24 s20 summary ---------------------------------------
n = 24
rows = [('200만 달러', '확인 안 됨', R), ('내 돈만 썼다', '검찰 서류와 어긋남', Y), ('박스 규칙', '지키기 강 · 벌기 약', Y)]
rh = ''.join(f'<div class="tx" id="r24_{i}" style="left:60px;top:{50 + i * 120}px;font-size:54px;color:{TX}"><span class="nb">{i+1}</span>{a} <span style="color:{c}">→ {b}</span></div>' for i, (a, b, c) in enumerate(rows))
h = f'''
{header(24, '정리')}
<div class="pn" id="p24" style="left:180px;top:280px;width:1560px;height:420px">{rh}</div>
<div class="tx" id="t24" style="left:0;width:1920px;top:770px;font-size:52px;color:{Y};text-align:center">보이는 것보다 작았지만, 가짜는 아니었다</div>'''
scenes.append((n, h))
up('#h24', S(24) + 0.1); pop('#p24', S(24) + 0.3)
up('#r24_0', at(24, '200만')); up('#r24_1', at(24, '내 돈만')); up('#r24_2', at(24, '박스')); up('#t24', at(24, '숫자도'))

# 25 s21 ending ----------------------------------------
n = 25
h = f'''
<div id="pin25" style="position:absolute;left:880px;top:200px">{ic('pin', 160)}</div>
<div class="tx" id="t25a" style="left:0;width:1920px;top:420px;font-size:64px;color:{TX};text-align:center">판정 정리표는 <span style="color:{Y}">고정 댓글</span>에</div>
<div class="tx" id="t25b" style="left:0;width:1920px;top:540px;font-size:48px;color:{MU};text-align:center;font-weight:600">다음에도 유명한 매매법을 코스피에 그대로</div>
<div class="chip" id="c25" style="left:50%;top:700px;transform:translateX(-50%);font-size:50px;border-color:{Y};color:{Y}">검증해 볼 매매법, 댓글로 알려 주세요</div>'''
scenes.append((n, h))
pop('#pin25', S(25) + 0.1); up('#t25a', at(25, '판정')); up('#t25b', at(25, '다음에도')); pop('#c25', at(25, '검증해'))
