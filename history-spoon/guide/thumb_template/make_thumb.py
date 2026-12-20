"""사극 팩트체크 썸네일 틀 (1280x720).

사용법:  python make_thumb.py spec.json [spec2.json ...]
spec.json 예시는 examples/*.json 참고. 크레딧 0 (HTML -> node render.js 로 Playwright 캡처).

틀 규칙(03_썸네일.md 와 같은 숫자):
- 글꼴 Pretendard ExtraBold, 검은 외곽선 12px, 상자·테두리 없음
- 큰 글자 2줄 이내, 한 줄 8자 이내. 글자 수로 크기 자동(5자 이하 150px ~ 8자 100px)
- 강조색 노랑 #FFE14A 하나(한 줄 또는 한 단어). 나머지 흰색
- 시리즈 표시: 왼쪽 위 작은 글자 한 줄(시리즈 색 + 회차). 라벨은 이것 하나뿐
- 노란 괄호 예고 한 줄, 큰 글자 바로 아래
- 사진: single = 얼굴 하나를 오른쪽에 크게 / vs = 좌우 두 얼굴 + 가운데 아래 글자
"""
import json, os, sys, html, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = {
    "munmu":    {"name": "문무",     "color": "#FF5A4A", "src": "사진: KBS 「문무」 스틸컷"},
    "singuseul": {"name": "신의 구슬", "color": "#3EE0C8", "src": "사진: JTBC 「신의 구슬」 스틸컷"},
}
YELLOW = "#FFE14A"


def size_for(lines, layout):
    n = max(len(l.replace(" ", "")) + l.count(" ") * 0.4 for l in lines)
    if layout == "vs":
        return 112 if n <= 10 else 96
    if n <= 5: return 150
    if n <= 6: return 132
    if n <= 7: return 116
    return 100


def color_line(text, hl_words):
    out = html.escape(text)
    for w in hl_words or []:
        out = out.replace(html.escape(w), f'<span class="y">{html.escape(w)}</span>')
    return out


def build(spec):
    s = SERIES[spec["series"]]
    layout = spec.get("layout", "single")
    lines = spec["lines"][:2]
    fs = spec.get("font_size") or size_for(lines, layout)
    hl_line = spec.get("hl_line")          # 0/1: 그 줄 전체 노랑
    hl_words = spec.get("hl_words")        # 또는 단어만 노랑
    big = []
    for i, l in enumerate(lines):
        cls = "y" if hl_line == i else "w"
        big.append(f'<div class="ln {cls}">{color_line(l, hl_words)}</div>')
    big = "\n".join(big)
    paren = html.escape(spec.get("paren", ""))
    tag = f'<span style="color:{s["color"]}">{s["name"]}</span> {html.escape(spec.get("ep", ""))}'
    src = html.escape(spec.get("src", s["src"]))

    if layout == "single":
        photo = f'''<div class="ph" style="background-image:url('{spec["photo"]}');background-position:{spec.get("pos","50% 30%")};background-size:{spec.get("zoom","cover")}"></div>
<div class="shadeL"></div>'''
        text = f'''<div class="big" style="left:64px;top:{spec.get("top",170)}px;font-size:{fs}px">{big}</div>
<div class="paren" style="left:68px;top:{spec.get("paren_top", 170 + int(fs*1.02*len(lines)) + 26)}px">{paren}</div>'''
    else:  # vs
        photo = f'''<div class="half l" style="background-image:url('{spec["photo"]}');background-position:{spec.get("pos","50% 25%")}"></div>
<div class="half r" style="background-image:url('{spec["photo2"]}');background-position:{spec.get("pos2","50% 25%")}"></div>
<div class="shadeB"></div>'''
        text = f'''<div class="big" style="left:0;width:1280px;text-align:center;top:{spec.get("top",360)}px;font-size:{fs}px">{big}</div>
<div class="paren" style="left:0;width:1280px;text-align:center;top:{spec.get("paren_top",360+int(fs*1.02*len(lines))+14)}px">{paren}</div>'''

    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:P;src:url("Pretendard-ExtraBold.woff2");font-weight:800}}
@font-face{{font-family:P;src:url("Pretendard-SemiBold.woff2");font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;font-family:P;position:relative;background:#0b0a09}}
.ph{{position:absolute;right:0;top:0;width:800px;height:720px;background-repeat:no-repeat;
  -webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.45) 22%,#000 45%);}}
.shadeL{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.25) 45%,transparent 60%),linear-gradient(0deg,rgba(0,0,0,.55) 0%,transparent 35%)}}
.half{{position:absolute;top:0;height:720px;width:700px;background-size:cover;background-repeat:no-repeat}}
.l{{left:-40px;-webkit-mask-image:linear-gradient(90deg,#000 60%,transparent)}}
.r{{right:-40px;-webkit-mask-image:linear-gradient(270deg,#000 60%,transparent)}}
.shadeB{{position:absolute;left:0;right:0;bottom:0;height:420px;background:linear-gradient(transparent,rgba(0,0,0,.88))}}
.big{{position:absolute;font-weight:800;line-height:1.02;letter-spacing:-.04em;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:0 8px 26px rgba(0,0,0,.9);white-space:nowrap}}
.w{{color:#fff}} .y{{color:{YELLOW}}}
.tag{{position:absolute;left:64px;top:44px;color:#fff;font-weight:800;font-size:42px;letter-spacing:-.02em;-webkit-text-stroke:8px #000;paint-order:stroke fill;white-space:nowrap}}
.paren{{position:absolute;font-weight:800;color:{YELLOW};font-size:52px;letter-spacing:-.03em;-webkit-text-stroke:9px #000;paint-order:stroke fill;white-space:nowrap}}
.src{{position:absolute;right:18px;bottom:10px;font-size:15px;font-weight:600;color:rgba(255,255,255,.4)}}
</style></head><body>
{photo}
<div class="tag">{tag}</div>
{text}
<div class="src">{src}</div>
</body></html>'''


def main(paths):
    for sp in paths:
        sp = Path(sp).resolve()
        spec = json.loads(sp.read_text(encoding="utf-8"))
        htmlp = HERE / (sp.stem + ".html")
        htmlp.write_text(build(spec), encoding="utf-8")
        out = HERE / spec.get("out", f"examples/{sp.stem}.png")
        subprocess.run(["node", str(HERE / "render.js"), str(htmlp), str(out)], check=True)
        if not spec.get("keep_html"):
            htmlp.unlink()
        print("saved", out)


if __name__ == "__main__":
    main(sys.argv[1:])
