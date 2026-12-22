# ======================= SCENES (12편 증권사 새해 전망) =======================
TB = CD['table']; Y22 = CD['y22']; Y25 = CD['y25']; Y26 = CD['y26']
SRC = '전망: 당시 언론 기사 · 실제: 코스피 종가 · 2026년은 12월 11일까지'
def grow(sel, t, d=0.7):
    A(f'tl.fromTo("{sel}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.out",immediateRender:false}},{t});'); sfx.append(('sfx_001.mp3', t, 0.25))
def stg(sel, t, s=0.08):
    A(f'tl.fromTo("{sel}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.25,stagger:{s},immediateRender:false}},{t});')
def ct(top, size, s, col=TX, id_='', w=1920, wt=800, x=0):
    return f'<div class="tx" {"id="+id_ if id_ else ""} style="left:{x}px;width:{w}px;top:{top}px;font-size:{size}px;color:{col};text-align:center;font-weight:{wt}">{s}</div>'
def box(id_, x, y, w, h, col, inner, bg='rgba(255,255,255,.045)'):
    return f'<div class="pn" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-color:{col};background:{bg}">{inner}</div>'
def chip(id_, y, s, col, size=50):
    return f'<div class="chip" id="{id_}" style="left:50%;top:{y}px;transform:translateX(-50%);font-size:{size}px;border-color:{col};color:{col}">{s}</div>'
def svg(inner): return f'<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{inner}</svg>'
class Ax:
    def __init__(s, D, x, y, w, h, lo, hi): s.D, s.x, s.y, s.w, s.h, s.lo, s.hi = D, x, y, w, h, lo, hi
    def X(s, i): return s.x + s.w * i / (len(s.D) - 1)
    def Y(s, v): return s.y + s.h - s.h * (v - s.lo) / (s.hi - s.lo)
    def i(s, d): return next(i for i, r in enumerate(s.D) if r[0] >= d)
    def p(s): return ''.join(('M' if i == 0 else 'L') + f'{s.X(i):.1f},{s.Y(r[1]):.1f}' for i, r in enumerate(s.D))
    def line(s, id_, col=B, wd=7): return f'<path id="{id_}" d="{s.p()}" stroke="{col}" stroke-width="{wd}" fill="none" pathLength="1" stroke-linejoin="round"/>'
    def base(s): return f'<line x1="{s.x}" y1="{s.y+s.h}" x2="{s.x+s.w}" y2="{s.y+s.h}" stroke="#2A3A55" stroke-width="3"/>'

# 1 cold: 전망 → 실제 → 전망 → 실제
def row(id_, y, lab, val, col, x):
    return box(id_, x, y, 740, 290, col, ct(34, 42, lab, MU, w=740, wt=600) + f'<div class="tx num" id="{id_}n" style="left:0;width:740px;top:100px;font-size:140px;color:{col};text-align:center">?</div>')
h = ct(100, 56, '2026년 코스피, 전망 vs 실제', MU, 't1') + row('a1', 210, '2025년 말 전망 꼭대기 (8곳 평균)', '', Y, 180) + row('b1', 210, '실제 꼭대기 (6월 22일)', '', G, 1000) + row('c1', 540, '6월에 올려 부른 전망', '', Y, 180) + row('d1', 540, '12월 11일 실제', '', R, 1000)
h += ct(860, 28, '전망 출처: 중앙일보 2026.12.16 · 아시아경제 2026.6.28', MU, 't1s', wt=600)
scenes.append((1, h))
fade('#t1', S(1)); pop('#a1', S(1) + .2); count('a1n', at(1, '평균'), .9, 0, 4931); pop('#b1', at(1, '그런데')); count('b1n', at(1, '9,114까지') - .4, .9, 4931, 9114); big(at(1, '9,114까지'))
pop('#c1', at(1, '그래서')); count('c1n', at(1, '1만') - .2, .9, 9114, 12600); pop('#d1', at(1, '이번엔')); count('d1n', at(1, '5,064로') - .4, .9, 12600, 5064); big(at(1, '5,064로')); fade('#t1s', at(1, '그런데'))

# 2 hook
news = [('2026년 상단 5,500', 200, 150, -4), ('연내 1만 500', 1050, 130, 3), ('상단 1만 1,000', 330, 330, 2), ('상단 1만 2,600', 1010, 320, -3)]
h = ''.join(f'<div class="pn" id="w2_{i}" style="left:{x}px;top:{y}px;width:640px;height:130px;background:#F4F5F8;border-color:#D0D4DD;transform:rotate({r}deg)"><div class="tx" style="left:0;width:640px;top:32px;font-size:50px;color:#1B2230;text-align:center">{s}</div></div>' for i, (s, x, y, r) in enumerate(news))
h += ct(490, 26, '2025년 12월~2026년 6월 증권사 전망 (뉴스1·뉴시스·SBS Biz·아시아경제 보도)', MU, 't2n', wt=600) + ct(570, 76, f'전문가 말이니까 <span style="color:{Y}">믿고 따라가면</span> 될까?', TX, 't2') + chip('c2', 740, '10년 치 전부 채점했습니다', G, 56)
scenes.append((2, h))
for i in range(4): fade(f'#w2_{i}', S(2) + .1 + i * .45, .25); sfx.append(('sfx_002.mp3', S(2) + .1 + i * .45, .18))
fade('#t2n', S(2) + .3); up('#t2', at(2, '전문가')); pop('#c2', at(2, '10년')); big(at(2, '채점해'))

# 3 promise
cards = [('전망,', '몇 번 맞았나?', R), ('목표치 올릴 때', '사면 어떻게 되나?', Y), ('전망 숫자에 숨은', '뜻밖의 규칙', G)]
h = ct(170, 72, '끝까지 보시면', TX, 't3') + ''.join(box(f'c3_{i}', 180 + i * 530, 330, 490, 380, c, ct(40, 90, str(i + 1), c, w=490) + ct(170, 50, a, TX, w=490) + ct(250, 46, b, MU, w=490, wt=600)) for i, (a, b, c) in enumerate(cards))
scenes.append((3, h))
up('#t3', S(3) + .1); pop('#c3_0', at(3, '전망이')); pop('#c3_1', at(3, '목표치를')); pop('#c3_2', at(3, '그리고'))

# 4 disclaimer
h = f'<div id="w4" style="position:absolute;left:880px;top:250px">{ic("warn", 160)}</div>' + ct(460, 64, '종목 추천이 아닙니다', TX, 't4a') + ct(570, 44, '투자 판단은 본인 몫 · 과거 결과가 미래를 보장하지 않습니다', MU, 't4b', wt=600)
scenes.append((4, h))
pop('#w4', S(4) + .1); up('#t4a', at(4, '이 영상은')); up('#t4b', at(4, '투자'))

# 5 rule: 범위
xs = [420, 560, 640, 760, 900, 1010, 1180, 1330, 1460]
h = header(5, '채점 규칙: 아주 후하게') + svg('<line x1="300" y1="560" x2="1620" y2="560" stroke="#2A3A55" stroke-width="6"/>')
h += ''.join(f'<div class="dt" id="d5_{i}" style="left:{x-22}px;top:538px;width:44px;height:44px;border-radius:50%;background:{Y}"></div>' for i, x in enumerate(xs))
h += f'<div class="bar" id="b5" style="left:{xs[0]-30}px;top:500px;width:{xs[-1]-xs[0]+60}px;height:120px;background:rgba(56,217,138,.28);border:4px solid {G};border-radius:20px"></div>'
h += f'<div class="tx" id="l5" style="left:{xs[0]-150}px;width:300px;text-align:center;top:650px;font-size:44px;color:{TX}">가장 낮은 전망</div><div class="tx" id="r5" style="left:{xs[-1]-150}px;width:300px;text-align:center;top:650px;font-size:44px;color:{TX}">가장 높은 전망</div>'
h += ct(340, 50, '해마다 기사에 나온 증권사 전망', MU, 't5', wt=600) + chip('c5', 760, '이 안에만 있으면 전부 정답 ✓', G)
scenes.append((5, h))
up('#h5', S(5) + .1); up('#t5', at(5, '해마다')); stg('[id^=d5_]', at(5, '해마다') + .2, .12); up('#l5', at(5, '가장 낮은')); up('#r5', at(5, '가장 높은')); grow('#b5', at(5, '가장 낮은') + .3, 1.2); pop('#c5', at(5, '전부'))

# 6 ten: 채점표
h = header(6, '증권사 코스피 전망 10년 채점표', SRC)
for i, t in enumerate(TB):
    bad = t['up'] or t['dn']; c = R if bad else G; X0 = 180 + (i % 5) * 316; Y0 = 262 + (i // 5) * 260
    why = '위아래로 벗어남' if t['up'] and t['dn'] else ('위로 벗어남' if t['up'] else ('아래로 벗어남' if t['dn'] else '범위 안'))
    if t['y'] == 2021: why = '5p 차로 벗어남'
    h += box(f'g6_{i}', X0, Y0, 296, 250, 'rgba(255,255,255,.14)', ct(18, 44, t['y'], TX, w=296) + ct(196, 26, f"전망 {t['lo']:,}~{t['hi']:,}", MU, w=296, wt=600))
    h += f'<div id="{"k6b" if bad else "k6g"}_{i}" style="position:absolute;left:{X0}px;top:{Y0}px;width:296px;height:250px;border-radius:26px;border:4px solid {c};background:{"rgba(255,90,90,.12)" if bad else "rgba(56,217,138,.12)"}"><div style="position:absolute;left:112px;top:76px">{ic("x" if bad else "check", 72)}</div>{ct(156, 28, why, c, w=290)}</div>'
h += chip('c6', 784, '10년 중 7년 벗어남', R, 38)
scenes.append((6, h))
up('#h6', S(6) + .1); up('#hs6', S(6) + .3); stg('[id^=g6_]', S(6) + .2, .07); stg('[id^=k6b_]', at(6, '10년'), .25); pop('#c6', at(6, '벗어났어요')); big(at(6, '벗어났어요'))
for i, y in [(2, '2019년'), (6, '2023년'), (7, '2024년')]: pop(f'#k6g_{i}', at(6, y))

# 7 2022, 8 2025
def yearsc(n, D, title, lo, hi, topv, last, lastlab, trig):
    a = Ax(D, 240, 300, 1440, 480, lo, hi); yy = a.Y(topv)
    s = header(n, title, SRC) + svg(a.base() + f'<line x1="240" y1="{yy:.0f}" x2="1680" y2="{yy:.0f}" stroke="{Y}" stroke-width="6" stroke-dasharray="18 12"/>' .replace('<line', f'<line id="tp{n}"', 1) + a.line(f'ln{n}'))
    return a, s
a, h = yearsc(7, Y22, '2022년: 3,600까지 간다더니', 2000, 3750, 3600, 0, '', '')
im = min(range(len(Y22)), key=lambda i: Y22[i][1])
h += f'<div class="tx num" id="a7" style="left:250px;top:{a.Y(3600)+14:.0f}px;font-size:50px;color:{Y}">가장 높은 전망 3,600</div>'
h += svg(f'<line id="m7" x1="240" y1="{a.Y(3000):.0f}" x2="1680" y2="{a.Y(3000):.0f}" stroke="{MU}" stroke-width="3" stroke-dasharray="6 10"/>') + f'<div class="tx num" id="b7" style="left:1300px;top:{a.Y(3000)-58:.0f}px;font-size:44px;color:{MU}">3,000 한 번도 못 넘음</div>'
h += f'<div class="tx num" id="c7" style="left:{a.X(im)-140:.0f}px;top:800px;font-size:56px;color:{R}">최저 2,155</div>'
scenes.append((7, h))
up('#h7', S(7) + .1); up('#hs7', S(7) + .3); fade('#tp7', at(7, '가장')); pop('#a7', at(7, '3,600')); draw('#ln7', at(7, '그런데'), at(7, '2,155까지') - at(7, '그런데') + .6); fade('#m7', at(7, '3,000')); up('#b7', at(7, '3,000')); pop('#c7', at(7, '2,155까지')); big(at(7, '2,155까지'))
a, h = yearsc(8, Y25, '2025년: 3,206이 최고라더니', 2100, 4500, 3206, 0, '', '')
h += f'<div class="tx num" id="a8" style="left:250px;top:{a.Y(3206)-72:.0f}px;font-size:50px;color:{Y}">가장 높은 전망 3,206</div><div class="tx num" id="c8" style="left:1020px;top:{a.Y(4221)-40:.0f}px;font-size:64px;color:{G}">실제 4,221 ▲</div>'
scenes.append((8, h))
up('#h8', S(8) + .1); up('#hs8', S(8) + .3); fade('#tp8', at(8, '가장')); pop('#a8', at(8, '3,206이었는데')); draw('#ln8', at(8, '실제'), 2.0); pop('#c8', at(8, '4,221까지')); big(at(8, '4,221까지'))

# 9 verdict1
h = header(9, '판정 1 · 증권사 전망은 대체로 맞는다?') + box('a9', 460, 290, 1000, 290, R, ct(50, 110, '10년 중 <span style="color:%s">7년</span> 벗어남' % R, TX, w=1000) + ct(200, 38, '가장 낮은 전망~가장 높은 전망을 다 정답으로 쳐도', MU, w=1000, wt=600)) + stampdiv('sp9', 610, 660, '거짓에 가까움', R, 100, -5)
scenes.append((9, h)); up('#h9', S(9) + .1); pop('#a9', at(9, '증권사')); stamp('#sp9', at(9, '거짓에'))
# 10 sub
h = ct(250, 66, f'다들 믿는 말 → <span style="color:{Y}">숫자로 직접 확인</span>', TX, 't10a') + f'<div class="pn" id="b10" style="left:710px;top:450px;width:500px;height:160px;border-radius:80px;background:#E8343A;border-color:#E8343A">{ct(42, 70, "구독", "#fff", w=500)}</div>' + ct(680, 42, '다음 검증도 바로 보실 수 있어요', MU, 't10b', wt=600)
scenes.append((10, h)); up('#t10a', S(10) + .1); pop('#b10', at(10, '구독해')); up('#t10b', at(10, '다음'))
# 11 q2
h = header(11, '두 번째 말') + box('q11', 260, 290, 1400, 220, Y, ct(64, 74, f'목표치를 <span style="color:{Y}">올리면</span>, 그때가 살 때다', TX, w=1400)) + ct(600, 54, '2026년, 한 대형 증권사를 따라가 보면', TX, 't11') + ct(700, 40, '전망 상단을 두 달 사이 세 번 불렀습니다', MU, 't11b', wt=600)
scenes.append((11, h)); up('#h11', S(11) + .1); pop('#q11', at(11, '전문가들이')); up('#t11', at(11, '2026년')); fade('#t11b', at(11, '전망을'))

# 12 raise: 계단 vs 실제
a = Ax(Y26, 200, 290, 1500, 530, 3800, 13400)
i1, i2, i3, ip = a.i('2026-05-04'), a.i('2026-05-26'), a.i('2026-06-25'), a.i('2026-06-22')
seg = lambda id_, i, j, v: f'<line id="{id_}" x1="{a.X(i):.0f}" y1="{a.Y(v):.0f}" x2="{a.X(j):.0f}" y2="{a.Y(v):.0f}" stroke="{Y}" stroke-width="10" stroke-linecap="round"/>'
h = header(12, '올려 부른 전망 vs 실제 코스피', '한 대형 증권사의 2026년 상단 · 아시아경제 2026.6.28 · 코스피 종가') + svg(a.base() + a.line('ln12') + seg('s12_0', i1, i2, 8400) + seg('s12_1', i2, i3, 11000) + seg('s12_2', i3, len(Y26) - 1, 12600) + f'<circle id="pk12" cx="{a.X(ip):.0f}" cy="{a.Y(9114):.0f}" r="16" fill="{R}" stroke="#fff" stroke-width="4"/>')
h += f'<div class="tx num" id="v12_0" style="left:{a.X(i1)-330:.0f}px;top:{a.Y(8400)-34:.0f}px;font-size:46px;color:{Y}">5/4 → 8,400</div><div class="tx num" id="v12_1" style="left:{a.X(i2)-400:.0f}px;top:{a.Y(11000)-34:.0f}px;font-size:46px;color:{Y}">5/26 → 1만 1,000</div><div class="tx num" id="v12_2" style="left:{a.X(i3)+20:.0f}px;top:{a.Y(12600)+16:.0f}px;font-size:54px;color:{Y}">6/25 → 1만 2,600</div>'
h += f'<div class="tx num" id="p12" style="left:{a.X(ip)+40:.0f}px;top:{a.Y(9114)-46:.0f}px;font-size:50px;color:{R}">6/22 꼭대기 9,114</div>'
scenes.append((12, h))
up('#h12', S(12) + .1); up('#hs12', S(12) + .3); draw('#ln12', S(12) + .2, 2.2)
for k, ph in enumerate(['5월 4일엔', '5월 26일엔', '6월 25일엔']): fade(f'#s12_{k}', at(12, ph), .3); pop(f'#v12_{k}', at(12, ph) + .2)
pop('#pk12', at(12, '꼭대기는')); pop('#p12', at(12, '사흘')); big(at(12, '사흘'))

# 13 buy
def loss(id_, x, d, sub, v): return box(id_, x, 290, 740, 440, R, ct(44, 52, d, TX, w=740) + ct(118, 34, sub, MU, w=740, wt=600) + f'<div class="tx num" id="{id_}n" style="left:0;width:740px;top:190px;font-size:180px;color:{R};text-align:center">0%</div>', 'rgba(255,90,90,.07)')
h = header(13, '그날 코스피를 샀다면?', '코스피 종가로 매수 → 2026년 12월 11일 5,064 · 배당·수수료 제외') + loss('a13', 180, '6월 25일', '1만 2,600을 부른 날 · 8,930에 매수', 0) + loss('b13', 1000, '5월 4일', '8,400을 부른 날 · 6,937에 매수', 0)
scenes.append((13, h))
up('#h13', S(13) + .1); up('#hs13', S(13) + .3); pop('#a13', S(13) + .3); count('a13n', at(13, '마이너스'), .9, 0, -43, '', '%'); big(at(13, '마이너스')); pop('#b13', at(13, '5월')); count('b13n', at(13, '마이너스', 1), .8, 0, -27, '', '%')
# 14 verdict2
h = header(14, '판정 2 · 올릴 때가 살 때?') + box('a14', 360, 290, 1200, 290, R, ct(54, 58, '꼭대기 <span style="color:%s">사흘 뒤</span>에 가장 높게 불렀다' % R, TX, w=1200) + ct(170, 40, '6월 말 8곳 평균도 1만 1,063 (중앙일보 2026.12.16)', MU, w=1200, wt=600)) + stampdiv('sp14', 690, 650, '2026년엔 거짓', R, 92, -5)
scenes.append((14, h)); up('#h14', S(14) + .1); pop('#a14', at(14, '목표치를')); stamp('#sp14', at(14, '거짓이었습니다'))
# 15 contra q
h = header(15, '세 번째 말 · 거꾸로 가면 번다?', '출처: lovefund이성수 칼럼 (인베스팅닷컴 2022.12, 2023.12)') + box('a15', 180, 330, 700, 330, B, ct(50, 100, '👀 ▼', TX, w=700) + ct(200, 54, '증권사 눈높이가 낮아지면', TX, w=700)) + ct(440, 90, '→', MU, 'r15') + box('b15', 1040, 330, 700, 330, G, ct(50, 100, '📈 ▲', TX, w=700) + ct(200, 54, '다음 해 주가는 오른다', TX, w=700)) + ct(720, 32, '눈높이 = 가장 높은 전망이 그해 연말 지수보다 몇 % 위인가', MU, 't15', wt=600)
scenes.append((15, h)); up('#h15', S(15) + .1); up('#hs15', at(15, '실제로')); pop('#a15', at(15, '증권사')); fade('#r15', at(15, '다음')); fade('#t15', at(15, '증권사')); pop('#b15', at(15, '다음'))
# 16 contra a
h = header(16, '12번 중 12번 맞은 규칙') + ''.join(f'<div id="k16_{i}" style="position:absolute;left:{210+i*126}px;top:290px">{ic("check", 104)}</div>' for i in range(12))
h += ct(420, 44, '1999년 말부터, 눈높이가 낮아진 다음 해는 모두 상승', MU, 't16', wt=600)
h += box('b16', 460, 530, 1000, 290, R, ct(34, 46, '2023년 말, 또 낮아졌다 → 2024년', TX, w=1000) + '<div class="tx num" id="n16" style="left:0;width:1000px;top:110px;font-size:140px;color:%s;text-align:center">0%%</div>' % R, 'rgba(255,90,90,.08)')
scenes.append((16, h)); up('#h16', S(16) + .1); stg('[id^=k16_]', at(16, '12번'), .12); fade('#t16', at(16, '1999년부터')); pop('#b16', at(16, '그런데')); count('n16', at(16, '9.6퍼센트') - .3, .8, 0, -9.6, '', '%', 1); big(at(16, '9.6퍼센트'))
# 17 verdict3
h = header(17, '판정 3 · 거꾸로 가면 번다?') + box('a17', 360, 290, 1200, 250, Y, ct(80, 64, '12번 맞고 → 13번째에 깨졌다', TX, w=1200)) + stampdiv('sp17', 740, 640, '근거 약함', Y, 104, -5)
scenes.append((17, h)); up('#h17', S(17) + .1); stamp('#sp17', at(17, '근거')); pop('#a17', at(17, '12번'))

# 18 twist
h = ct(140, 56, '그럼 이 전망 숫자들은 대체 뭘까?', MU, 't18') + ct(260, 130, '반전', Y, 't18a') + ''.join(box(f'm18_{i}', 180 + i * 157, 520, 147, 190, 'rgba(255,255,255,.18)', ct(26, 32, t['y'], MU, w=147, wt=600) + ct(90, 44, f"{t['hi']:,}", TX, w=147)) for i, t in enumerate(TB)) + ct(750, 36, '해마다 가장 높은 전망', MU, 't18b', wt=600)
scenes.append((18, h)); up('#t18', S(18) + .1); stg('[id^=m18_]', at(18, '10년'), .1); fade('#t18b', at(18, '나란히')); up('#t18a', at(18, '뜻밖의')); big(at(18, '뜻밖의'))
# 19 pattern: 막대(당시 지수) + 노란 얹은 부분
h = header(19, '가장 높은 전망 = 그때 지수 + 9~34%', '파랑: 전망 직전 연말 코스피 · 노랑: 가장 높은 전망까지 얹은 폭')
for i, t in enumerate(TB):
    x = 190 + i * 157; hb = t['prev'] * .078; ht = (t['hi'] - t['prev']) * .078; yb = 770
    h += f'<div class="bu" id="u19_{i}" style="position:absolute;left:{x}px;top:{yb-hb:.0f}px;width:110px;height:{hb:.0f}px;background:#3E6AA8;border-radius:0 0 8px 8px"></div><div id="o19_{i}" style="position:absolute;left:{x}px;top:{yb-hb-ht:.0f}px;width:110px;height:{ht:.0f}px;background:{Y};border-radius:8px 8px 0 0"></div>'
    h += f'<div class="tx num" id="p19_{i}" style="left:{x-20}px;width:150px;text-align:center;top:{yb-hb-ht-50:.0f}px;font-size:36px;color:{Y}">+{t["ratio"]:.0f}%</div><div class="tx" style="left:{x-20}px;width:150px;text-align:center;top:782px;font-size:32px;color:{MU}">{t["y"]}</div>'
    if t['y'] in (2017, 2022): h += f'<div class="tx num" id="q19_{t["y"]}" style="left:{x-20}px;width:150px;text-align:center;top:{yb-hb+20:.0f}px;font-size:34px;color:#fff">{int(t["prev"]):,}</div>'
h += f'<div class="chip" id="c19" style="left:190px;top:320px;font-size:48px;border-color:{Y};color:{Y}">미래 ✕ → 지금 지수 + 조금 ✓</div>'
scenes.append((19, h)); up('#h19', S(19) + .1); up('#hs19', S(19) + .3); stg('[id^=u19_]', S(19) + .2, .05); stg('[id^=o19_]', at(19, '9퍼센트에서'), .06); stg('[id^=p19_]', at(19, '9퍼센트에서') + .3, .06); big(at(19, '34퍼센트')); pop('#q19_2017', at(19, '2,026일')); pop('#q19_2022', at(19, '2,977일')); pop('#c19', at(19, '지금 지수에'))
# 20 sorry
h = header(20, '전문가들도 안다', '출처: 이코노미스트 2022.12.29 · SBS Biz 2025.12.30') + f'<div class="pn" id="bk20" style="left:240px;top:290px;width:520px;height:530px;background:#F4F5F8;border-color:#D0D4DD">{ct(60, 38, "신영증권 리서치센터", "#5A6273", w=520, wt=600)}{ct(190, 78, "나의 실수", "#1B2230", w=520)}{ct(330, 40, "2022년부터 해마다", "#5A6273", w=520, wt=600)}</div>'
h += box('q20', 860, 360, 880, 300, Y, ct(50, 40, '2025년 말 보고서', MU, w=880, wt=600) + ct(120, 60, '코스피 4,000은', TX, w=880) + ct(200, 60, f'<span style="color:{Y}">상상도 못 했다</span>', TX, w=880))
scenes.append((20, h)); up('#h20', S(20) + .1); pop('#bk20', at(20, '신영증권은')); up('#hs20', at(20, '신영증권은')); pop('#q20', at(20, '코스피'))
# 21 2027
def hb(id_, y, w, col, lab, val): return f'<div class="tx" id="l{id_}" style="left:200px;top:{y}px;font-size:44px;color:{TX}">{lab}</div><div class="bar" id="{id_}" style="left:200px;top:{y+66}px;width:{w:.0f}px;height:84px;background:{col}"></div><div class="tx num" id="v{id_}" style="left:{222+w:.0f}px;top:{y+70}px;font-size:60px;color:{col}">{val}</div>'
h = header(21, '그런데 2027년 전망은 다르다', '전망: 뉴스투데이 2026.12.18 (센터장 18명 인터뷰)') + hb('a21', 290, 5064 * .115, '#5E93DC', '12월 11일 코스피', '5,064') + hb('b21', 480, 10500 * .115, Y, '가장 높은 2027년 전망', '1만 500') + box('c21', 200, 690, 1520, 140, R, ct(36, 54, f'지난 10년 +9~34% → 이번엔 <span style="color:{R}">+107%</span>', TX, w=1520))
scenes.append((21, h)); up('#h21', S(21) + .1); up('#hs21', S(21) + .3); up('#lb21', at(21, '가장')); grow('#b21', at(21, '가장')); up('#vb21', at(21, '1만')); up('#la21', at(21, '12월')); grow('#a21', at(21, '12월')); up('#va21', at(21, '12월') + .4); pop('#c21', at(21, '지난')); big(at(21, '없던'))
# 22 howto
h = header(22, '전망, 이렇게 보면 쓸모 있다') + box('a22', 180, 310, 740, 380, R, f'<div style="position:absolute;left:315px;top:40px">{ic("x", 110)}</div>' + ct(190, 60, '코스피 몇 간다', TX, w=740) + ct(280, 40, '숫자만 보기', MU, w=740, wt=600)) + box('b22', 1000, 310, 740, 380, G, f'<div style="position:absolute;left:315px;top:40px">{ic("check", 110)}</div>' + ct(190, 60, '왜? 언제 틀리나?', TX, w=740) + ct(280, 40, '근거와 조건 보기', MU, w=740, wt=600)) + chip('c22', 750, '"무엇이 달라지면 이 전망이 틀리나"', G, 46)
scenes.append((22, h)); up('#h22', S(22) + .1); pop('#a22', at(22, '숫자보다')); pop('#b22', at(22, '근거를')); pop('#c22', at(22, '무엇이'))
# 23 summary
rows = [('전망은 대체로 맞는다', '거짓에 가까움', R), ('올릴 때가 살 때', '2026년엔 거짓', R), ('거꾸로 가면 번다', '근거 약함', Y)]
h = header(23, '정리') + box('p23', 200, 270, 1520, 390, 'rgba(255,255,255,.14)', ''.join(f'<div class="tx" id="r23_{i}" style="left:60px;top:{50+i*110}px;font-size:50px;color:{TX}"><span class="nb">{i+1}</span>{a_} <span style="color:{c}">→ {b_}</span></div>' for i, (a_, b_, c) in enumerate(rows))) + chip('c23', 730, '전망 = 미래 ✕ · 지금을 비추는 거울 ✓', G, 52)
scenes.append((23, h)); up('#h23', S(23) + .1); pop('#p23', S(23) + .3); up('#r23_0', at(23, '전망은')); up('#r23_1', at(23, '올릴')); up('#r23_2', at(23, '거꾸로')); pop('#c23', at(23, '전망은', 1)); big(at(23, '거울에'))
# 24 ending
def m24(id_, x, v, s): return box(id_, x, 150, 560, 230, Y, ct(30, 38, s, MU, w=560, wt=600) + ct(90, 96, v, Y, w=560))
h = m24('a24', 240, '4,931', '2025년 말에 믿은 숫자') + m24('b24', 1120, '1만 2,600', '2026년 6월에 믿은 숫자') + box('c24', 610, 420, 700, 210, R, ct(24, 36, '둘 다 만난 숫자 (12월 11일)', MU, w=700, wt=600) + ct(76, 100, '5,064', R, w=700), 'rgba(255,90,90,.07)') + ct(680, 64, f'2027년 코스피, 여러분은 <span style="color:{Y}">몇</span>을 부르시겠어요?', TX, 't24') + chip('d24', 790, '💬 댓글에 적고 → 2027년 말에 직접 채점', G, 44)
scenes.append((24, h)); pop('#a24', S(24) + .2); pop('#b24', at(24, '1만')); pop('#c24', at(24, '결국')); big(at(24, '5,064를')); up('#t24', at(24, '2027년')); pop('#d24', at(24, '댓글에'))
