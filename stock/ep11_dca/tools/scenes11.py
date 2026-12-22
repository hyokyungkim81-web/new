# ======================= SCENES (11편 적립식) =======================
import math
YY = CD['yearly']; Y26 = CD['y26']; M26 = CD['m26']; PL = CD['pl']; PD = CD['pd']
def hbar(id_, x, y, w, col, h=46):
    return f'<div class="bar" id="{id_}" style="left:{x}px;top:{y}px;width:{w:.0f}px;height:{h}px;background:{col}"></div>'
def grow(sel, t, d=0.7, stg=0.0):
    A(f'tl.fromTo("{sel}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.out",stagger:{stg},immediateRender:false}},{t});')
    sfx.append(('sfx_001.mp3', t, 0.25))
def growy(sel, t, d=0.6, stg=0.0):
    A(f'tl.fromTo("{sel}",{{scaleY:0}},{{scaleY:1,duration:{d},ease:"power2.out",stagger:{stg},immediateRender:false}},{t});')
    sfx.append(('sfx_001.mp3', t, 0.25))
def stg(sel, t, s=0.08):
    A(f'tl.fromTo("{sel}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.25,stagger:{s},immediateRender:false}},{t});')
def cell(id_, x, y, w, h, top, bot, col, txtcol=None, op=1, bs=None):
    tc = txtcol or '#08121F'
    bs = bs or int(h*0.36)
    return (f'<div class="pn" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;background:{col};border-color:{col};opacity:{op}">'
            f'<div class="tx" style="left:0;width:{w}px;top:{int(h*0.12)}px;font-size:{int(h*0.22)}px;color:{tc};text-align:center;font-weight:600">{top}</div>'
            f'<div class="tx num" style="left:0;width:{w}px;top:{int(h*0.42)}px;font-size:{bs}px;color:{tc};text-align:center;text-shadow:none">{bot}</div></div>')
src_k = '코스피 지수 · 매달 첫 거래일 종가 매수 · 1997.1~2026.12.11 · 배당 제외 · 직접 계산'

# 1 s00 cold -------------------------------------------
n = 1
h = f'''
<div class="tx" id="t1t" style="left:0;width:1920px;top:110px;font-size:52px;color:{MU};text-align:center">2026년 1월, 같은 돈으로 코스피를 샀다</div>
<div class="pn" id="a1" style="left:180px;top:240px;width:740px;height:520px;border-color:{R};background:rgba(255,90,90,.07)">
 <div class="tx" style="left:0;width:740px;top:50px;font-size:56px;color:{TX};text-align:center">📅 매달 나눠 산 사람</div>
 <div class="tx num" id="n1a" style="left:0;width:740px;top:190px;font-size:170px;color:{R};text-align:center">0%</div>
 <div class="tx" style="left:0;width:740px;top:420px;font-size:36px;color:{MU};text-align:center;font-weight:600">1월~12월 12번 적립</div></div>
<div class="pn" id="b1" style="left:1000px;top:240px;width:740px;height:520px;border-color:{G};background:rgba(56,217,138,.07)">
 <div class="tx" style="left:0;width:740px;top:50px;font-size:56px;color:{TX};text-align:center">💰 1월에 한 번에 산 사람</div>
 <div class="tx num" id="n1b" style="left:0;width:740px;top:190px;font-size:170px;color:{G};text-align:center">0%</div>
 <div class="tx" style="left:0;width:740px;top:420px;font-size:36px;color:{MU};text-align:center;font-weight:600">1월 2일 한 번</div></div>
<div class="tx" id="t1s" style="left:0;width:1920px;top:820px;font-size:30px;color:{MU};text-align:center;font-weight:600">{src_k}</div>'''
scenes.append((n, h))
fade('#t1t', S(1)); pop('#a1', at(1, '매달')); count('n1a', at(1, '마이너스'), 1.0, 0, -16.6, '', '%', 1); big(at(1, '마이너스'))
pop('#b1', at(1, '그런데')); count('n1b', at(1, '플러스'), 1.0, 0, 17.5, '+', '%', 1); big(at(1, '플러스')); fade('#t1s', at(1, '그런데'))

# 2 s01 hook -------------------------------------------
n = 2
h = f'''
<div class="pn" id="p2" style="left:460px;top:150px;width:1000px;height:330px;background:#F4F5F8;border-color:#D0D4DD;transform:rotate(-2deg)">
 <div class="tx" style="left:60px;top:40px;font-size:40px;color:#5A6273;font-weight:600">2026 새해 결심 ✍️</div>
 <div class="tx" style="left:60px;top:120px;font-size:62px;color:#1B2230">1. 매달 꾸준히 주식 사기</div>
 <div class="tx" style="left:60px;top:220px;font-size:44px;color:#9AA1AE;font-weight:600">2. 운동하기 &nbsp; 3. 책 읽기</div></div>
<div class="tx" id="t2a" style="left:0;width:1920px;top:560px;font-size:80px;color:{TX};text-align:center">"적립식이면 <span style="color:{Y}">무조건</span> 번다"</div>
<div class="chip" id="c2" style="left:50%;top:740px;transform:translateX(-50%);font-size:54px;border-color:{R};color:{R}">그런데 올해는 꾸준히 산 사람이 졌다</div>'''
scenes.append((n, h))
pop('#p2', S(2) + 0.1); up('#t2a', at(2, '적립식이면')); pop('#c2', at(2, '그런데')); big(at(2, '졌어요'))

# 3 s02 promise ----------------------------------------
n = 3
cards = [('적립식은', '정말 안 잃을까?', R), ('몇 년을 해야', '안전할까?', Y), ('적립식의', '진짜 무기는?', G)]
ch3 = ''.join(f'<div class="pn" id="c3_{i}" style="left:{180 + i*530}px;top:330px;width:490px;height:380px;border-color:{c}"><div class="tx" style="left:0;width:490px;top:40px;font-size:90px;color:{c};text-align:center">{i+1}</div><div class="tx" style="left:0;width:490px;top:170px;font-size:46px;color:{TX};text-align:center">{a}</div><div class="tx" style="left:0;width:490px;top:250px;font-size:42px;color:{MU};text-align:center;font-weight:600">{b}</div></div>' for i, (a, b, c) in enumerate(cards))
h = f'''<div class="tx" id="t3a" style="left:0;width:1920px;top:170px;font-size:72px;color:{TX};text-align:center">코스피 30년, 직접 계산했습니다</div>{ch3}'''
scenes.append((n, h))
up('#t3a', S(3) + 0.1); pop('#c3_0', at(3, '적립식은')); pop('#c3_1', at(3, '몇 년')); pop('#c3_2', at(3, '그리고'))

# 4 s03 disclaimer -------------------------------------
n = 4
h = f'''
<div id="w4" style="position:absolute;left:880px;top:250px">{ic('warn', 160)}</div>
<div class="tx" id="t4a" style="left:0;width:1920px;top:460px;font-size:64px;color:{TX};text-align:center">종목 추천이 아닙니다</div>
<div class="tx" id="t4b" style="left:0;width:1920px;top:570px;font-size:44px;color:{MU};text-align:center;font-weight:600">투자 판단은 본인 몫 · 과거 결과가 미래를 보장하지 않습니다</div>'''
scenes.append((n, h))
pop('#w4', S(4) + 0.1); up('#t4a', at(4, '이 영상은')); up('#t4b', at(4, '투자'))

# 5 s04 origin -----------------------------------------
n = 5
h = f'''
{header(5, '매달 같은 금액, 누가 알렸나', '출처: CFA Institute Enterprising Investor (2020)')}
<div class="pn" id="bk5" style="left:240px;top:290px;width:520px;height:560px;background:#1F3B5C;border-color:#2E5583">
 <div class="tx" style="left:0;width:520px;top:70px;font-size:38px;color:#C9D6E8;text-align:center;font-weight:600">BENJAMIN GRAHAM</div>
 <div class="tx" style="left:0;width:520px;top:180px;font-size:58px;color:#FFFFFF;text-align:center">The Intelligent</div>
 <div class="tx" style="left:0;width:520px;top:250px;font-size:58px;color:#FFFFFF;text-align:center">Investor</div>
 <div class="tx" style="left:0;width:520px;top:350px;font-size:44px;color:{Y};text-align:center">현명한 투자자</div>
 <div class="tx num" style="left:0;width:520px;top:450px;font-size:44px;color:#C9D6E8;text-align:center">1949</div></div>
<div class="pn" id="q5" style="left:860px;top:330px;width:880px;height:220px;border-color:{Y}">
 <div class="tx" style="left:50px;top:40px;font-size:50px;color:{TX}">매달·분기마다 <span style="color:{Y}">같은 금액</span>을</div>
 <div class="tx" style="left:50px;top:120px;font-size:50px;color:{TX}">주식에 넣는 방법</div></div>
<div class="chip" id="c5" style="left:860px;top:620px;font-size:48px;border-color:{G};color:{G}">워렌 버핏의 스승</div>'''
scenes.append((n, h))
up('#h5', S(5) + 0.1); up('#hs5', S(5) + 0.3); pop('#q5', at(5, '매달')); pop('#bk5', at(5, '벤저민')); pop('#c5', at(5, '워렌'))

# 6 s05 rule -------------------------------------------
n = 6
coins = ''.join(f'<div class="tx" id="co6_{i}" style="left:{230 + i*122}px;top:430px;font-size:80px">🪙</div>' for i, _ in enumerate(range(12)))
h = f'''
{header(6, '계산 규칙')}
<div class="tx" id="t6a" style="left:180px;top:300px;font-size:52px;color:{TX}">매달 첫 거래일, <span style="color:{Y}">같은 돈</span>으로 코스피 매수</div>
{coins}
<div class="tx" id="t6m" style="left:230px;top:540px;font-size:34px;color:{MU};font-weight:600">1월 &nbsp;2월 &nbsp;3월 &nbsp; … &nbsp; 12월 &nbsp; → &nbsp; 1997년 1월부터 360번</div>
<div class="chip" id="c6" style="left:180px;top:680px;font-size:44px;border-color:{MU};color:{MU}">배당 ✕ · 수수료 ✕ (가격 지수만)</div>'''
scenes.append((n, h))
up('#h6', S(6) + 0.1); up('#t6a', at(6, '1997년')); stg('[id^=co6_]', at(6, '1997년'), 0.12); fade('#t6m', at(6, '샀어요')); pop('#c6', at(6, '배당'))

# 7 s06 2026 path --------------------------------------
n = 7
cx, cy, cw, chh = 200, 300, 1500, 480
lo, hi = 3800, 9600
def X(i, N): return cx + cw * i / (N - 1)
def Yv(v): return cy + chh - chh * (v - lo) / (hi - lo)
pth = ''.join(('M' if i == 0 else 'L') + f'{X(i, len(Y26)):.1f},{Yv(v):.1f}' for i, (d, v) in enumerate(Y26))
ipk = max(range(len(Y26)), key=lambda i: Y26[i][1])
h = f'''
{header(7, '2026년 코스피', '코스피 지수 종가 · 12월 11일까지')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">
 <line x1="{cx}" y1="{cy+chh}" x2="{cx+cw}" y2="{cy+chh}" stroke="#2A3A55" stroke-width="3"/>
 <path id="ln7" d="{pth}" stroke="{B}" stroke-width="7" fill="none" pathLength="1" stroke-linejoin="round"/></svg>
<div class="tx num" id="a7" style="left:{X(0,len(Y26))-20:.0f}px;top:{Yv(Y26[0][1])+20:.0f}px;font-size:50px;color:{TX}">1월 4,309</div>
<div class="tx num" id="b7" style="left:{X(ipk,len(Y26))-150:.0f}px;top:{Yv(Y26[ipk][1])-80:.0f}px;font-size:56px;color:{Y}">6월 9,114 ▲두 배</div>
<div class="tx num" id="c7" style="left:{X(len(Y26)-1,len(Y26))-300:.0f}px;top:{Yv(Y26[-1][1])+30:.0f}px;font-size:50px;color:{R}">12/11 5,064</div>'''
scenes.append((n, h))
up('#h7', S(7) + 0.1); up('#hs7', S(7) + 0.3); pop('#a7', at(7, '1월')); draw('#ln7', at(7, '1월') + 0.3, at(7, '내려왔죠') - at(7, '1월'))
pop('#b7', at(7, '6월')); pop('#c7', at(7, '12월')); big(at(7, '12월'))

# 8 s07 why — 12 buys ----------------------------------
n = 8
cells8 = ''
for i, (d, v) in enumerate(M26):
    r = (5064.32 / v - 1) * 100
    col = '#2E8F5E' if r > 0 else '#B03A3A'
    cells8 += cell(f'm8_{i}', 150 + i * 135, 330, 122, 210, f'{int(d[5:7])}월', f'{r:+.0f}%', col, '#FFFFFF', bs=40)
h = f'''
{header(8, '달마다 산 값 → 지금(12/11) 수익률')}
{cells8}
<div class="tx" id="t8" style="left:150px;top:590px;font-size:48px;color:{TX}">12번 중 <span style="color:{R}">9번</span>이 지금보다 비싼 값</div>
<div class="pn" id="p8" style="left:150px;top:690px;width:1600px;height:150px;border-color:{R}"><div class="tx" style="left:50px;top:44px;font-size:50px;color:{TX}">6월 8,788에 넣은 돈 → <span class="num" style="color:{R}">−42%</span> &nbsp;·&nbsp; 1월 4,309에 한 번 → <span class="num" style="color:{G}">+17.5%</span></div></div>'''
scenes.append((n, h))
up('#h8', S(8) + 0.1); stg('[id^=m8_]', S(8) + 0.2, 0.1); up('#t8', at(8, '아홉')); pop('#p8', at(8, '6월')); big(at(8, '6월'))

# 9 s08 29 years ---------------------------------------
n = 9
def yg(prefix, x0, y0, sz=86, gap=12, cols=15):
    o = ''
    for i, d in enumerate([d for d in YY if d['y'] < 2026]):
        c, r = i % cols, i // cols
        v = d['dca1']; col = '#3A4A66'
        o += (f'<div class="pn {prefix}c" id="{prefix}{i}" data-v="{v}" style="left:{x0 + c*(sz+gap)}px;top:{y0 + r*(sz+gap)}px;width:{sz}px;height:{sz}px;border-radius:14px;background:{col};border-color:{col}">'
              f'<div class="tx" style="left:0;width:{sz}px;top:{sz//2-16}px;font-size:28px;color:#B8C4D8;text-align:center">{str(d["y"])[2:]}</div></div>')
    return o
h = f'''
{header(9, '1월에 시작해 1년 적립 · 29번', src_k)}
{yg('q9_', 180, 320)}
<div class="tx" id="t9" style="left:180px;top:560px;font-size:34px;color:{MU};font-weight:600">숫자 = 시작한 해 (1997 ~ 2025)</div>'''
scenes.append((n, h))
up('#h9', S(9) + 0.1); up('#hs9', S(9) + 0.3); stg('[id^=q9_]', at(9, '1월에'), 0.06); fade('#t9', at(9, '1997년'))

# 10 s09 loss 11 ---------------------------------------
n = 10
L = [d for d in YY if d['y'] < 2026]
g10 = ''
for i, d in enumerate(L):
    c, r = i % 15, i // 15
    col = G if d['dca1'] > 0 else R
    g10 += (f'<div class="pn" id="g10_{i}" style="left:{180 + c*98}px;top:{300 + r*98}px;width:86px;height:86px;border-radius:14px;background:{col};border-color:{col}">'
            f'<div class="tx" style="left:0;width:86px;top:12px;font-size:24px;color:#08121F;text-align:center">{str(d["y"])[2:]}</div>'
            f'<div class="tx num" style="left:0;width:86px;top:44px;font-size:22px;color:#08121F;text-align:center;text-shadow:none">{d["dca1"]:+.0f}</div></div>')
h = f'''
{header(10, '29번 중 손실은?', src_k)}
{g10}
<div class="pn" id="p10" style="left:180px;top:560px;width:760px;height:250px;border-color:{R}">
 <div class="tx" style="left:0;width:760px;top:30px;font-size:40px;color:{MU};text-align:center;font-weight:600">1년 적립 손실</div>
 <div class="tx num" id="n10" style="left:0;width:760px;top:100px;font-size:110px;color:{R};text-align:center">0번</div></div>
<div class="pn" id="p10b" style="left:1000px;top:560px;width:740px;height:250px;border-color:{R};background:rgba(255,90,90,.08)">
 <div class="tx" style="left:0;width:740px;top:30px;font-size:40px;color:{MU};text-align:center;font-weight:600">2008년 1월 시작</div>
 <div class="tx num" style="left:0;width:740px;top:100px;font-size:110px;color:{R};text-align:center">−26%</div></div>'''
scenes.append((n, h))
up('#h10', S(10) + 0.1); up('#hs10', S(10) + 0.3); stg('[id^=g10_]', S(10) + 0.2, 0.04)
pop('#p10', at(10, '29번')); count('n10', at(10, '11번'), 0.8, 0, 11, '', '번 / 29'); big(at(10, '11번')); pop('#p10b', at(10, '2008년'))

# 11 s10 verdict1 --------------------------------------
n = 11
h = f'''
{header(11, '판정 1 · 적립식이면 무조건 번다?')}
<div class="pn" id="a11" style="left:460px;top:290px;width:1000px;height:300px;border-color:{R}"><div style="position:absolute;left:80px;top:95px">{ic('x', 110)}</div><div class="tx" style="left:240px;top:70px;font-size:56px;color:{TX}">1년 적립 · 29번 중 11번 손실</div><div class="tx" style="left:240px;top:160px;font-size:42px;color:{MU};font-weight:600">올해도 −16.6%</div></div>
{stampdiv('sp11', 790, 660, '거짓', R, 120, -6)}'''
scenes.append((n, h))
up('#h11', S(11) + 0.1); pop('#a11', at(11, '적립식이면')); stamp('#sp11', at(11, '거짓입니다'))

# 12 s11 sub -------------------------------------------
n = 12
h = f'''
<div class="tx" id="t12a" style="left:0;width:1920px;top:250px;font-size:66px;color:{TX};text-align:center">다들 하는 말 → <span style="color:{Y}">숫자로 직접 확인</span></div>
<div class="pn" id="b12" style="left:710px;top:450px;width:500px;height:160px;border-radius:80px;background:#E8343A;border-color:#E8343A"><div class="tx" style="left:0;width:500px;top:42px;font-size:70px;color:#FFFFFF;text-align:center">구독</div></div>
<div class="tx" id="t12b" style="left:0;width:1920px;top:680px;font-size:42px;color:{MU};text-align:center;font-weight:600">다음 검증도 바로 보실 수 있어요</div>'''
scenes.append((n, h))
up('#t12a', S(12) + 0.1); pop('#b12', at(12, '구독해')); up('#t12b', at(12, '다음'))

# 13 s12 long q ----------------------------------------
n = 13
yrs = ['3년', '5년', '10년', '20년']
ch13 = ''.join(f'<div class="chip" id="y13_{i}" style="left:{300 + i*340}px;top:560px;font-size:64px;border-color:{Y};color:{Y}">{y}</div>' for i, y in enumerate(yrs))
h = f'''
{header(13, '두 번째 말')}
<div class="pn" id="q13" style="left:260px;top:280px;width:1400px;height:200px;border-color:{Y}"><div class="tx" style="left:0;width:1400px;top:56px;font-size:76px;color:{TX};text-align:center">그래도 <span style="color:{Y}">오래 하면</span> 무조건 번다</div></div>
{ch13}
<div class="tx" id="t13" style="left:0;width:1920px;top:740px;font-size:44px;color:{MU};text-align:center;font-weight:600">아무 달에나 시작 → 몇 년씩 이어 가기</div>'''
scenes.append((n, h))
up('#h13', S(13) + 0.1); pop('#q13', at(13, '그래도')); up('#t13', at(13, '아무'))
for i, y in enumerate(yrs): pop(f'#y13_{i}', at(13, y if i < 3 else '20년'))

# 14 s13 long a ----------------------------------------
n = 14
rates = [('1년', 38, '349번 중 134번'), ('3년', 28, '325번 중 91번'), ('5년', 13, '301번 중 39번'), ('10년', 2, '241번 중 4번'), ('20년', 0, '121번 중 0번')]
b14 = ''
for i, (y, r, sub) in enumerate(rates):
    yy = 300 + i * 110
    b14 += (f'<div class="tx" id="l14_{i}" style="left:200px;top:{yy}px;font-size:50px;color:{TX}">{y}</div>'
            + hbar(f'b14_{i}', 400, yy + 4, max(r * 24, 6), R if r > 5 else (Y if r > 0 else G), 56)
            + f'<div class="tx num" id="v14_{i}" style="left:{430 + max(r*24, 6):.0f}px;top:{yy}px;font-size:50px;color:{TX}">{r}% <span style="font-size:32px;color:{MU};font-weight:600">({sub})</span></div>')
h = f'''
{header(14, '기간별 손실 확률', src_k)}
{b14}'''
scenes.append((n, h))
up('#h14', S(14) + 0.1); up('#hs14', S(14) + 0.3)
up('#l14_0', S(14) + 0.2); grow('#b14_0', S(14) + 0.3); up('#v14_0', S(14) + 0.5)
for i, ph in [(1, '3년이면'), (2, '5년이면'), (3, '10년은'), (4, '20년은')]:
    up(f'#l14_{i}', at(14, ph)); grow(f'#b14_{i}', at(14, ph)); up(f'#v14_{i}', at(14, ph) + 0.3)
big(at(14, '20년은'))

# 15 s14 boxpi -----------------------------------------
n = 15
h = f'''
{header(15, '예외: 박스피 10년', src_k)}
<div class="pn" id="a15" style="left:180px;top:300px;width:560px;height:300px;border-color:{MU}"><div class="tx" style="left:0;width:560px;top:40px;font-size:40px;color:{MU};text-align:center;font-weight:600">시작</div><div class="tx num" style="left:0;width:560px;top:110px;font-size:90px;color:{TX};text-align:center">2011.1</div></div>
<div class="tx" id="ar15" style="left:780px;top:380px;font-size:70px;color:{MU}">→ 111번 →</div>
<div class="pn" id="b15" style="left:1180px;top:300px;width:560px;height:300px;border-color:{R};background:rgba(255,90,90,.08)"><div class="tx" style="left:0;width:560px;top:40px;font-size:40px;color:{MU};text-align:center;font-weight:600">2020.3 코로나 폭락</div><div class="tx num" id="n15" style="left:0;width:560px;top:110px;font-size:110px;color:{R};text-align:center">0%</div></div>
<div class="chip" id="c15" style="left:50%;top:700px;transform:translateX(-50%);font-size:48px;border-color:{R};color:{R}">9년 넘게 꼬박꼬박 넣고도 마이너스</div>'''
scenes.append((n, h))
up('#h15', S(15) + 0.1); up('#hs15', S(15) + 0.3); pop('#a15', at(15, '2011년')); up('#ar15', at(15, '9년')); pop('#b15', at(15, '2020년'))
count('n15', at(15, '마이너스'), 0.8, 0, -29.3, '', '%', 1); big(at(15, '마이너스')); pop('#c15', at(15, '박스피'))

# 16 s15 verdict2 --------------------------------------
n = 16
h = f'''
{header(16, '판정 2 · 오래 하면 번다?')}
<div class="pn" id="a16" style="left:180px;top:290px;width:740px;height:330px;border-color:{G}"><div class="tx" style="left:0;width:740px;top:40px;font-size:40px;color:{MU};text-align:center;font-weight:600">10년 손실 확률</div><div class="tx num" style="left:0;width:740px;top:120px;font-size:120px;color:{G};text-align:center">2%</div></div>
<div class="pn" id="b16" style="left:1000px;top:290px;width:740px;height:330px;border-color:{Y}"><div class="tx" style="left:0;width:740px;top:40px;font-size:40px;color:{MU};text-align:center;font-weight:600">하지만 2011년 시작</div><div class="tx num" style="left:0;width:740px;top:120px;font-size:120px;color:{R};text-align:center">−29%</div><div class="tx" style="left:0;width:740px;top:260px;font-size:32px;color:{MU};text-align:center;font-weight:600">9년 3개월 뒤</div></div>
{stampdiv('sp16', 700, 670, '대체로 맞음', G, 100, -6)}'''
scenes.append((n, h))
up('#h16', S(16) + 0.1); pop('#a16', at(16, '오래')); stamp('#sp16', at(16, '대체로')); pop('#b16', at(16, '다만'))

# 17 s16 vs q ------------------------------------------
n = 17
h = f'''
{header(17, '세 번째 말 · 적립식이 한 번에보다 낫다?')}
<div class="pn" id="a17" style="left:180px;top:300px;width:740px;height:400px;border-color:{G}">
 <div class="tx" style="left:0;width:740px;top:50px;font-size:120px;text-align:center">💰</div>
 <div class="tx" style="left:0;width:740px;top:220px;font-size:52px;color:{TX};text-align:center">첫 달에 한 번에</div>
 <div class="tx" style="left:0;width:740px;top:300px;font-size:36px;color:{MU};text-align:center;font-weight:600">120개월 치를 한꺼번에</div></div>
<div class="tx" id="vs17" style="left:930px;top:450px;font-size:60px;color:{MU}">vs</div>
<div class="pn" id="b17" style="left:1000px;top:300px;width:740px;height:400px;border-color:{B}">
 <div class="tx" style="left:0;width:740px;top:50px;font-size:120px;text-align:center">📅</div>
 <div class="tx" style="left:0;width:740px;top:220px;font-size:52px;color:{TX};text-align:center">10년 동안 매달</div>
 <div class="tx" style="left:0;width:740px;top:300px;font-size:36px;color:{MU};text-align:center;font-weight:600">120번 나눠서</div></div>'''
scenes.append((n, h))
up('#h17', S(17) + 0.1); pop('#b17', at(17, '적립식이')); pop('#a17', at(17, '같은 돈을')); fade('#vs17', at(17, '같은 돈을'))

# 18 s17 vs a ------------------------------------------
n = 18
C18 = 2 * math.pi * 120
h = f'''
{header(18, '적립식이 이긴 경우', src_k)}
<div class="pn" id="p18" style="left:180px;top:280px;width:640px;height:560px">
 <div class="tx" style="left:0;width:640px;top:30px;font-size:38px;color:{MU};text-align:center;font-weight:600">10년 구간 241번 중</div>
 <svg width="300" height="300" style="position:absolute;left:170px;top:100px"><circle cx="150" cy="150" r="120" stroke="#2A3A55" stroke-width="44" fill="none"/>
 <circle id="dn18" cx="150" cy="150" r="120" stroke="{B}" stroke-width="44" fill="none" stroke-dasharray="{C18*20/241:.1f} {C18:.1f}" transform="rotate(-90 150 150)"/></svg>
 <div class="tx num" style="left:0;width:640px;top:214px;font-size:64px;color:{B};text-align:center">8%</div>
 <div class="tx" style="left:0;width:640px;top:440px;font-size:50px;color:{TX};text-align:center">20번만 이김</div></div>
<div class="tx" id="t18" style="left:920px;top:300px;font-size:46px;color:{TX}">30년 전체 (1997.1 ~ 지금)</div>
<div class="tx" id="la18" style="left:920px;top:420px;font-size:44px;color:{G}">💰 한 번에</div>{hbar('ba18', 1180, 420, 7.75*65, G, 60)}<div class="tx num" id="va18" style="left:{1200+7.75*65:.0f}px;top:416px;font-size:56px;color:{G}">7.7배</div>
<div class="tx" id="lb18" style="left:920px;top:560px;font-size:44px;color:{B}">📅 매달</div>{hbar('bb18', 1180, 560, 4.02*65, B, 60)}<div class="tx num" id="vb18" style="left:{1200+4.02*65:.0f}px;top:556px;font-size:56px;color:{B}">4.0배</div>'''
scenes.append((n, h))
up('#h18', S(18) + 0.1); up('#hs18', S(18) + 0.3); pop('#p18', S(18) + 0.2)
A(f'tl.fromTo("#dn18",{{strokeDashoffset:{C18*20/241:.1f}}},{{strokeDashoffset:0,duration:1.0,ease:"power2.out",immediateRender:false}},{at(18, "20번")});')
A(f'tl.set("#dn18",{{strokeDashoffset:{C18*20/241:.1f}}},0);'); big(at(18, '8퍼센트뿐이었어요'))
up('#t18', at(18, '30년')); up('#la18', at(18, '한 번에')); grow('#ba18', at(18, '한 번에')); up('#va18', at(18, '7.7배'))
up('#lb18', at(18, '매달')); grow('#bb18', at(18, '매달')); up('#vb18', at(18, '4배'))

# 19 s18 verdict3 --------------------------------------
n = 19
h = f'''
{header(19, '판정 3 · 적립식이 더 번다?')}
<div class="pn" id="a19" style="left:360px;top:290px;width:1200px;height:300px;border-color:{Y}"><div class="tx" style="left:0;width:1200px;top:70px;font-size:54px;color:{TX};text-align:center">오르는 시장에선 <span style="color:{G}">먼저 넣은 돈</span>이</div><div class="tx" style="left:0;width:1200px;top:160px;font-size:54px;color:{TX};text-align:center">더 오래 일한다</div></div>
<div class="tx" id="t19" style="left:0;width:1920px;top:620px;font-size:32px;color:{MU};text-align:center;font-weight:600">뱅가드(2012): 목돈은 한 번에 넣는 게 3번 중 2번 유리</div>
{stampdiv('sp19', 740, 700, '근거 약함', Y, 100, -6)}'''
scenes.append((n, h))
up('#h19', S(19) + 0.1); stamp('#sp19', at(19, '근거')); pop('#a19', at(19, '오르는')); fade('#t19', at(19, '오르는') + 0.5)

# 20 s19 twist -----------------------------------------
n = 20
h = f'''
<div class="tx" id="t20q" style="left:0;width:1920px;top:110px;font-size:52px;color:{MU};text-align:center">그럼 적립식은 쓸모없을까?</div>
<div class="tx" id="t20a" style="left:0;width:1920px;top:220px;font-size:110px;color:{Y};text-align:center">반전</div>
<div class="pn" id="p20" style="left:460px;top:420px;width:1000px;height:360px;border-color:{R};background:rgba(255,90,90,.07)">
 <div class="tx" style="left:0;width:1000px;top:40px;font-size:44px;color:{MU};text-align:center;font-weight:600">최악의 순간에 시작한다면</div>
 <div class="tx num" style="left:0;width:1000px;top:120px;font-size:100px;color:{TX};text-align:center">2007.11 · 2,063</div>
 <div class="tx" style="left:0;width:1000px;top:260px;font-size:46px;color:{R};text-align:center">금융위기 직전 꼭대기</div></div>'''
scenes.append((n, h))
up('#t20q', S(20) + 0.1); up('#t20a', at(20, '최악의') - 0.2); big(at(20, '최악의')); pop('#p20', at(20, '2007년'))

# 21 s20 recover — 두 선 -------------------------------
n = 21
cx, cy, cw, chh = 200, 290, 1520, 500
lo, hi = -60, 25
def Yp(v): return cy + chh - chh * (v - lo) / (hi - lo)
def pp(P): return ''.join(('M' if i == 0 else 'L') + f'{cx + cw*i/(len(P)-1):.1f},{Yp(v):.1f}' for i, (d, v) in enumerate(P))
def xi(P, date): return cx + cw * next(i for i, (d, v) in enumerate(P) if d >= date) / (len(P) - 1)
h = f'''
{header(21, '2007년 11월 꼭대기에서 시작', '평가 손익 · 코스피 지수 · 직접 계산')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">
 <line x1="{cx}" y1="{Yp(0):.1f}" x2="{cx+cw}" y2="{Yp(0):.1f}" stroke="#8A9BB8" stroke-width="3" stroke-dasharray="10 8"/>
 <path id="pl21" d="{pp(PL)}" stroke="{R}" stroke-width="7" fill="none" pathLength="1" stroke-linejoin="round"/>
 <path id="pd21" d="{pp(PD)}" stroke="{G}" stroke-width="7" fill="none" pathLength="1" stroke-linejoin="round"/></svg>
<div class="tx" id="z21" style="left:{cx+cw-90}px;top:{Yp(0)-50:.0f}px;font-size:34px;color:{MU}">본전</div>
<div class="tx num" id="ll21" style="left:{xi(PL,'2008-10-24')-60:.0f}px;top:{Yp(-54.5)+12:.0f}px;font-size:44px;color:{R}">💰 −54%</div>
<div class="tx num" id="ld21" style="left:{xi(PD,'2008-10-24')-300:.0f}px;top:{Yp(-44.7)-60:.0f}px;font-size:44px;color:{G}">📅 −45%</div>
<div class="chip" id="rd21" style="left:260px;top:300px;font-size:38px;border-color:{G};color:{G}">매달: 1년 8개월 만에 본전</div>
<div class="chip" id="rl21" style="left:1120px;top:760px;font-size:38px;border-color:{R};color:{R}">한 번에: 3년 2개월 만에 본전</div>'''
scenes.append((n, h))
up('#h21', S(21) + 0.1); up('#hs21', S(21) + 0.3); fade('#z21', S(21) + 0.3)
draw('#pl21', at(21, '한 번에'), 2.5); pop('#ll21', at(21, '마이너스')); pop('#rl21', at(21, '본전까지'))
draw('#pd21', at(21, '매달'), 2.5); pop('#ld21', at(21, '마이너스', 1)); pop('#rd21', at(21, '1년')); big(at(21, '1년'))

# 22 s21 graham ----------------------------------------
n = 22
h = f'''
{header(22, '그레이엄의 단서', '출처: 그레이엄 1962년 글 (Novel Investor 인용)')}
<div class="pn" id="a22" style="left:180px;top:290px;width:1560px;height:150px;border-color:{G}"><div class="tx" style="left:50px;top:44px;font-size:50px;color:{TX}">떨어질 때 <span style="color:{G}">싸게 많이</span> 사 둠 → 회복이 빠름</div></div>
<div class="pn" id="q22" style="left:180px;top:490px;width:1560px;height:320px;border-color:{Y};background:rgba(255,210,60,.06)">
 <div class="tx" style="left:60px;top:40px;font-size:40px;color:{MU};font-style:italic;font-weight:600">"…adhered to conscientiously and courageously</div>
 <div class="tx" style="left:60px;top:100px;font-size:40px;color:{MU};font-style:italic;font-weight:600">  under all intervening conditions."</div>
 <div class="tx" style="left:60px;top:190px;font-size:52px;color:{Y}">어떤 상황에서도 성실하고 용감하게 지킬 때만</div></div>'''
scenes.append((n, h))
up('#h22', S(22) + 0.1); up('#hs22', at(22, '그런데')); pop('#a22', S(22) + 0.2); pop('#q22', at(22, '어떤'))

# 23 s22 summary ---------------------------------------
n = 23
rows = [('1년이면 무조건 번다', '거짓 (29번 중 11번 손실)', R), ('오래 하면 번다', '대체로 맞음 (10년 2%만 손실)', G), ('한 번에보다 낫다', '근거 약함 (10년 8%만 이김)', Y)]
rh = ''.join(f'<div class="tx" id="r23_{i}" style="left:60px;top:{50 + i*110}px;font-size:46px;color:{TX}"><span class="nb">{i+1}</span>{a} <span style="color:{c}">→ {b}</span></div>' for i, (a, b, c) in enumerate(rows))
h = f'''
{header(23, '정리')}
<div class="pn" id="p23" style="left:200px;top:270px;width:1520px;height:390px">{rh}</div>
<div class="chip" id="c23" style="left:50%;top:720px;transform:translateX(-50%);font-size:52px;border-color:{G};color:{G}">진짜 무기 = 수익률 ✕ · 회복 속도 ✓</div>'''
scenes.append((n, h))
up('#h23', S(23) + 0.1); pop('#p23', S(23) + 0.3)
up('#r23_0', at(23, '1년이면')); up('#r23_1', at(23, '오래')); up('#r23_2', at(23, '한 번에보다')); pop('#c23', at(23, '적립식의')); big(at(23, '회복'))

# 24 s23 ending — 미러링 -------------------------------
n = 24
past = [d for d in YY if d['y'] < 2026 and d['dca1'] < 0]
pc = ''.join(cell(f'p24_{i}', 160 + i * 147, 470, 135, 170, f"{d['y']}", f"+{d['dca_to_now']:.0f}%", '#2E8F5E', '#FFFFFF', bs=34) for i, d in enumerate(past))
h = f'''
<div class="pn" id="a24" style="left:560px;top:110px;width:800px;height:250px;border-color:{R};background:rgba(255,90,90,.07)">
 <div class="tx" style="left:0;width:800px;top:30px;font-size:40px;color:{MU};text-align:center;font-weight:600">2026년 1월 시작 · 지금</div>
 <div class="tx num" style="left:0;width:800px;top:90px;font-size:130px;color:{R};text-align:center">−16.6%</div></div>
<div class="tx" id="t24" style="left:160px;top:400px;font-size:40px;color:{TX}">1년 만에 잃었던 해에 시작 → 멈추지 않았다면 지금</div>
{pc}
<div class="tx" id="w24" style="left:0;width:1920px;top:680px;font-size:30px;color:{MU};text-align:center;font-weight:600">※ 과거 결과가 미래를 보장하지 않습니다 · 12월 11일 기준</div>
<div class="chip" id="c24a" style="left:520px;top:760px;font-size:50px;border-color:{R};color:{R}">✋ 멈춘다</div>
<div class="chip" id="c24b" style="left:1080px;top:760px;font-size:50px;border-color:{G};color:{G}">▶ 계속한다</div>'''
scenes.append((n, h))
pop('#a24', S(24) + 0.2); up('#t24', at(24, '과거에')); stg('[id^=p24_]', at(24, '멈추지'), 0.1); big(at(24, '플러스예요'))
fade('#w24', at(24, '물론')); pop('#c24a', at(24, '멈추시겠어요')); pop('#c24b', at(24, '계속하시겠어요'))
