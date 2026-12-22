# ======================= SCENES (9편 로스 카메론 RSI) =======================
import math
def axis(cx, cy, cw, ch): return f'<line x1="{cx}" y1="{cy+ch}" x2="{cx+cw}" y2="{cy+ch}" stroke="#2A3A55" stroke-width="2"/>'
def hbar(id_, x, y, w, col, h=46):
    return f'<div class="bar" id="{id_}" style="left:{x}px;top:{y}px;width:{w:.0f}px;height:{h}px;background:{col}"></div>'
def grow(sel, t, d=0.7, stg=0.0):
    A(f'tl.fromTo("{sel}",{{scaleX:0}},{{scaleX:1,duration:{d},ease:"power2.out",stagger:{stg},immediateRender:false}},{t});')
    sfx.append(('sfx_001.mp3', t, 0.25))
def growy(sel, t, d=0.6, stg=0.0):
    A(f'tl.fromTo("{sel}",{{scaleY:0}},{{scaleY:1,duration:{d},ease:"power2.out",stagger:{stg},immediateRender:false}},{t});')
def stg(sel, t, s=0.08):
    A(f'tl.fromTo("{sel}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.25,stagger:{s},immediateRender:false}},{t});')
TA = CD['tradesA']; TB = CD['tradesB']
def grid29(prefix, x0, y0, sz=74, gap=14, cols=15, mark=True):
    o = ''
    for i, tr in enumerate(TA):
        c, r = i % cols, i // cols
        col = G if tr[2] > 0 else R
        o += f'<div class="pn" id="{prefix}{i}" style="left:{x0 + c*(sz+gap)}px;top:{y0 + r*(sz+gap)}px;width:{sz}px;height:{sz}px;border-radius:14px;background:{col};border-color:{col};opacity:.95"></div>'
    return o
def person(col=TX, s=260):
    return (f'<svg viewBox="0 0 200 200" width="{s}" height="{s}"><rect x="10" y="40" width="80" height="56" rx="6" fill="none" stroke="{B}" stroke-width="5"/><rect x="110" y="40" width="80" height="56" rx="6" fill="none" stroke="{B}" stroke-width="5"/>'
            f'<path d="M20 86 L40 66 L55 76 L80 50" stroke="{G}" stroke-width="5" fill="none"/><path d="M120 60 L140 80 L160 56 L180 70" stroke="{R}" stroke-width="5" fill="none"/>'
            f'<circle cx="100" cy="122" r="22" fill="{col}"/><path d="M58 200 Q60 150 100 148 Q140 150 142 200 Z" fill="{col}"/></svg>')
def doc(x, y, w, h, id_, title, sub, lines, rot=-1.5):
    ls = ''.join(f'<div style="position:absolute;left:50px;top:{150 + i*44}px;width:{w-100 - (i%3)*90}px;height:14px;border-radius:7px;background:#C9CED8"></div>' for i in range(lines))
    return (f'<div class="pn" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#F4F5F8;border-color:#D0D4DD;transform:rotate({rot}deg)">'
            f'<div class="tx" style="left:50px;top:36px;font-size:34px;color:#1B2230">{title}</div><div class="tx" style="left:50px;top:88px;font-size:26px;color:#5A6273;font-weight:600">{sub}</div>{ls}</div>')
def ix(P, d):
    for i, q in enumerate(P):
        if q[0] >= d: return i
    return len(P) - 1
src_ftc = 'FTC 소장(2022)'

# 1 s00 cold -------------------------------------------
n = 1
h = f'''
<div class="tx" id="t1a" style="left:180px;top:150px;font-size:44px;color:{MU};font-weight:600">코스피 29년 · 29번 매매</div>
<div class="tx num" id="n1a" style="left:180px;top:205px;font-size:150px;color:{G}">0%</div>
<div class="tx" id="t1b" style="left:180px;top:390px;font-size:44px;color:{TX}">승률 · <span style="color:{G}">23승</span> <span style="color:{R}">6패</span></div>
<div id="g1" style="position:absolute;left:0;top:0">{grid29('q1_', 180, 480, 50, 10, 15)}</div>
<div class="pn" id="p1" style="left:1140px;top:170px;width:600px;height:480px">
 <div class="tx" style="left:40px;top:34px;font-size:38px;color:{MU};font-weight:600">1억 원이 29년 뒤</div>
 <div class="tx" style="left:40px;top:120px;font-size:36px;color:{B}">그냥 들고 있기</div>{hbar('b1a', 40, 172, 520, B)}<div class="tx num" style="left:300px;top:228px;font-size:44px;color:{B}">12억 7,900만</div>
 <div class="tx" style="left:40px;top:300px;font-size:36px;color:{Y}">승률 79% 규칙</div>{hbar('b1b', 40, 352, 78, Y)}<div class="tx num" style="left:150px;top:346px;font-size:44px;color:{Y}">1억 9,100만</div></div>
{stampdiv('sp1', 1220, 700, '약 7분의 1', R, 84, -6)}'''
scenes.append((n, h))
up('#t1a', S(1) + 0.1); count('n1a', at(1, '열 번'), 1.2, 0, 79, '', '%'); big(at(1, '열 번'))
stg('[id^=q1_]', at(1, '29번'), 0.05); up('#t1b', at(1, '23번을'))
pop('#p1', at(1, '그런데')); grow('#b1a', at(1, '들고만')); grow('#b1b', at(1, '들고만') + 0.4); stamp('#sp1', at(1, '7분의'))

# 2 s01 hook -------------------------------------------
n = 2
def ytcard(i, x, y, t1):
    return (f'<div class="pn" id="yt2_{i}" style="left:{x}px;top:{y}px;width:760px;height:150px">'
            f'<div style="position:absolute;left:24px;top:22px;width:190px;height:106px;border-radius:12px;background:linear-gradient(135deg,#2B3E63,#13233F)"><svg viewBox="0 0 40 40" width="40" height="40" style="position:absolute;left:75px;top:33px"><path d="M12 8 L32 20 L12 32 Z" fill="#FF5A5A"/></svg></div>'
            f'<div class="tx" style="left:240px;top:30px;font-size:34px;color:{TX}">{t1}</div><div class="tx" style="left:240px;top:84px;font-size:28px;color:{MU};font-weight:600">조회수 수십만 회</div></div>')
h = f'''
<div class="pn" id="sb2" style="left:180px;top:130px;width:760px;height:96px;border-radius:48px"><div class="tx" style="left:44px;top:22px;font-size:42px;color:{TX}">🔍 로스 카메론 RSI 매매법</div></div>
{ytcard(0, 180, 260, '로스 카메론 RSI 매매법')}{ytcard(1, 180, 440, 'RSI 하나로 끝내는 단타')}{ytcard(2, 180, 620, '로스 카메론 따라 하기')}
<div class="tx" id="t2n" style="left:180px;top:800px;font-size:30px;color:{MU};font-weight:600">(화면은 예시 · 국내 검색 결과를 본뜸)</div>
{doc(1080, 200, 660, 560, 'd2', 'FEDERAL TRADE COMMISSION', '미국 연방거래위원회 · 소장', 9, 2)}
<div class="tx" id="t2b" style="left:1080px;top:800px;font-size:44px;color:{Y}">미국 정부 기록을 열어 보니…</div>'''
scenes.append((n, h))
pop('#sb2', S(2) + 0.1); A(f'tl.fromTo("[id^=yt2_]",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.4,stagger:.3,immediateRender:false}},{at(2, "국내")});'); fade('#t2n', at(2, '수십만'))
pop('#d2', at(2, '그런데')); up('#t2b', at(2, '이야기가'))

# 3 s02 promise ----------------------------------------
n = 3
cards = [('$583 → $1,000,000', '어디까지 사실?', G), ('배운 사람들은', '어떻게 됐나?', B), ('승률 79%', '왜 돈이 안 됐나?', Y)]
ch3 = ''.join(f'<div class="pn" id="c3_{i}" style="left:{180 + i*530}px;top:330px;width:490px;height:380px;border-color:{c}"><div class="tx" style="left:0;width:490px;top:40px;font-size:90px;color:{c};text-align:center">{i+1}</div><div class="tx" style="left:0;width:490px;top:170px;font-size:46px;color:{TX};text-align:center">{a}</div><div class="tx" style="left:0;width:490px;top:250px;font-size:40px;color:{MU};text-align:center;font-weight:600">{b}</div></div>' for i, (a, b, c) in enumerate(cards))
h = f'''<div class="tx" id="t3a" style="left:0;width:1920px;top:170px;font-size:72px;color:{TX};text-align:center">끝까지 보면 알게 되는 세 가지</div>{ch3}'''
scenes.append((n, h))
up('#t3a', S(3) + 0.1); pop('#c3_0', at(3, '583달러를')); pop('#c3_1', at(3, '그에게')); pop('#c3_2', at(3, '승률'))

# 4 s03 disclaimer -------------------------------------
n = 4
h = f'''
<div id="w4" style="position:absolute;left:880px;top:250px">{ic('warn', 160)}</div>
<div class="tx" id="t4a" style="left:0;width:1920px;top:460px;font-size:64px;color:{TX};text-align:center">종목 추천이 아닙니다</div>
<div class="tx" id="t4b" style="left:0;width:1920px;top:570px;font-size:44px;color:{MU};text-align:center;font-weight:600">투자 판단은 본인 몫 · 과거 결과가 미래를 보장하지 않습니다</div>'''
scenes.append((n, h))
pop('#w4', S(4) + 0.1); up('#t4a', at(4, '이 영상은')); up('#t4b', at(4, '투자'))

# 5 s04 who --------------------------------------------
n = 5
h = f'''
{header(5, '로스 카메론은 누구?')}
<div class="pn" id="st5" style="left:180px;top:290px;width:560px;height:540px"><div style="position:absolute;left:150px;top:120px">{person('#DDE6F5', 260)}</div></div>
<div class="chip" id="c5a" style="left:820px;top:330px;font-size:50px">🇺🇸 미국 데이 트레이더</div>
<div class="chip" id="c5b" style="left:820px;top:480px;font-size:50px;border-color:{Y};color:{Y}">워리어 트레이딩 창업</div>
<div class="chip" id="c5c" style="left:820px;top:630px;font-size:50px">유튜브 · 강의로 단타 교육</div>'''
scenes.append((n, h))
up('#h5', S(5) + 0.1); pop('#st5', S(5) + 0.3); pop('#c5a', at(5, '데이')); pop('#c5b', at(5, '워리어')); pop('#c5c', at(5, '유튜브와'))

# 6 s05 claim ------------------------------------------
n = 6
ads = [('$583 → $1,000,000+', '"이 전략을 배우세요"', '583달러를'), ('45일도 안 돼 $100,000', '"검증된 수익"', '45일도'), ('우버 $500 → 17일 $53,000', '영상 시리즈', '우버를')]
ah = ''.join(f'<div style="position:absolute;left:0;top:{280 + i*185}px;width:1920px;text-align:center"><div class="pn" id="ad6_{i}" style="position:relative;display:inline-block;padding:22px 56px 20px;border-color:{Y};background:rgba(255,210,60,.07);text-align:left"><div class="num" style="font-size:66px;color:{Y};font-weight:800;white-space:nowrap;line-height:1.15">{a}</div><div style="font-size:30px;color:{MU};font-weight:600;white-space:nowrap">{b}</div></div></div>' for i, (a, b, _) in enumerate(ads))
h = f'''{header(6, '그의 광고 문구', '출처: ' + src_ftc + ' ¶32·47·58에 인용된 광고')}{ah}'''
scenes.append((n, h))
up('#h6', S(6) + 0.1); up('#hs6', S(6) + 0.3)
for i, (_, _, p) in enumerate(ads): pop(f'#ad6_{i}', at(6, p))

# 7 s06 price — 보완① 영수증 -------------------------------
n = 7
rc = [('입문 과정 30일', '$997'), ('그 뒤 매달 자동결제', '$197'), ('프로 과정 90일', '$4,297')]
rh = ''.join(f'<div class="tx" id="r7_{i}" style="left:50px;top:{120 + i*92}px;font-size:40px;color:#1B2230;width:600px">{a}<span style="position:absolute;right:0">{b}</span></div>' for i, (a, b) in enumerate(rc))
h = f'''
{header(7, '강의 가격표', '출처: ' + src_ftc + ' ¶72·73·28')}
<div class="pn" id="rc7" style="left:220px;top:280px;width:700px;height:470px;background:#F4F5F8;border-color:#D0D4DD;border-radius:10px">
 <div class="tx" style="left:50px;top:36px;font-size:36px;color:#5A6273;letter-spacing:.2em">RECEIPT · 영수증</div>{rh}
 <div style="position:absolute;left:50px;top:400px;width:600px;border-top:4px dashed #9AA2B1"></div></div>
<div class="pn" id="ad7" style="left:1020px;top:330px;width:700px;height:360px;border-color:{R};background:rgba(255,90,90,.07)">
 <div class="tx" style="left:0;width:700px;top:50px;font-size:40px;color:{MU};text-align:center;font-weight:600">광고비 (2018.1 ~ 2021.3)</div>
 <div class="tx num" id="n7" style="left:0;width:700px;top:136px;font-size:92px;color:{R};text-align:center">$0</div>
 <div class="tx" style="left:0;width:700px;top:270px;font-size:36px;color:{MU};text-align:center;font-weight:600">넘게 썼다</div></div>'''
scenes.append((n, h))
up('#h7', S(7) + 0.1); up('#hs7', S(7) + 0.3); pop('#rc7', S(7) + 0.4)
up('#r7_0', at(7, '30일짜리')); up('#r7_1', at(7, '매달')); up('#r7_2', at(7, '90일짜리'))
pop('#ad7', at(7, '광고비로만')); count('n7', at(7, '광고비로만'), 1.2, 0, 12800000, '$', ''); big(at(7, '1,280만'))

# 8 s07 ftc --------------------------------------------
n = 8
h = f'''
{doc(560, 150, 800, 620, 'd8', 'FTC v. Warrior Trading, Inc.', 'and Ross Cameron · 2022년 4월 · 매사추세츠 연방지법', 10, -1)}
{stampdiv('sp8', 700, 470, '과장된 수익 광고', R, 74, -8)}
<div class="chip" id="c8" style="left:50%;top:810px;transform:translateX(-50%);font-size:46px;border-color:{Y};color:{Y}">소장 안에 고객 성적표가 있었다</div>'''
scenes.append((n, h))
pop('#d8', S(8) + 0.1); stamp('#sp8', at(8, '과장된')); pop('#c8', at(8, '소장에는'))

# 9 s08 verdict1 ---------------------------------------
n = 9
C9 = 2 * math.pi * 120
h = f'''
{header(9, '판정 1 · 배우면 당신도 번다?', '출처: ' + src_ftc + ' ¶82·85 · FTC 발표(2022.4)')}
<div class="pn" id="p9" style="left:180px;top:280px;width:620px;height:560px">
 <div class="tx" style="left:0;width:620px;top:30px;font-size:38px;color:{MU};text-align:center;font-weight:600">모의 투자 계좌 (2020.11~2021.3)</div>
 <svg width="300" height="300" style="position:absolute;left:160px;top:100px"><circle cx="150" cy="150" r="120" stroke="#2A3A55" stroke-width="44" fill="none"/>
 <circle id="dn9" cx="150" cy="150" r="120" stroke="{R}" stroke-width="44" fill="none" stroke-dasharray="{C9*0.74:.1f} {C9:.1f}" transform="rotate(-90 150 150)"/></svg>
 <div class="tx num" id="n9" style="left:0;width:620px;top:212px;font-size:66px;color:{R};text-align:center">0%</div>
 <div class="tx" style="left:0;width:620px;top:430px;font-size:40px;color:{TX};text-align:center">돈을 잃음</div></div>
<div class="tx" id="t9a" style="left:880px;top:300px;font-size:44px;color:{TX}">$90 넘게 번 계좌 <span style="color:{Y}">10%</span>뿐</div>
<div class="tx" id="t9b" style="left:880px;top:390px;font-size:44px;color:{TX}">실제 매매도 <span style="color:{R}">대부분 못 벌거나 잃음</span></div>
<div class="pn" id="p9c" style="left:880px;top:490px;width:460px;height:150px;border-color:{G}"><div class="tx" style="left:40px;top:24px;font-size:34px;color:{MU};font-weight:600">합의 · 고객 환불</div><div class="tx num" style="left:40px;top:70px;font-size:60px;color:{G}">$3,000,000</div></div>
{stampdiv('sp9', 960, 690, '거짓에 가까움', R, 90, -6)}'''
scenes.append((n, h))
up('#h9', S(9) + 0.1); up('#hs9', S(9) + 0.3); pop('#p9', at(9, '소장에'))
A(f'tl.fromTo("#dn9",{{strokeDashoffset:{C9*0.74:.1f}}},{{strokeDashoffset:0,duration:1.2,ease:"power2.out",immediateRender:false}},{at(9, "74퍼센트가")});')
A(f'tl.set("#dn9",{{strokeDashoffset:{C9*0.74:.1f}}},0);')
count('n9', at(9, '74퍼센트가'), 1.2, 0, 74, '', '%'); big(at(9, '74퍼센트가'))
up('#t9a', at(9, '90달러')); up('#t9b', at(9, '실제')); pop('#p9c', at(9, '결국')); stamp('#sp9', at(9, '거짓에'))

# 10 s09 verdict2 --------------------------------------
n = 10
h = f'''
{header(10, '판정 2 · $583 → $1,000,000')}
<div class="pn" id="a10" style="left:180px;top:300px;width:520px;height:260px;border-color:{B}"><div class="tx num" style="left:0;width:520px;top:80px;font-size:100px;color:{TX};text-align:center">$583</div></div>
<svg id="ar10" width="180" height="80" style="position:absolute;left:730px;top:390px"><path d="M5 40 H150 M120 12 L160 40 L120 68" stroke="{Y}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="pn" id="b10" style="left:940px;top:300px;width:800px;height:260px;border-color:{G}"><div class="tx num" style="left:0;width:800px;top:80px;font-size:100px;color:{G};text-align:center">$1,000,000+</div></div>
<div class="tx" id="t10a" style="left:180px;top:610px;font-size:42px;color:{TX}">근거: <span style="color:{Y}">본인이 공개한</span> 증권사 명세서 · 회계사 보고서</div>
<div class="tx" id="t10b" style="left:180px;top:680px;font-size:38px;color:{MU};font-weight:600">FTC가 문제 삼은 것 = 그의 실력이 아니라 고객 대상 광고</div>
{stampdiv('sp10', 1060, 740, '본인 기록으로만 확인', Y, 64, -5)}'''
scenes.append((n, h))
up('#h10', S(10) + 0.1); pop('#a10', at(10, '583달러로')); pop('#ar10', at(10, '583달러로') + 0.3); pop('#b10', at(10, '100만'))
up('#t10a', at(10, '근거는')); up('#t10b', at(10, '정부는')); stamp('#sp10', at(10, '그래서'))

# 11 s10 rsi_q -----------------------------------------
n = 11
ck = [('유통 주식이 적은 종목', '유통'), ('거래량 평소 2배 이상', '거래량이'), ('뉴스가 있는 종목', '뉴스가'), ('눌렸다가 고점 돌파 때 매수', '눌렸다가')]
ckh = ''.join(f'<div class="tx" id="k11_{i}" style="left:50px;top:{110 + i*92}px;font-size:44px;color:{TX}">{ic("check", 50)} {a}</div>' for i, (a, _) in enumerate(ck))
h = f'''
{header(11, '그가 직접 쓴 단타 전략 글', '출처: Warrior Trading 「Momentum Day Trading Strategy」(2025.1 갱신)')}
<div class="pn" id="p11" style="left:180px;top:290px;width:960px;height:520px">{ckh}</div>
<div class="pn" id="q11" style="left:1220px;top:290px;width:520px;height:520px;border-color:{R}">
 <div class="tx" style="left:0;width:520px;top:60px;font-size:44px;color:{MU};text-align:center;font-weight:600">글 안에서 'RSI' 찾기</div>
 <div class="tx num" id="n11" style="left:0;width:520px;top:170px;font-size:180px;color:{R};text-align:center">0번</div>
 <div class="tx" style="left:0;width:520px;top:400px;font-size:38px;color:{TX};text-align:center">MACD도 0번</div></div>'''
scenes.append((n, h))
up('#h11', S(11) + 0.1); up('#hs11', S(11) + 0.3); pop('#p11', at(11, '그가'))
for i, (_, p) in enumerate(ck): up(f'#k11_{i}', at(11, p))
pop('#q11', at(11, 'RSI라는')); big(at(11, 'RSI라는'))

# 12 s11 verdict3 --------------------------------------
n = 12
h = f'''
{header(12, '판정 3 · 로스 카메론 = RSI 매매법?')}
<div class="pn" id="a12" style="left:180px;top:290px;width:740px;height:360px;border-color:{R}"><div style="position:absolute;left:310px;top:40px">{ic('x', 110)}</div><div class="tx" style="left:0;width:740px;top:180px;font-size:50px;color:{TX};text-align:center">떨어진 주식을 줍는다</div><div class="tx" style="left:0;width:740px;top:260px;font-size:36px;color:{MU};text-align:center;font-weight:600">RSI 30 아래에서 사기</div></div>
<div class="pn" id="b12" style="left:1000px;top:290px;width:740px;height:360px;border-color:{G}"><div style="position:absolute;left:310px;top:40px">{ic('check', 110)}</div><div class="tx" style="left:0;width:740px;top:180px;font-size:50px;color:{TX};text-align:center">달리는 주식에 올라탄다</div><div class="tx" style="left:0;width:740px;top:260px;font-size:36px;color:{MU};text-align:center;font-weight:600">급등 · 거래량 · 뉴스</div></div>
{stampdiv('sp12', 700, 700, '근거 없음', R, 100, -6)}'''
scenes.append((n, h))
up('#h12', S(12) + 0.1); stamp('#sp12', at(12, '근거를')); pop('#a12', at(12, '떨어진')); pop('#b12', at(12, '이미'))

# 13 s12 what_rsi — 보완② 저울 + 띠 ------------------------
n = 13
h = f'''
{header(13, 'RSI란?', '최근 14일 동안 오른 힘 vs 내린 힘')}
<svg id="sc13" width="760" height="420" style="position:absolute;left:180px;top:300px">
 <path d="M380 60 V380 M260 380 H500" stroke="{MU}" stroke-width="10" stroke-linecap="round"/>
 <g id="bm13"><path d="M90 90 H670" stroke="{TX}" stroke-width="10" stroke-linecap="round"/>
 <path d="M90 90 L40 220 H140 Z M670 90 L620 220 H720 Z" stroke="{MU}" stroke-width="4" fill="none"/>
 <rect x="40" y="200" width="100" height="40" rx="8" fill="{G}"/><rect x="620" y="200" width="100" height="40" rx="8" fill="{R}"/></g>
 <text x="90" y="350" font-size="40" font-weight="800" fill="{G}" text-anchor="middle" font-family="Pretendard">오른 힘</text>
 <text x="670" y="350" font-size="40" font-weight="800" fill="{R}" text-anchor="middle" font-family="Pretendard">내린 힘</text></svg>
<div class="pn" id="g13" style="left:1020px;top:300px;width:720px;height:420px">
 <div style="position:absolute;left:60px;top:150px;width:600px;height:60px;border-radius:30px;background:linear-gradient(90deg,{R} 0%,{R} 30%,#2A3A55 30%,#2A3A55 70%,{G} 70%,{G} 100%)"></div>
 <div class="tx num" style="left:40px;top:230px;font-size:34px;color:{MU}">0</div><div class="tx num" style="left:220px;top:230px;font-size:34px;color:{TX}">30</div><div class="tx num" style="left:460px;top:230px;font-size:34px;color:{TX}">70</div><div class="tx num" style="left:630px;top:230px;font-size:34px;color:{MU}">100</div>
 <div class="tx" id="l13a" style="left:40px;top:300px;font-size:36px;color:{R}">30 아래 = 너무 많이 떨어짐</div>
 <div class="tx" id="l13b" style="left:300px;top:70px;font-size:36px;color:{G}">70 위 = 너무 많이 오름</div></div>'''
scenes.append((n, h))
up('#h13', S(13) + 0.1); up('#hs13', at(13, 'RSI는')); fade('#sc13', at(13, 'RSI는'))
A(f'tl.fromTo("#bm13",{{rotation:-8,transformOrigin:"380px 90px"}},{{rotation:8,duration:1.6,ease:"sine.inOut",yoyo:true,repeat:3,immediateRender:false}},{at(13, "RSI는")});')
pop('#g13', at(13, '30')); up('#l13a', at(13, '30')); up('#l13b', at(13, '70'))

# 14 s13 rule — 2026 가격 + RSI -----------------------------
n = 14
Y26 = CD['y2026']
P26 = [(d, v, 0) for d, v, r in Y26]; R26 = [(d, r, 0) for d, v, r in Y26]
cx, cw = 180, 1100
h = f'''
{header(14, '흔히 소개되는 규칙', '예: 2026년 코스피와 RSI(14일)')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">
 <path id="p14" d="{path(P26, cx, 280, cw, 250, 4000, 9500)}" stroke="{B}" stroke-width="5" fill="none" pathLength="1"/>
 <rect x="{cx}" y="580" width="{cw}" height="240" fill="rgba(255,255,255,.03)"/>
 <line x1="{cx}" y1="{580 + 240*0.7:.0f}" x2="{cx+cw}" y2="{580 + 240*0.7:.0f}" stroke="{R}" stroke-width="3" stroke-dasharray="10 8"/>
 <line x1="{cx}" y1="{580 + 240*0.3:.0f}" x2="{cx+cw}" y2="{580 + 240*0.3:.0f}" stroke="{G}" stroke-width="3" stroke-dasharray="10 8"/>
 <path id="r14" d="{path(R26, cx, 580, cw, 240, 0, 100)}" stroke="{Y}" stroke-width="4" fill="none" pathLength="1"/></svg>
<div class="tx" style="left:{cx+cw+20}px;top:{580 + 240*0.7 - 24:.0f}px;font-size:32px;color:{R}">30</div><div class="tx" style="left:{cx+cw+20}px;top:{580 + 240*0.3 - 24:.0f}px;font-size:32px;color:{G}">70</div>
<div class="pn" id="a14" style="left:1380px;top:280px;width:360px;height:180px;border-color:{G}"><div class="tx" style="left:0;width:360px;top:30px;font-size:40px;color:{MU};text-align:center;font-weight:600">30 아래로</div><div class="tx" style="left:0;width:360px;top:90px;font-size:60px;color:{G};text-align:center">산다</div></div>
<div class="pn" id="b14" style="left:1380px;top:490px;width:360px;height:180px;border-color:{R}"><div class="tx" style="left:0;width:360px;top:30px;font-size:40px;color:{MU};text-align:center;font-weight:600">70 위로</div><div class="tx" style="left:0;width:360px;top:90px;font-size:60px;color:{R};text-align:center">판다</div></div>
<div class="tx" id="t14" style="left:1380px;top:700px;font-size:30px;color:{MU};font-weight:600;line-height:1.5">1997.12 ~ 2026.12.11<br>신호 다음 날 시가 · 비용 반영</div>'''
scenes.append((n, h))
up('#h14', S(14) + 0.1); up('#hs14', S(14) + 0.3); draw('#p14', S(14) + 0.3, 3); draw('#r14', S(14) + 0.5, 3)
pop('#a14', at(14, 'RSI가')); pop('#b14', at(14, '70')); up('#t14', at(14, '기간은'))

# 15 s14 win -------------------------------------------
n = 15
h = f'''
{header(15, '결과 ① 승률')}
<div id="g15" style="position:absolute;left:0;top:0">{grid29('q15_', 180, 300, 86, 12, 15)}</div>
<div class="tx num" id="n15" style="left:180px;top:560px;font-size:180px;color:{G}">0%</div>
<div class="tx" id="t15a" style="left:820px;top:600px;font-size:56px;color:{TX}">29번 중 <span style="color:{G}">23번</span> 이김</div>
<div class="tx" id="t15b" style="left:820px;top:700px;font-size:48px;color:{MU}">이긴 매매 평균 <span style="color:{G}">+8.5%</span></div>'''
scenes.append((n, h))
up('#h15', S(15) + 0.1); stg('[id^=q15_]', S(15) + 0.4, 0.05); up('#t15a', at(15, '29번')); count('n15', at(15, '승률'), 1.0, 0, 79, '', '%'); big(at(15, '승률'))
up('#t15b', at(15, '이긴'))

# 16 s15 loss — 2008 ----------------------------------
n = 16
C08 = CD['c08']; P08 = [(d, v, 0) for d, v, r in C08]
cx, cy, cw, ch = 180, 300, 1000, 440; vmin, vmax = 900, 1950
bx, by = xy(P08, ix(P08, '2008-07-01'), cx, cy, cw, ch, vmin, vmax); sx, sy = xy(P08, ix(P08, '2009-03-26'), cx, cy, cw, ch, vmin, vmax)
h = f'''
{header(16, '결과 ② 진 6번', '평균 −15.1%')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{axis(cx, cy, cw, ch)}
 <rect id="hold16" x="{bx:.0f}" y="{cy}" width="{sx - bx:.0f}" height="{ch}" fill="rgba(255,90,90,.10)"/>
 <path id="p16" d="{path(P08, cx, cy, cw, ch, vmin, vmax)}" stroke="{B}" stroke-width="5" fill="none" pathLength="1"/>
 <circle id="bd16" cx="{bx:.0f}" cy="{by:.0f}" r="15" fill="{G}"/><circle id="sd16" cx="{sx:.0f}" cy="{sy:.0f}" r="15" fill="{R}"/></svg>
<div class="tx num" id="bl16" style="left:{bx + 20:.0f}px;top:{by - 70:.0f}px;font-size:34px;color:{G}">2008.7.1 매수 1,676</div>
<div class="tx num" id="sl16" style="left:{sx - 330:.0f}px;top:{sy - 80:.0f}px;font-size:34px;color:{R}">2009.3.26 매도 1,227</div>
<div class="pn" id="a16" style="left:1260px;top:300px;width:480px;height:200px;border-color:{R}"><div class="tx" style="left:0;width:480px;top:26px;font-size:34px;color:{MU};text-align:center;font-weight:600">금융위기 · 268일</div><div class="tx num" style="left:0;width:480px;top:80px;font-size:90px;color:{R};text-align:center">−27%</div></div>
<div class="pn" id="b16" style="left:1260px;top:540px;width:480px;height:200px;border-color:{R}"><div class="tx" style="left:0;width:480px;top:26px;font-size:34px;color:{MU};text-align:center;font-weight:600">2021.8 → 2022.11 · 447일</div><div class="tx num" style="left:0;width:480px;top:80px;font-size:90px;color:{R};text-align:center">−23%</div></div>'''
scenes.append((n, h))
up('#h16', S(16) + 0.1); up('#hs16', at(16, '평균')); draw('#p16', S(16) + 0.3, 3.5)
pop('#bd16', at(16, '2008년')); up('#bl16', at(16, '2008년')); fade('#hold16', at(16, '금융위기'), 0.8); pop('#sd16', at(16, '이듬해')); up('#sl16', at(16, '이듬해'))
pop('#a16', at(16, '27퍼센트')); big(at(16, '27퍼센트')); pop('#b16', at(16, '2021년'))

# 17 s16 why -------------------------------------------
n = 17
wins = [t for t in TA if t[2] > 0]; loss = [t for t in TA if t[2] <= 0]
bars = ''
for i, t in enumerate(sorted(TA, key=lambda q: q[0])):
    v = t[2]; hh = abs(v) * 900; col = G if v > 0 else R
    x = 180 + i * 52
    y = 560 - hh if v > 0 else 560
    bars += f'<div class="bar" id="w17_{i}" style="left:{x}px;top:{y:.0f}px;width:38px;height:{hh:.0f}px;background:{col};border-radius:6px;transform-origin:center {"bottom" if v > 0 else "top"}"></div>'
h = f'''
{header(17, '왜? 이 규칙엔 손절이 없다')}
<div style="position:absolute;left:180px;top:560px;width:1510px;height:3px;background:#2A3A55"></div>
{bars}
<div class="tx" id="t17a" style="left:180px;top:300px;font-size:40px;color:{G}">작게 자주 번다 (평균 +8.5%)</div>
<div class="tx" id="t17b" style="left:1080px;top:820px;font-size:40px;color:{R}">크게 가끔 잃는다 (최대 −27%)</div>
<div class="chip" id="c17" style="left:1180px;top:270px;font-size:40px;border-color:{R};color:{R}">폭락장: 70이 1년 넘게 안 온다</div>'''
scenes.append((n, h))
up('#h17', S(17) + 0.1); growy('[id^=w17_]', at(17, '떨어지면'), 0.4, 0.06); sfx.append(('sfx_001.mp3', at(17, '떨어지면'), 0.25))
pop('#c17', at(17, '폭락장에선')); up('#t17a', at(17, '작게')); up('#t17b', at(17, '크게'))

# 18 s17 result ----------------------------------------
n = 18
L = CD['long']
cx, cy, cw, ch = 180, 300, 1000, 500
pb = [(r[0], r[1], 0) for r in L]; pa = [(r[0], r[2], 0) for r in L]
h = f'''
{header(18, '29년 전체 결과', '1997년 12월 1억 원으로 시작 (로그 눈금)')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{axis(cx, cy, cw, ch)}
 <path id="pb18" d="{path(pb, cx, cy, cw, ch, 0.3, 15, True)}" stroke="{B}" stroke-width="5" fill="none" pathLength="1"/>
 <path id="pa18" d="{path(pa, cx, cy, cw, ch, 0.3, 15, True)}" stroke="{Y}" stroke-width="6" fill="none" pathLength="1"/></svg>
<div class="tx" id="lg18" style="left:180px;top:830px;font-size:34px;color:{MU};font-weight:600"><span style="color:{B}">━ 그냥 들고 있기</span>   <span style="color:{Y}">━ RSI 30·70 규칙</span></div>
<div class="pn" id="a18" style="left:1250px;top:300px;width:490px;height:220px;border-color:{B}"><div class="tx" style="left:0;width:490px;top:26px;font-size:38px;color:{MU};text-align:center;font-weight:600">그냥 들고 있기</div><div class="tx num" id="n18a" style="left:0;width:490px;top:86px;font-size:84px;color:{B};text-align:center">0억</div></div>
<div class="pn" id="b18" style="left:1250px;top:560px;width:490px;height:220px;border-color:{Y}"><div class="tx" style="left:0;width:490px;top:26px;font-size:38px;color:{MU};text-align:center;font-weight:600">RSI 규칙</div><div class="tx num" id="n18b" style="left:0;width:490px;top:86px;font-size:84px;color:{Y};text-align:center">0억</div></div>
{stampdiv('sp18', 1250, 810, '승률 79% → 7분의 1', R, 48, -4)}'''
scenes.append((n, h))
up('#h18', S(18) + 0.1); up('#hs18', S(18) + 0.3); fade('#lg18', S(18) + 0.4)
draw('#pb18', S(18) + 0.4, 3.0); draw('#pa18', S(18) + 0.4, 3.0)
pop('#b18', at(18, '1억')); count('n18b', at(18, '1억 9,100만'), 1.0, 1, 1.91, '', '억', 2)
pop('#a18', at(18, '그냥')); count('n18a', at(18, '12억'), 1.0, 1, 12.79, '', '억', 2); stamp('#sp18', at(18, '승률'))

# 19 s18 now -------------------------------------------
n = 19
cx, cw = 180, 1100
bi = ix(P26, '2026-10-14'); bx, by = xy(P26, bi, cx, 280, cw, 300, 4000, 9500)
ex, ey = xy(P26, len(P26) - 1, cx, 280, cw, 300, 4000, 9500)
rx0 = cx + cw * bi / (len(R26) - 1)
h = f'''
{header(19, '그리고 지금')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">
 <rect id="hold19" x="{bx:.0f}" y="280" width="{ex - bx:.0f}" height="560" fill="rgba(255,90,90,.10)"/>
 <path id="p19" d="{path(P26, cx, 280, cw, 300, 4000, 9500)}" stroke="{B}" stroke-width="5" fill="none" pathLength="1"/>
 <line x1="{cx}" y1="{620 + 220*0.3:.0f}" x2="{cx+cw}" y2="{620 + 220*0.3:.0f}" stroke="{G}" stroke-width="3" stroke-dasharray="10 8"/>
 <path id="r19" d="{path(R26, cx, 620, cw, 220, 0, 100)}" stroke="{Y}" stroke-width="4" fill="none" pathLength="1"/>
 <circle id="bd19" cx="{bx:.0f}" cy="{by:.0f}" r="15" fill="{G}"/><circle id="ed19" cx="{ex:.0f}" cy="{ey:.0f}" r="13" fill="{R}"/></svg>
<div class="tx num" id="bl19" style="left:{bx - 330:.0f}px;top:{by + 40:.0f}px;font-size:34px;color:{G}">10/14 매수 6,062</div>
<div class="tx" style="left:{cx+cw+20}px;top:{620 + 220*0.3 - 24:.0f}px;font-size:30px;color:{G}">70</div>
<div class="pn" id="a19" style="left:1380px;top:300px;width:360px;height:220px;border-color:{R}"><div class="tx" style="left:0;width:360px;top:26px;font-size:34px;color:{MU};text-align:center;font-weight:600">12/11 5,064</div><div class="tx num" style="left:0;width:360px;top:80px;font-size:90px;color:{R};text-align:center">−16%</div></div>
<div class="chip" id="c19" style="left:1330px;top:740px;font-size:34px;border-color:{Y};color:{Y}">RSI 70 못 넘음 → 아직 못 팖</div>'''
scenes.append((n, h))
up('#h19', S(19) + 0.1); draw('#p19', S(19) + 0.2, 2.5); draw('#r19', S(19) + 0.2, 2.5)
pop('#bd19', at(19, '10월')); up('#bl19', at(19, '10월')); fade('#hold19', at(19, '아직'), 0.8); pop('#ed19', at(19, '이번')); pop('#a19', at(19, '16퍼센트')); big(at(19, '16퍼센트'))
pop('#c19', at(19, 'RSI가'))

# 20 s19 twist -----------------------------------------
n = 20
h = f'''
<div class="tx" id="t20a" style="left:0;width:1920px;top:150px;font-size:96px;color:{Y};text-align:center">반전: RSI를 거꾸로</div>
<div class="pn" id="a20" style="left:180px;top:330px;width:740px;height:330px;border-color:{MU};opacity:.6"><div class="tx" style="left:0;width:740px;top:40px;font-size:40px;color:{MU};text-align:center;font-weight:600">원래</div><div class="tx" style="left:0;width:740px;top:120px;font-size:54px;color:{TX};text-align:center">30 아래 사고</div><div class="tx" style="left:0;width:740px;top:200px;font-size:54px;color:{TX};text-align:center">70 위 팔기</div></div>
<div class="pn" id="b20" style="left:1000px;top:330px;width:740px;height:330px;border-color:{G};background:rgba(56,217,138,.07)"><div class="tx" style="left:0;width:740px;top:40px;font-size:40px;color:{MU};text-align:center;font-weight:600">거꾸로</div><div class="tx" style="left:0;width:740px;top:120px;font-size:54px;color:{G};text-align:center">70 위로 오르면 사고</div><div class="tx" style="left:0;width:740px;top:200px;font-size:54px;color:{R};text-align:center">50 아래로 내리면 팔기</div></div>
<div class="chip" id="c20" style="left:50%;top:720px;transform:translateX(-50%);font-size:48px;border-color:{Y};color:{Y}">로스 카메론처럼, 강할 때 올라탄다</div>'''
scenes.append((n, h))
up('#t20a', S(20) + 0.1); pop('#a20', at(20, '똑같은')); pop('#b20', at(20, '70')); pop('#c20', at(20, '로스'))

# 21 s20 reverse ---------------------------------------
n = 21
pr = [(r[0], r[3], 0) for r in L]
cx, cy, cw, ch = 180, 300, 1000, 480
h = f'''
{header(21, '거꾸로 쓴 RSI · 29년')}
<svg width="1920" height="1080" style="position:absolute;left:0;top:0">{axis(cx, cy, cw, ch)}
 <path d="{path(pa, cx, cy, cw, ch, 0.3, 15, True)}" stroke="{Y}" stroke-width="4" fill="none" opacity=".45"/>
 <path id="pr21" d="{path(pr, cx, cy, cw, ch, 0.3, 15, True)}" stroke="{G}" stroke-width="6" fill="none" pathLength="1"/></svg>
<div class="tx" id="lg21" style="left:180px;top:810px;font-size:34px;color:{MU};font-weight:600"><span style="color:{G}">━ 거꾸로 (70 사고 50 팔기)</span>   <span style="color:{Y};opacity:.7">━ 원래 (30 사고 70 팔기)</span></div>
<div class="pn" id="a21" style="left:1250px;top:300px;width:490px;height:200px;border-color:{G}"><div class="tx" style="left:0;width:490px;top:24px;font-size:36px;color:{MU};text-align:center;font-weight:600">1억 →</div><div class="tx num" id="n21" style="left:0;width:490px;top:76px;font-size:90px;color:{G};text-align:center">0억</div></div>
<div class="tx" id="t21a" style="left:1250px;top:530px;font-size:38px;color:{TX}">59번 중 <span style="color:{G}">26번</span> 이김 (44%)</div>
<div class="tx" id="t21b" style="left:1250px;top:600px;font-size:38px;color:{TX}">진 매매 <span style="color:{R}">−2.5%</span> · 이긴 매매 <span style="color:{G}">+10.3%</span></div>
<div class="pn" id="b21" style="left:1250px;top:670px;width:520px;height:150px;border-color:{Y}"><div class="tx" style="left:30px;top:22px;font-size:32px;color:{MU};font-weight:600">2026년</div><div class="tx num" style="left:30px;top:66px;font-size:46px;color:{TX}">코스피 <span style="color:{B}">+17%</span> · <span style="color:{G}">+37%</span></div></div>'''
scenes.append((n, h))
up('#h21', S(21) + 0.1); fade('#lg21', S(21) + 0.3); draw('#pr21', S(21) + 0.3, 3.0)
pop('#a21', S(21) + 0.5); count('n21', S(21) + 0.5, 1.2, 1, 5.0, '', '억', 2); big(at(21, '5억이'))
up('#t21a', at(21, '이긴 건')); up('#t21b', at(21, '진 매매')); pop('#b21', at(21, '올해도'))

# 22 s21 but -------------------------------------------
n = 22
rows = [('그냥 들고 있기', 12.79, B), ('거꾸로 RSI', 5.00, G), ('원래 RSI', 1.91, Y)]
rh = ''.join(f'<div class="tx" style="left:40px;top:{40 + i*130}px;font-size:40px;color:{c}">{a}</div>{hbar(f"b22_{i}", 360, 40 + i*130, v / 12.79 * 900, c, 56)}<div class="tx num" style="left:{380 + v/12.79*900:.0f}px;top:{40 + i*130}px;font-size:44px;color:{c}">{v:.2f}억</div>' for i, (a, v, c) in enumerate(rows))
h = f'''
{header(22, '그래도 1등은 그냥 들고 있기')}
<div class="pn" id="p22" style="left:180px;top:290px;width:1560px;height:420px">{rh}</div>
<div class="chip" id="c22" style="left:50%;top:750px;transform:translateX(-50%);font-size:46px;border-color:{R};color:{R}">시장에 있던 시간 21% → 오르는 날을 많이 놓침</div>'''
scenes.append((n, h))
up('#h22', S(22) + 0.1); pop('#p22', S(22) + 0.2); grow('[id^=b22_]', S(22) + 0.4, 0.8, 0.2); pop('#c22', at(22, '시장에'))

# 23 s22 summary ---------------------------------------
n = 23
rows = [('배우면 당신도 번다', '거짓에 가까움 (모의 계좌 74% 손실)', R), ('$583 → $1,000,000', '본인 기록으로만 확인', Y), ('카메론 매매법 = RSI', '근거 없음', R)]
rh = ''.join(f'<div class="tx" id="r23_{i}" style="left:60px;top:{50 + i*120}px;font-size:50px;color:{TX}"><span class="nb">{i+1}</span>{a} <span style="color:{c}">→ {b}</span></div>' for i, (a, b, c) in enumerate(rows))
h = f'''
{header(23, '정리')}
<div class="pn" id="p23" style="left:240px;top:290px;width:1440px;height:420px">{rh}</div>'''
scenes.append((n, h))
up('#h23', S(23) + 0.1); pop('#p23', S(23) + 0.3)
up('#r23_0', at(23, '첫째,')); up('#r23_1', at(23, '둘째,')); up('#r23_2', at(23, '셋째,'))

# 24 s23 ending — 미러링 -------------------------------------
n = 24
h = f'''
<div class="pn" id="a24" style="left:260px;top:170px;width:640px;height:320px;border-color:{G}"><div class="tx" style="left:0;width:640px;top:40px;font-size:42px;color:{MU};text-align:center;font-weight:600">RSI 규칙 승률</div><div class="tx num" style="left:0;width:640px;top:110px;font-size:140px;color:{G};text-align:center">79%</div></div>
<div class="pn" id="b24" style="left:1020px;top:170px;width:640px;height:320px;border-color:{R}"><div class="tx" style="left:0;width:640px;top:40px;font-size:42px;color:{MU};text-align:center;font-weight:600">강의 모의 계좌 손실</div><div class="tx num" style="left:0;width:640px;top:110px;font-size:140px;color:{R};text-align:center">74%</div></div>
<div class="tx" id="t24a" style="left:0;width:1920px;top:560px;font-size:60px;color:{TX};text-align:center">몇 번 이기느냐보다, <span style="color:{Y}">질 때 얼마나 잃느냐</span></div>
<div class="chip" id="c24" style="left:50%;top:720px;transform:translateX(-50%);font-size:46px;border-color:{Y};color:{Y}">검증해 볼 매매법, 댓글로 알려 주세요</div>'''
scenes.append((n, h))
pop('#a24', S(24) + 0.1); pop('#b24', at(24, '74퍼센트가')); up('#t24a', at(24, '몇 번')); pop('#c24', at(24, '궁금한'))
