# 청계천 빛초롱 회전 자막 릴스

세로 9:16(1080×1920), 15초 반복 루프 인스타 릴스.

- 레이어: 배경 사진 → 원형 "SEOUL LANTERN" 회전 텍스트(아래·좌우 페이드) → 오려 낸 달 등불 → 빛 번짐 → 색보정·비네트·필름 질감
- 배경: AI 생성 이미지(ElevenLabs gpt-image-2.5-sunburst, 9:16 2K) — 업로드 시 AI 표시 필요
- 누끼: rembg `birefnet-general`
- 폰트: Montserrat ExtraBold (OFL)

```
pip install "rembg[cpu]" pillow numpy
python3 build_v1.py bg.png lantern_mask.png Montserrat-ExtraBold.ttf out.mp4
```
