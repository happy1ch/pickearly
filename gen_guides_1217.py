#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-17)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 겨울 결로·곰팡이 (노점 · 창 표면온도 · 환기)
  ② 제습기 제습량 라벨 (27℃ 기준 · L/kWh · 적용면적 · 요금)

도해는 모바일에서도 읽히도록 캔버스를 840px로 좁게 잡고 글자를 크게 쓴다.
"""
import os
import math
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
BOLD = "/workspace/downloads/effectual-calling/_work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (196, 52, 38)
SUB = (116, 118, 124)
LINE = (204, 198, 186)
GREEN = (31, 95, 85)
GREEN_BG = (232, 242, 239)
WARM_BG = (247, 233, 226)
BLUE = (40, 72, 112)
BLUE_BG = (232, 237, 244)
GREY_BG = (238, 236, 232)
DARK = (46, 48, 54)

W = 840
M = 56
R = W - M

_fc = {}


def f(sz, bold=False):
    key = (sz, bold)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(BOLD if bold else REG, sz)
    return _fc[key]


def tw(d, s, sz, bold=False):
    b = d.textbbox((0, 0), s, font=f(sz, bold))
    return b[2] - b[0]


def text(d, xy, s, sz, fill, limit=None, bold=False, tag=""):
    w = tw(d, s, sz, bold)
    if limit is not None and xy[0] + w > limit:
        print(f"  ! OVERFLOW {tag or s[:20]!r}: {xy[0] + w:.0f} > {limit}")
    d.text(xy, s, font=f(sz, bold), fill=fill)
    return w


def wrap(d, s, sz, maxw, bold=False):
    out, cur = [], ""
    for token in s.split(" "):
        cand = (cur + " " + token).strip()
        if tw(d, cand, sz, bold) <= maxw or not cur:
            cur = cand
        else:
            out.append(cur)
            cur = token
    if cur:
        out.append(cur)
    return out


def para(d, xy, s, sz, fill, maxw, lead=1.42, bold=False, tag=""):
    x, y = xy
    for line in wrap(d, s, sz, maxw, bold):
        text(d, (x, y), line, sz, fill, x + maxw, bold, tag)
        y += int(sz * lead)
    return y


def texture(d, w, h, alpha=7):
    for x in range(-h, w, 26):
        d.line([(x, h), (x + h, 0)], fill=(21, 23, 27, alpha), width=1)


def brand(d, h, note):
    d.line([(M, h - 58), (M + 44, h - 58)], fill=ACCENT, width=4)
    wm = text(d, (M + 54, h - 74), "PickEarly", 25, INK, bold=True)
    text(d, (M + 54 + wm + 14, h - 70), "얼리어답터 연구소", 19, SUB)
    d.text((R, h - 70), note, font=f(17), fill=SUB, anchor="ra")


def canvas(h, kicker, line1, line2, sub=None):
    img = Image.new("RGB", (W, h), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, h)
    text(d, (M, 44), kicker, 23, ACCENT, R, bold=True)
    y = 76
    text(d, (M - 2, y), line1, 39, INK, R + 20, bold=True)
    y += 50
    if line2:
        text(d, (M - 2, y), line2, 39, INK, R + 20, bold=True)
        y += 50
    if sub:
        n = len(wrap(d, sub, 21, R - M))
        para(d, (M, y + 6), sub, 21, SUB, R - M, 1.36)
        y += 6 + int(21 * 1.36) * n
    return img, d, y + 26


def badge(d, xy, n, col=ACCENT):
    x, y = xy
    d.ellipse([x, y, x + 38, y + 38], fill=col)
    d.text((x + 19, y + 18), str(n), font=f(21, True), fill=(255, 255, 255), anchor="mm")


def chip(d, xy, label, col=INK, bg=GREY_BG, sz=17):
    x, y = xy
    w = tw(d, label, sz) + 26
    d.rounded_rectangle([x, y, x + w, y + 32], radius=16, fill=bg)
    d.text((x + 13, y + 7), label, font=f(sz), fill=col)
    return w


# ============================================================ 가이드 1 · 그림 1
def cd_three():
    H = 1090
    img, d, y = canvas(
        H, "겨울 결로 · 세 가지 조건",
        "물방울은 '추워서'가 아니라",
        "'노점보다 차가워서' 맺힙니다",
        "방 공기는 물을 담고 있습니다. 그 공기가 차가운 표면을 만나 더 담지 못하면 물이 됩니다. "
        "세 가지 중 하나만 없애도 결로는 멈춥니다.",
    )
    rows = [
        ("공기 중 물의 양", "습도 60%면 노점 +2.7℃",
         "실내 21℃에서 습도 50%의 노점은 10.2℃, 60%는 12.9℃. 2.7℃ 차이가 창틀을 젖게 합니다.", BLUE, BLUE_BG),
        ("표면의 온도", "창틀·모서리가 가장 차갑다",
         "유리 가운데는 따뜻하고, 유리와 틀 사이 모서리·창짝은 열이 새어 더 차갑습니다.", ACCENT, WARM_BG),
        ("환기", "안 바꾸면 물이 쌓인다",
         "사람·요리·빨래가 계속 물을 보탭니다. 바깥 공기는 마르므로 창을 열면 내려갑니다.", GREEN, GREEN_BG),
    ]
    for name, lead, desc, col, bg in rows:
        bh = 156
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=(255, 255, 255), outline=LINE)
        d.rectangle([M, y, M + 6, y + bh], fill=col)
        text(d, (M + 24, y + 18), name, 25, INK, R - 30, bold=True, tag=name)
        d.rounded_rectangle([M + 24, y + 54, M + 24 + tw(d, lead, 18) + 26, y + 84], radius=15, fill=bg)
        d.text((M + 37, y + 60), lead, font=f(18), fill=col)
        para(d, (M + 24, y + 96), desc, 18, (70, 72, 78), R - M - 44, 1.34)
        y += bh + 12

    d.rounded_rectangle([M, y, R, y + 128], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "판정은 셈으로 됩니다", 20, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "표면온도가 노점보다 낮으면 맺히고, 높으면 맺히지 않습니다. 다음 장의 표에서 우리 집 "
         "숫자를 찾으면 됩니다.", 18, (34, 78, 70), R - M - 40, 1.36)

    brand(d, H, "환경부 실내공기질 관리방법 · 픽얼리 계산")
    out = os.path.join(IMG, "cd-fig-three.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 2
def cd_dew():
    H = 900
    img, d, y = canvas(
        H, "겨울 결로 · 노점표",
        "실내 온도와 습도만 알면",
        "물이 맺히는 온도가 나옵니다",
        "칸 안의 숫자가 노점입니다. 표면온도가 이 숫자보다 낮으면 그 자리에 물이 맺힙니다.",
    )
    rows = [
        ("18℃", 4.2, 7.4, 10.1, 12.4),
        ("20℃", 6.0, 9.3, 12.0, 14.4),
        ("21℃", 6.9, 10.2, 12.9, 15.3),
        ("24℃", 9.6, 12.9, 15.8, 18.2),
    ]
    xs = [M, M + 128, M + 290, M + 452, M + 614]
    cw = 152
    d.rectangle([M, y, R, y + 46], fill=DARK)
    heads = ["실내 온도", "습도 40%", "50%", "60%", "70%"]
    for c, hd in zip(xs + [xs[-1] + cw], heads):
        d.text((c if c != xs[0] else M + 14, y + 11), hd, font=f(18, True), fill=(240, 236, 228))
    y += 46
    for i, (lab, a, b, c_, e) in enumerate(rows):
        bg = (255, 255, 255) if i % 2 == 0 else (245, 242, 236)
        d.rectangle([M, y, R, y + 56], fill=bg)
        d.text((M + 14, y + 14), lab, font=f(22, True), fill=INK)
        for j, v in enumerate((a, b, c_, e)):
            hot = (j == 2) or (j == 3)
            col = ACCENT if hot else (INK if j == 1 else SUB)
            d.text((xs[j + 1] + 8, y + 14), f"{v}℃", font=f(22, hot), fill=col)
        y += 56
    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 16
    para(d, (M, y),
         "50%와 60% 사이에서 결로가 갈립니다. 21℃·50%의 노점 10.2℃는 창틀 표면이 흔히 내려가는 "
         "온도보다 낮아 안전하고, 60%의 12.9℃는 그 경계를 넘습니다.",
         18, SUB, R - M, 1.36)
    y += 92

    d.rounded_rectangle([M, y, R, y + 132], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 14), "겨울 권장 습도", 20, ACCENT, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "환경부 40~60%, 질병관리청 40~50%, WHO는 집먼지진드기 때문에 난방철 45~50% 아래를 권합니다. "
         "결로와 진드기를 함께 보면 40~50%가 실용 범위입니다.", 18, (110, 40, 30), R - M - 40, 1.34)

    brand(d, H, "Magnus 식 · 픽얼리 계산")
    out = os.path.join(IMG, "cd-fig-dew.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 3
def cd_surface():
    H = 1260
    img, d, y = canvas(
        H, "겨울 결로 · 창 표면온도",
        "같은 방, 같은 날인데",
        "창의 성능에 따라 갈립니다",
        "실내 21℃·외기 -8℃. 표면온도 = 21 - U × 0.11 × 29. 노점선 아래로 내려가면 물이 맺힙니다.",
    )
    # 그래프 영역
    gx0, gx1 = M + 96, R - 16
    gy0, gy1 = y + 8, y + 330
    # 눈금: 온도 0 ~ 22℃
    def ty(t):
        return gy1 - (t / 22.0) * (gy1 - gy0)

    for t in (0, 5, 10, 15, 20):
        yy = ty(t)
        d.line([(gx0, yy), (gx1, yy)], fill=(224, 219, 208) if t else LINE, width=1)
        d.text((gx0 - 12, yy - 11), f"{t}℃", font=f(16), fill=SUB, anchor="ra")

    # 노점선
    for t, lab, col in ((10.2, "노점 10.2℃ (50%)", BLUE), (12.9, "노점 12.9℃ (60%)", ACCENT)):
        yy = ty(t)
        for xx in range(gx0, gx1, 14):
            d.line([(xx, yy), (xx + 7, yy)], fill=col, width=2)
        d.text((gx1 - 4, yy - 24), lab, font=f(17, True), fill=col, anchor="ra")

    bars = [
        ("0.8", 18.4, "고성능 삼중창", GREEN),
        ("1.4", 16.5, "로이 복층", GREEN),
        ("2.8", 12.1, "일반 복층", ACCENT),
        ("5.8", 2.5, "단창", ACCENT),
    ]
    bw = (gx1 - gx0) // len(bars) - 22
    for i, (u, t, lab, col) in enumerate(bars):
        x = gx0 + 10 + i * ((gx1 - gx0) // len(bars))
        top = ty(t)
        d.rounded_rectangle([x, top, x + bw, gy1], radius=8, fill=col if col == ACCENT else GREEN)
        d.text((x + bw / 2, top + 12), f"{t}℃", font=f(21, True), fill=(255, 255, 255), anchor="ma")
        d.text((x + bw / 2, gy1 + 12), f"U {u}", font=f(18, True), fill=INK, anchor="ma")
        n = lab
        d.text((x + bw / 2, gy1 + 40), n, font=f(15), fill=SUB, anchor="ma")
    y = gy1 + 78

    d.rectangle([M, y - 6, R, y + 2], fill=LINE)
    y += 26
    text(d, (M, y), "읽는 법", 21, INK, bold=True)
    y += 56
    items = [
        ("U 2.8 창은 12.1℃", "습도 60% 노점(12.9℃)보다 낮아 모서리·창틀에 물이 맺힙니다.", ACCENT),
        ("U 1.4 창은 16.5℃", "습도 60%까지는 여유가 있습니다. 대신 습도가 70%로 오르면 위험해집니다.", GREEN),
        ("창틀은 유리보다 낮다", "국토교통부 결로 방지 기준도 유리 중앙 0.16, 모서리 0.22, 창짝 0.25로 부위를 나눕니다.", BLUE),
    ]
    for lead, desc, col in items:
        d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=(255, 255, 255), outline=LINE)
        d.rectangle([M, y, M + 5, y + 104], fill=col)
        text(d, (M + 20, y + 14), lead, 20, col, R - 30, bold=True)
        para(d, (M + 20, y + 46), desc, 17, (70, 72, 78), R - M - 40, 1.32)
        y += 112

    brand(d, H, "국토교통부 결로방지 설계기준 · 픽얼리 계산")
    out = os.path.join(IMG, "cd-fig-surface.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 4
def cd_vent():
    H = 1180
    img, d, y = canvas(
        H, "겨울 결로 · 환기",
        "겨울 바깥 공기는",
        "방보다 훨씬 마릅니다",
        "0℃·60%라 해도 공기 1kg에 든 물은 2.3g뿐입니다. 창을 열면 마른 공기가 들어와 방의 물을 희석합니다.",
    )
    data = [
        ("27℃ · 60%  여름 장마", 13.4, BLUE),
        ("21℃ · 60%  방 (결로 위험)", 9.3, ACCENT),
        ("21℃ · 50%  방 (적정)", 7.7, GREEN),
        ("0℃ · 60%  겨울 바깥", 2.3, SUB),
        ("-5℃ · 70%  한파", 1.8, SUB),
    ]
    maxv = 14.0
    barw = R - M - 210
    for lab, v, col in data:
        d.text((M, y + 4), lab, font=f(18, True), fill=INK)
        bx0, bx1 = M, M + int(barw * v / maxv)
        d.rounded_rectangle([bx0, y + 30, bx1, y + 56], radius=8, fill=col)
        d.text((bx1 + 12, y + 30), f"{v}g/kg", font=f(19, True), fill=col)
        y += 74

    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 18

    d.rounded_rectangle([M, y, R, y + 156], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "10분 환기로 무슨 일이", 20, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "21℃·60%인 방(9.3g/kg)의 공기를 한 번 바꾸면 2.3g/kg, 습도 15% 수준까지 내려갑니다. "
         "실제로는 절반쯤 섞여 40% 아래로 떨어집니다. 목표는 50% 아래이지 0%가 아닙니다.",
         18, (34, 78, 70), R - M - 40, 1.34)
    y += 170

    text(d, (M, y), "얼마나 자주 — 기관별 권장", 21, INK, bold=True)
    y += 42
    rows = [
        ("환경부 종합정보망", "하루 3회 · 30분 이상"),
        ("질병관리청", "2~3시간 간격 3회 · 10~30분"),
        ("소비자원(결로 예방)", "10분 내외로 짧게"),
    ]
    for a, b in rows:
        d.line([(M, y + 34), (R, y + 34)], fill=(228, 223, 212), width=1)
        d.text((M, y + 6), a, font=f(18), fill=INK)
        d.text((R, y + 6), b, font=f(18, True), fill=BLUE, anchor="ra")
        y += 40

    y += 4
    para(d, (M, y),
         "오염물질을 빼는 환기는 30분, 습도를 빼는 환기는 10분. 겨울 결로 대책이면 짧게 자주가 낫습니다.",
         17, SUB, R - M, 1.34)

    brand(d, H, "정책브리핑 · 질병관리청 · 소비자원 · 픽얼리 계산")
    out = os.path.join(IMG, "cd-fig-vent.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 1
def dh_tests():
    H = 1010
    img, d, y = canvas(
        H, "제습기 · 시험 조건",
        "라벨의 20L는",
        "27℃ · 60%에서 잰 값입니다",
        "KS C 9317은 이 조건에서 30분 안정화 뒤 3시간 이상 모은 물을 하루로 환산합니다. 장마철 오후에 가까운 조건입니다.",
    )
    # 두 박스 비교
    boxes = [
        ("시험 조건", "27℃", "60%", "13.4g/kg", "라벨의 20L가 나오는 조건", BLUE, BLUE_BG),
        ("겨울 방", "20℃", "50%", "7.2g/kg", "같은 기계가 덜 뽑는 조건", ACCENT, WARM_BG),
    ]
    bw = (R - M - 16) // 2
    for i, (title, t, rh, ab, note, col, bg) in enumerate(boxes):
        x = M + i * (bw + 16)
        d.rounded_rectangle([x, y, x + bw, y + 232], radius=14, fill=bg)
        text(d, (x + 18, y + 14), title, 22, col, x + bw - 20, bold=True)
        text(d, (x + 18, y + 52), t, 40, INK, bold=True)
        text(d, (x + 18, y + 104), f"습도 {rh}", 22, INK)
        text(d, (x + 18, y + 134), ab, 25, col, bold=True)
        para(d, (x + 18, y + 182), note, 15, (70, 72, 78), bw - 36, 1.32)
    y += 248

    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 16
    text(d, (M, y), "시험은 이렇게 합니다", 21, INK, bold=True)
    y += 42
    steps = [
        ("건구 27.0±1.0℃ · 습구 21.2±0.5℃로 맞춘 방"),
        ("30분 이상 돌려 소비전력이 정상 상태가 될 때까지"),
        ("그 뒤 3시간 이상 모인 물의 무게를 잼"),
        ("24시간(1일) 기준으로 환산 — 3시간 값 × 8"),
    ]
    for i, s in enumerate(steps):
        badge(d, (M, y), i + 1, BLUE)
        text(d, (M + 52, y + 5), s, 18, INK, R - 10, tag=s[:12])
        y += 50

    y += 6
    d.rounded_rectangle([M, y, R, y + 120], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "그래서 생기는 일", 19, INK, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "겨울 방은 공기 1kg에 든 물이 시험 조건의 절반입니다. 뽑을 물이 적으니 같은 시간에 모이는 양도 줄어듭니다. "
         "라벨이 틀린 것이 아니라, 라벨이 여름 기준인 것입니다.",
         18, (60, 62, 68), R - M - 40, 1.34)

    brand(d, H, "KS C 9317 · SPS-KACA0020-6631")
    out = os.path.join(IMG, "dh-fig-tests.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 2
def dh_label():
    H = 1150
    img, d, y = canvas(
        H, "제습기 · 라벨 읽기",
        "크기는 L, 유지비는",
        "L/kWh가 정합니다",
        "제습효율은 1일 제습량을 하루 소비전력량으로 나눈 값입니다. 이 숫자로 등급이 매겨집니다.",
    )
    d.rounded_rectangle([M, y, R, y + 116], radius=14, fill=WHITE if False else (255, 255, 255), outline=LINE)
    text(d, (M + 20, y + 14), "제습효율 (L/kWh)", 21, BLUE, R - 30, bold=True)
    text(d, (M + 20, y + 48), "1일 제습량(L) ÷ (측정소비전력(W) ÷ 1,000 × 24h)", 20, INK, R - 40, tag="formula")
    para(d, (M + 20, y + 82), "1kWh로 물 몇 L를 빼는가. 같은 20L라도 2.81과 1.94는 다른 기계입니다.", 17, SUB, R - M - 40, 1.3)
    y += 132

    text(d, (M, y), "등급 기준 (2024년 7월 1일부터)", 21, INK, bold=True)
    y += 40
    rows = [("1등급", "2.60 이상", GREEN), ("2등급", "2.30 ~ 2.60", BLUE),
            ("3등급", "2.00 ~ 2.30", SUB), ("4등급", "1.70 ~ 2.00", SUB), ("5등급", "1.40 ~ 1.70", SUB)]
    for g, rng, col in rows:
        d.line([(M, y + 40), (R, y + 40)], fill=(228, 223, 212), width=1)
        d.text((M, y + 8), g, font=f(20, True), fill=col)
        d.text((R, y + 8), rng, font=f(20, g == "1등급"), fill=INK, anchor="ra")
        y += 46
    y += 4
    para(d, (M, y), "최저소비효율기준 1.40 미만은 등급을 받지 못합니다. 2027년 1.44, 2030년 1.48로 올라갑니다.",
         17, SUB, R - M, 1.34)
    y += 66

    d.rounded_rectangle([M, y, R, y + 176], radius=12, fill=BLUE_BG)
    text(d, (M + 20, y + 14), "라벨의 다른 숫자 — 규정이 정한 환산식", 19, BLUE, R - 40, bold=True)
    lines = [
        "월간소비전력량 = 측정소비전력 × 171시간",
        "월간 에너지비용 = 월간소비전력량 × 160원",
        "1시간 사용 시 CO2 = 1시간 소비전력량 × 0.425",
    ]
    yy = y + 50
    for s in lines:
        text(d, (M + 20, yy), s, 18, INK, R - 30, tag=s[:14])
        yy += 32
    para(d, (M + 20, yy + 4), "171시간은 하루 5.7시간. 하루 8시간씩 돌리면 라벨보다 많이 나옵니다.", 16, (52, 74, 104), R - M - 40, 1.3)
    y += 190

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "실제 제품 예 — LG DQ203PECA", 19, INK, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "정격 20.2L, 제습효율 2.81L/kWh(1등급), 1시간 소비전력량 299Wh, 월간 에너지비용 8,000원. "
         "20.2 ÷ (0.299 × 24) = 2.81.", 17, (60, 62, 68), R - M - 40, 1.32)

    brand(d, H, "효율관리기자재 운용규정 · 에너지공단")
    out = os.path.join(IMG, "dh-fig-label.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 3
def dh_real():
    H = 1080
    img, d, y = canvas(
        H, "제습기 · 표시와 실측",
        "표시 20L가 실측 12.2L인",
        "제품도 있었습니다",
        "한국소비자원이 2024년에 15L 초과~20L 이하 9종을 KS C 9317 조건으로 시험한 결과입니다.",
    )
    rows = [
        ("캐리어 CDHM-C020LUOW", 20.9, 21.1),
        ("LG DQ203PECA", 20.0, 20.4),
        ("위닉스 DXJE193-LMK", 19.0, 19.1),
        ("신일 SDH-DY20T", 18.0, 18.2),
        ("삼성 AY18CG7500GGD", 18.0, 17.7),
        ("위니아 EDH19GDWA(A)", 19.0, 17.5),
        ("쿠쿠 DH-Y1652FNW", 16.0, 17.4),
        ("보아르 VO-DE002", 18.0, 16.9),
        ("씽크에어 Thinkair DL30F", 20.0, 12.2),
    ]
    gx0, gx1 = M + 250, R - 96
    lo, hi = 11.0, 23.0
    def px(v):
        return gx0 + (v - lo) / (hi - lo) * (gx1 - gx0)
    for lab, a, b in rows:
        bad = a - b > 1.6
        d.text((M, y + 11), lab, font=f(16, bad), fill=ACCENT if bad else INK, limit=M + 246, tag=lab)
        xa, xb = px(a), px(b)
        d.line([(min(xa, xb), y + 20), (max(xa, xb), y + 20)], fill=(206, 200, 188), width=6)
        d.ellipse([xa - 7, y + 13, xa + 7, y + 27], outline=BLUE, width=3, fill=PAPER)
        d.ellipse([xb - 7, y + 13, xb + 7, y + 27], fill=(ACCENT if bad else GREEN))
        d.text((R - 4, y + 9), f"{a} → {b}", font=f(16, True),
               fill=ACCENT if bad else SUB, anchor="ra")
        y += 44

    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 12
    d.ellipse([M + 4, y + 8, M + 18, y + 22], outline=BLUE, width=3, fill=PAPER)
    d.text((M + 28, y + 2), "표시(라벨·광고)", font=f(16), fill=SUB)
    d.ellipse([M + 174, y + 8, M + 188, y + 22], fill=GREEN)
    d.text((M + 198, y + 2), "실측", font=f(16), fill=SUB)
    d.ellipse([M + 260, y + 8, M + 274, y + 22], fill=ACCENT)
    d.text((M + 284, y + 2), "차이 큼", font=f(16), fill=SUB)
    y += 42

    d.rounded_rectangle([M, y, R, y + 140], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 14), "씽크에어 DL30F — 광고 20L, 라벨 12.1L, 실측 12.2L", 18, ACCENT, R - 30, bold=True)
    para(d, (M + 20, y + 48),
         "소비자원은 표시·광고를 라벨 기준으로 고치도록 권고했고, 업체가 개선 조치를 회신했습니다. "
         "같은 시험에서 위니아 EDH19GDWA(A)는 표시 1등급이 시험 결과 2등급이어서 에너지공단에 통보됐습니다.",
         17, (110, 40, 30), R - M - 40, 1.32)
    y += 154

    d.rounded_rectangle([M, y, R, y + 116], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "모드에 따라서도 달라집니다", 19, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "위닉스 DXJE193-LMK는 최대 풍량에서 19.1L, 흔히 쓰는 자동모드에서는 12.0L였습니다. "
         "표시값 근처를 원하면 최대 풍량으로 돌려야 합니다.", 17, (34, 78, 70), R - M - 40, 1.32)

    brand(d, H, "한국소비자원 비교공감 제2024-12호")
    out = os.path.join(IMG, "dh-fig-real.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 4
def dh_cost():
    H = 1200
    img, d, y = canvas(
        H, "제습기 · 전기요금",
        "하루 8시간이면 한 달",
        "71.8kWh, 단가에 따라 2배",
        "라벨의 8,000원은 171시간 기준입니다. 하루 8시간 × 30일로 다시 계산했습니다.",
    )
    steps = [
        ("사용량", "299Wh × 8시간 × 30일", "= 71.8kWh"),
        ("단가", "집의 누진 단계 마지막 1kWh", "160 ~ 363원"),
        ("요금", "71.8kWh × 단가", "11,482 ~ 26,049원"),
    ]
    for i, (title, formula, result) in enumerate(steps):
        bh = 112
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=(255, 255, 255), outline=LINE)
        badge(d, (M + 20, y + 16), i + 1, BLUE)
        text(d, (M + 74, y + 14), title, 22, INK, R - 30, bold=True)
        text(d, (M + 74, y + 48), formula, 18, (70, 72, 78), R - 250, tag=title + "f")
        d.text((R - 22, y + 46), result, font=f(20, True), fill=BLUE, anchor="ra")
        y += bh + 12

    y += 8
    text(d, (M, y), "같은 기계, 다른 요금", 21, INK, bold=True)
    y += 40
    d.rectangle([M, y, R, y + 44], fill=DARK)
    for c, hd in ((M + 12, "우리 집 단가"), (M + 300, "한 달 사용량"), (R - 12, "한 달 요금")):
        d.text((c, y + 11), hd, font=f(18, True), fill=(240, 236, 228),
               anchor="la" if c == M + 12 else "ra")
    y += 44
    rows = [("160원 (라벨 환산)", "71.8kWh", "11,482원"),
            ("258.2원 (2단계)", "71.8kWh", "18,533원"),
            ("363.0원 (3단계)", "71.8kWh", "26,049원")]
    for i, r_ in enumerate(rows):
        bg = (255, 255, 255) if i % 2 == 0 else (245, 242, 236)
        d.rectangle([M, y, R, y + 46], fill=bg)
        d.text((M + 12, y + 12), r_[0], font=f(18, i == 2), fill=ACCENT if i == 2 else INK)
        d.text((M + 300, y + 12), r_[1], font=f(18), fill=INK, anchor="ra")
        d.text((R - 12, y + 12), r_[2], font=f(18, True), fill=BLUE, anchor="ra")
        y += 46
    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 14

    d.rounded_rectangle([M, y, R, y + 180], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "모드를 바꾸면 절반", 19, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "LG 20L 제품 시험에서 쾌속 제습모드 329.5W, 저소음 제습모드 175.4W였습니다(27±2℃·60±10%). "
         "하루 종일 켜 두는 방식이면 저소음 모드가 전기를 47% 덜 씁니다.", 17, (34, 78, 70), R - M - 40, 1.32)
    y += 194

    para(d, (M, y), "누진 단가는 한국전력 주택용 저압 요금표(2026-12-16 조회)로 계산한 마지막 1kWh 단가입니다.",
         16, SUB, R - M, 1.3)

    brand(d, H, "한국전력 요금표 · LG전자 시험 · 픽얼리 계산")
    out = os.path.join(IMG, "dh-fig-cost.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 썸네일 / OG
def thumb(name, kicker, l1, l2, chips, note, accent=ACCENT, kind="none"):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=accent)

    text(d, (72, 78), kicker, 28, accent, bold=True)
    text(d, (70, 150), l1, 78, PAPER, w - 90, bold=True)
    text(d, (70, 246), l2, 78, PAPER, w - 90, bold=True)
    text(d, (72, 372), note, 27, SUB, w - 90)

    cy = 462
    for c in chips:
        wd = tw(d, c, 26)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 58], radius=29, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(26), fill=(228, 224, 216))
        cy += 74

    if kind == "dew":
        # 창틀 + 물방울, 노점선
        bx, by = 1010, 210
        d.rounded_rectangle([bx, by, bx + 470, by + 400], radius=10, fill=(38, 48, 56), outline=(96, 108, 120), width=3)
        d.rectangle([bx + 26, by + 26, bx + 444, by + 374], fill=(52, 66, 78))
        for i in range(14):
            for j in range(9):
                if (i * 7 + j * 5) % 4 == 0:
                    cx, cyy = bx + 52 + i * 29, by + 60 + j * 34
                    d.ellipse([cx, cyy, cx + 9, cyy + 11], fill=(150, 186, 206))
        d.line([(bx - 10, by + 236), (bx + 480, by + 236)], fill=(240, 120, 96), width=4)
        d.text((bx - 6, by + 256), "표면 < 노점 = 결로", font=f(27, True), fill=(240, 150, 130))
        d.text((bx - 6, by + 424), "21℃ · 50% → 노점 10.2℃", font=f(23), fill=(206, 200, 190))
    elif kind == "dehum":
        bx, by = 1030, 220
        d.rounded_rectangle([bx, by, bx + 300, by + 430], radius=26, fill=(48, 52, 60), outline=(120, 126, 136), width=3)
        d.rounded_rectangle([bx + 30, by + 26, bx + 270, by + 178], radius=10, fill=(206, 214, 222))
        d.text((bx + 46, by + 44), "20L", font=f(58, True), fill=(24, 26, 30))
        d.text((bx + 46, by + 126), "27℃ · 60%", font=f(23), fill=(70, 74, 82))
        for i in range(4):
            d.rounded_rectangle([bx + 36, by + 200 + i * 34, bx + 264, by + 222 + i * 34], radius=8,
                                fill=(88, 96, 108) if i % 2 else (70, 78, 90))
        d.text((bx + 34, by + 352), "겨울 20℃·50%", font=f(26, True), fill=(240, 150, 130))
        d.text((bx + 34, by + 390), "= 공기 중 물 절반", font=f(22), fill=(206, 200, 190))

    d.line([(72, h - 108), (128, h - 108)], fill=accent, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, name)
    img.save(out, optimize=True)
    print(out, img.size)


def og_card(name, kicker, l1, l2, note, chips, accent=ACCENT):
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 300, 0, w, 8], fill=accent)

    text(d, (64, 62), kicker, 22, accent, bold=True)
    text(d, (62, 110), l1, 50, PAPER, w - 100, bold=True)
    text(d, (62, 174), l2, 50, PAPER, w - 100, bold=True)
    text(d, (64, 272), note, 21, SUB, w - 100)

    cy = 224
    for c in chips:
        wd = tw(d, c, 21)
        x1 = w - 64
        x0 = x1 - wd - 46
        d.rounded_rectangle([x0, cy, x1, cy + 50], radius=25, outline=(255, 255, 255, 55), width=2)
        d.text((x0 + 23, cy + 11), c, font=f(21), fill=(228, 224, 216))
        cy += 62

    d.line([(64, h - 128), (116, h - 128)], fill=accent, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, name)
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)

    cd_three()
    cd_dew()
    cd_surface()
    cd_vent()
    dh_tests()
    dh_label()
    dh_real()
    dh_cost()

    thumb("thumb-condensation.png", "WINTER · CONDENSATION", "실내 21℃면", "노점은 10.2℃",
          ["습도 50%가 경계", "창틀·모서리가 먼저", "10분 환기"],
          "겨울 결로와 곰팡이 — 창 표면온도·노점·환기 시간 계산", accent=BLUE, kind="dew")
    thumb("thumb-dehumidifier.png", "DEHUMIDIFIER · LABEL", "20L는 여름 값,", "겨울엔 절반",
          ["27℃·60% 시험", "2.81 vs 1.94 L/kWh", "한 달 71.8kWh"],
          "제습기 20L는 27℃ 기준 — 내 방 제습량과 전기요금 계산", accent=GREEN, kind="dehum")

    og_card("og-condensation.png", "구매 가이드 · 겨울 결로", "물방울은 추워서가", "아니라 노점 때문에",
            "제휴 링크 없는 정보성 가이드 · 2026-12-17 기준",
            ["노점 10.2℃", "창짝 TDR 0.25", "하루 3회 10분"], accent=BLUE)
    og_card("og-dehumidifier.png", "구매 가이드 · 제습기", "20L는 27℃에서", "잰 값입니다",
            "제휴 링크 없는 정보성 가이드 · 2026-12-17 기준",
            ["KS C 9317", "L/kWh 1등급 2.60", "적용면적 86㎡"], accent=GREEN)
