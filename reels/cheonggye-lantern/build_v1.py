#!/usr/bin/env python3
"""청계천 빛초롱 릴스 v1 — 원형 회전 텍스트가 주인공 등불 뒤를 도는 효과.

레이어 순서: 배경 사진 → 회전 텍스트(가로 마스크·페이드) → 오려 낸 등불 → 등불 빛 번짐 → 색보정·비네트·필름 질감.
15초, 1080×1920, 30fps. 모든 움직임이 15초 주기라 릴스 반복 재생이 끊김 없이 이어짐.

사용: python3 build_v1.py <배경.png> <등불마스크.png> <폰트.ttf> <출력.mp4>
"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BG, MASK, FONT, OUT = sys.argv[1:5]
W, H, FPS, DUR = 1080, 1920, 30, 15.0
N = int(FPS * DUR)
SS = 2  # 텍스트 링 슈퍼샘플

# ---------- 재료 ----------
src = Image.open(BG).convert("RGB").resize((W, H), Image.LANCZOS)
msk = Image.open(MASK).convert("L").resize((W, H), Image.LANCZOS)
src_np = np.asarray(src).astype(np.float32) / 255.0
m_np = np.asarray(msk).astype(np.float32) / 255.0
# 가장자리 1px 다듬기 (후광 줄이기)
m_np = np.asarray(Image.fromarray((m_np * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32) / 255.0

CX, CY = 540.0, 919.0      # 달 등불 중심(출력 좌표)
R_TEXT = 380               # 글자 기준선 반지름
FONT_PX = 104

# ---------- 원형 텍스트 링 (한 번만 그림) ----------
def make_ring():
    font = ImageFont.truetype(FONT, FONT_PX * SS)
    phrase = "SEOUL LANTERN"
    sep = "•"
    reps = 2
    # 글자 폭
    def adv(ch):
        return font.getlength(ch)
    unit = list(phrase) + ["  ", sep, "  "]
    seq = unit * reps
    widths = [adv(c) for c in seq]
    r = R_TEXT * SS
    circ = 2 * math.pi * r
    natural = sum(widths)
    track = (circ - natural) / len(seq)  # 원 한 바퀴에 딱 맞게 자간 조정
    size = int((R_TEXT + FONT_PX + 40) * 2 * SS)
    ring = Image.new("L", (size, size), 0)
    c = size / 2
    ang = -math.pi / 2  # 12시 방향에서 시작
    for ch, w in zip(seq, widths):
        step = (w + track) / r
        mid = ang + (w / 2) / r
        if ch.strip():
            gw = int(w + 20 * SS); gh = int(FONT_PX * 1.6 * SS)
            g = Image.new("L", (gw, gh), 0)
            d = ImageDraw.Draw(g)
            d.text((gw / 2, gh * 0.62), ch, font=font, fill=255, anchor="ms" if ch != sep else "ms")
            # 기준선이 원 위에 오도록, 글자 윗부분이 바깥쪽
            rot = -math.degrees(mid) - 90
            gr = g.rotate(rot, resample=Image.BICUBIC, expand=True)
            # 글자 중심 = 기준선에서 위로 cap/2 만큼 바깥
            rr = r + FONT_PX * SS * 0.36
            px = c + rr * math.cos(mid); py = c + rr * math.sin(mid)
            ring.paste(255, (int(px - gr.width / 2), int(py - gr.height / 2)), gr)
        ang += step
    return ring, size

ring_L, RING_SIZE = make_ring()
ring_L = ring_L.resize((RING_SIZE // SS, RING_SIZE // SS), Image.LANCZOS)
RS = ring_L.width

# ---------- 고정 마스크들 ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)

# 가로 마스크/페이드: 위쪽(밤하늘)은 또렷, 아래(물) 쪽으로 갈수록 사라짐 + 화면 양끝 살짝 흐려짐
fade_v = 1.0 - 0.88 * smooth(CY + 60, CY + 420, yy)          # 아래로 페이드
fade_top = smooth(CY - 470, CY - 380, yy) * 0.25 + 0.75        # 맨 위 끝 살짝
fade_h = 1.0 - 0.55 * (smooth(300, 470, np.abs(xx - CX)))      # 좌우 끝 부드럽게
TEXT_MASK = fade_v * fade_top * fade_h

# 등불 빛 번짐(글자 위로 살짝 덮어 '뒤에 있다'는 느낌)
lum = src_np.mean(axis=2)
sphere_glow_src = (m_np * np.clip((lum - 0.45) * 2.0, 0, 1))
glow_img = Image.fromarray((sphere_glow_src * 255).astype(np.uint8))
GLOW_BIG = np.asarray(glow_img.filter(ImageFilter.GaussianBlur(60))).astype(np.float32) / 255.0
GLOW_MID = np.asarray(glow_img.filter(ImageFilter.GaussianBlur(18))).astype(np.float32) / 255.0
GLOW_COL = np.array([1.0, 0.72, 0.35], np.float32)

# 물결 영역 (등불 받침 아래부터)
WATER_Y0 = 1180
water_w = smooth(WATER_Y0, WATER_Y0 + 120, yy)

# 비네트
d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2)
VIG = (1 - 0.42 * smooth(0.55, 1.15, d))[..., None]

# 떠다니는 빛가루 (15초 주기)
rng = np.random.default_rng(7)
NP = 70
P_x = rng.uniform(0, W, NP); P_y0 = rng.uniform(0, H, NP)
P_speed = rng.choice([1, 2], NP)  # 15초 동안 화면 높이의 1~2바퀴 → 주기 맞음
P_r = rng.uniform(1.5, 4.5, NP); P_a = rng.uniform(0.25, 0.8, NP)
P_ph = rng.uniform(0, 2 * math.pi, NP); P_sway = rng.uniform(6, 22, NP)

def particles(t):
    lay = np.zeros((H, W), np.float32)
    img = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(img)
    for i in range(NP):
        y = (P_y0[i] - P_speed[i] * H * 0.35 * t / DUR * (DUR / DUR)) % H
        y = (P_y0[i] - (P_speed[i] * H) * (t / DUR)) % H
        x = P_x[i] + P_sway[i] * math.sin(2 * math.pi * t / DUR * 2 + P_ph[i])
        tw = 0.6 + 0.4 * math.sin(2 * math.pi * t / DUR * 3 + P_ph[i])
        a = int(255 * P_a[i] * tw)
        r = P_r[i]
        dr.ellipse((x - r, y - r, x + r, y + r), fill=a)
    img = img.filter(ImageFilter.GaussianBlur(2.2))
    return np.asarray(img).astype(np.float32) / 255.0

def warp_water(img, t):
    # 물 반사가 일렁이게: 가로 방향 미세 변위, 15초 주기
    ph = 2 * math.pi * t / DUR
    dx = (np.sin(yy[:, 0] * 0.045 + ph * 6) * 3.2 + np.sin(yy[:, 0] * 0.11 - ph * 9) * 1.6)
    dx = dx * (water_w[:, 0])
    out = img.copy()
    xs = np.arange(W, dtype=np.float32)
    for y in range(WATER_Y0, H):
        s = xs + dx[y]
        x0 = np.clip(np.floor(s).astype(int), 0, W - 1); x1 = np.clip(x0 + 1, 0, W - 1); f = (s - np.floor(s))[:, None]
        out[y] = img[y, x0] * (1 - f) + img[y, x1] * f
    return out

def cam_transform(arr, scale, ox, oy):
    """카메라 천천히 밀고 당기기 (중심 기준 확대)."""
    if arr.ndim == 2:
        im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    else:
        im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    a = 1 / scale
    cx, cy = CX + ox, CY + oy
    # 출력 (x,y) ← 입력 (a*(x-cx)+cx, a*(y-cy)+cy)
    im = im.transform((W, H), Image.AFFINE, (a, 0, cx - a * cx, 0, a, cy - a * cy), resample=Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0

# 렌더 파이프
ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-t", str(DUR),
    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-profile:v", "high",
    "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

grain_rng = np.random.default_rng(1)
for f in range(N):
    t = f / FPS
    ph = 2 * math.pi * t / DUR
    scale = 1.035 + 0.02 * math.sin(ph - math.pi / 2)   # 15초 주기로 천천히 밀었다 당김
    ox = 6 * math.sin(ph)                               # 아주 약간 좌우 흔들림

    # 1) 배경 (물 일렁임 포함)
    bg = warp_water(src_np, t)
    # 2) 회전 텍스트: 15초에 180도(글귀 2번 반복이라 끊김 없이 반복)
    angle = -180.0 * t / DUR
    rl = ring_L.rotate(angle, resample=Image.BICUBIC)
    ring = np.zeros((H, W), np.float32)
    x0 = int(CX - RS / 2); y0 = int(CY - RS / 2)
    rnp = np.asarray(rl).astype(np.float32) / 255.0
    ys0, xs0 = max(0, y0), max(0, x0)
    ys1, xs1 = min(H, y0 + RS), min(W, x0 + RS)
    ring[ys0:ys1, xs0:xs1] = rnp[ys0 - y0:ys1 - y0, xs0 - x0:xs1 - x0]
    ring *= TEXT_MASK
    # 글자 그림자(밤 사진에 붙게) + 은은한 빛
    ring_img = Image.fromarray((ring * 255).astype(np.uint8))
    sh = np.asarray(ring_img.filter(ImageFilter.GaussianBlur(10))).astype(np.float32) / 255.0
    gl = np.asarray(ring_img.filter(ImageFilter.GaussianBlur(16))).astype(np.float32) / 255.0
    comp = bg * (1 - 0.45 * sh[..., None])
    comp = comp + (1 - comp) * (0.22 * gl[..., None]) * np.array([1.0, 0.93, 0.82], np.float32)
    txt_col = np.array([1.0, 0.985, 0.96], np.float32)
    comp = comp * (1 - 0.96 * ring[..., None]) + txt_col * (0.96 * ring[..., None])

    # 3) 오려 낸 등불 (숨 쉬듯 밝기 변화)
    breath = 1.0 + 0.045 * math.sin(ph * 3)
    lantern = np.clip(src_np * breath, 0, 1)
    comp = comp * (1 - m_np[..., None]) + lantern * m_np[..., None]

    # 4) 등불 빛 번짐 (텍스트 위)
    g = (0.55 * GLOW_BIG + 0.35 * GLOW_MID)[..., None] * GLOW_COL * (0.9 + 0.1 * math.sin(ph * 3))
    comp = 1 - (1 - comp) * (1 - np.clip(g * 0.55, 0, 1))

    # 빛가루
    p = particles(t)[..., None] * np.array([1.0, 0.8, 0.45], np.float32)
    comp = 1 - (1 - comp) * (1 - p * 0.9)

    # 카메라 무빙 (전체 레이어 함께 → 등불·글자 위치 어긋나지 않음)
    comp = cam_transform(comp, scale, ox, 0)

    # 색보정: 그림자 파랗게, 밝은 곳 따뜻하게
    l = comp.mean(axis=2, keepdims=True)
    comp = comp + (1 - l) * np.array([-0.012, 0.0, 0.03], np.float32) * 1.0
    comp = comp + l * np.array([0.02, 0.005, -0.02], np.float32)
    comp = np.clip(comp, 0, 1)
    comp = comp ** 1.04
    comp *= VIG
    # 필름 질감
    comp += grain_rng.normal(0, 0.012, (H, W, 1)).astype(np.float32)
    out = (np.clip(comp, 0, 1) * 255 + 0.5).astype(np.uint8)
    ff.stdin.write(out.tobytes())
    if f % 30 == 0:
        print(f"frame {f}/{N}", flush=True)

ff.stdin.close(); ff.wait()
print("done", OUT)
