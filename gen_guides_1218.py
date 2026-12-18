#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-18)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 겨울 블랙박스 주차녹화와 배터리 (차단 전압 · 온도 · 녹화 시간)
  ② 와이파이 2.4GHz·5GHz 채널과 공유기 자리

도해는 모바일에서도 읽히도록 캔버스를 840px로 좁게 잡고 글자를 크게 쓴다.
"""
import os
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
WHITE = (255, 255, 255)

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
    text(d, (M - 2, y), line1, 38, INK, R + 20, bold=True)
    y += 49
    if line2:
        text(d, (M - 2, y), line2, 38, INK, R + 20, bold=True)
        y += 49
    if sub:
        n = len(wrap(d, sub, 20, R - M))
        para(d, (M, y + 6), sub, 20, SUB, R - M, 1.36)
        y += 6 + int(20 * 1.36) * n
    return img, d, y + 24


def badge(d, xy, n, col=ACCENT):
    x, y = xy
    d.ellipse([x, y, x + 36, y + 36], fill=col)
    d.text((x + 18, y + 17), str(n), font=f(20, True), fill=WHITE, anchor="mm")


def hbar(d, x0, x1, y, frac, col, h=30, bg=(226, 221, 211)):
    d.rounded_rectangle([x0, y, x1, y + h], radius=h // 2, fill=bg)
    xe = x0 + max(6, int((x1 - x0) * frac))
    d.rounded_rectangle([x0, y, xe, y + h], radius=h // 2, fill=col)
    return xe


# ============================================================ ① 그림 1
def dc_three():
    H = 1000
    img, d, y = canvas(
        H, "블랙박스 · 주차녹화",
        "주차 중에는 충전이 아니라",
        "꺼내 쓰기만 합니다",
        "시동을 끄면 발전기가 멈춥니다. 아이나비 설명서도 '주차 중에는 배터리가 충전되지 않는다'고 적습니다.",
    )
    rows = [
        ("주차 모드", "모션 4.19W · 저전력 0.97W",
         "같은 시간에 4.3배 차이. 저전력은 충격이 있을 때만 저장합니다.", BLUE, BLUE_BG),
        ("녹화 종료 타이머", "6 · 12 · 24 · 48시간",
         "전압과 상관없이 시간이 되면 끕니다. 저전력 모드에서는 이 장치가 먼저 닿습니다.", GREEN, GREEN_BG),
        ("녹화 종료 전압", "12.2V 이상 (겨울 기준)",
         "전압이 기준 아래로 내려가면 끕니다. 12.2V는 충전량 44% 지점입니다.", ACCENT, WARM_BG),
    ]
    for name, lead, desc, col, bg in rows:
        bh = 158
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=WHITE, outline=LINE)
        d.rectangle([M, y, M + 6, y + bh], fill=col)
        text(d, (M + 24, y + 16), name, 25, INK, R - 40, bold=True, tag=name)
        d.rounded_rectangle([M + 24, y + 52, M + 24 + tw(d, lead, 18) + 26, y + 82], radius=15, fill=bg)
        d.text((M + 37, y + 58), lead, font=f(18), fill=col)
        para(d, (M + 24, y + 94), desc, 18, (70, 72, 78), R - M - 44, 1.34)
        y += bh + 12

    d.rounded_rectangle([M, y, R, y + 126], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "순서가 있습니다", 20, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "세 손잡이 중 하나만 돌려도 방전은 늦출 수 있습니다. 효과가 큰 쪽은 전압이 아니라 "
         "모드이고, 그다음이 타이머입니다.", 18, (34, 78, 70), R - M - 40, 1.36)

    brand(d, H, "아이나비 QX100K 설명서 · 픽얼리 계산")
    out = os.path.join(IMG, "dc-fig-three.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 그림 2
def dc_voltage():
    H = 950
    img, d, y = canvas(
        H, "블랙박스 · 차단 전압",
        "12.2V에서 꺼지면",
        "배터리에는 44%만 남습니다",
        "BU-903 휴지 전압표와 세방전지 점검표를 겹친 값입니다. 겨울 권장선은 70~80%입니다.",
    )
    bx0, bx1 = M + 150, R - 92
    # 권장선
    for frac, lab, col in ((0.70, "70%", GREEN), (0.80, "80%", GREEN)):
        x = bx0 + int((bx1 - bx0) * frac)
        for yy in range(y, y + 300, 12):
            d.line([(x, yy), (x, yy + 5)], fill=col, width=2)
        d.text((x, y - 26), lab, font=f(17, True), fill=col, anchor="ma")

    rows = [
        ("11.8V", "0%", 0.02, ACCENT),
        ("12.0V", "16%", 0.16, ACCENT),
        ("12.2V", "44%", 0.44, ACCENT),
        ("12.4V", "69%", 0.69, BLUE),
    ]
    for lab, val, frac, col in rows:
        d.text((M, y + 5), lab, font=f(23, True), fill=INK)
        hbar(d, bx0, bx1, y, frac, col, h=34)
        d.text((bx1 + 12, y + 6), val, font=f(21, True), fill=col)
        y += 62

    y += 4
    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 20

    d.rounded_rectangle([M, y, R, y + 176], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "두 표를 겹치면", 20, INK, R - 40, bold=True)
    lines = [
        "BU-903 — 12.65V 100% · 12.45V 75% · 12.24V 50% · 12.06V 25%",
        "세방전지 — 12.7~12.8V 100% · 12.4V 70% · 12.1~12.2V 50%",
        "회사마다 곡선이 달라 내 배터리 모델의 표로 확인해야 합니다.",
    ]
    yy = y + 50
    for i, s in enumerate(lines):
        text(d, (M + 20, yy), s, 17, (60, 62, 68) if i < 2 else SUB, R - 30, tag=s[:16])
        yy += 36

    y += 190
    d.rounded_rectangle([M, y, R, y + 128], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 14), "그래서 전압만으로는 부족합니다", 20, ACCENT, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "12.4V까지 올려도 70% 선에 겨우 닿습니다. 한파의 답은 전압을 더 올리는 것이 아니라 "
         "녹화 시간을 줄이는 쪽에 있습니다.", 18, (110, 40, 30), R - M - 40, 1.34)

    brand(d, H, "BU-903 · 세방전지 · 픽얼리 계산")
    out = os.path.join(IMG, "dc-fig-voltage.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 그림 3
def dc_cold():
    H = 950
    img, d, y = canvas(
        H, "블랙박스 · 겨울",
        "영하 18℃에서는 힘이 46%,",
        "엔진을 돌리는 힘은 250%",
        "세방전지 '온도와 엔진시동' 표. 25℃를 100으로 둔 상대값입니다.",
    )
    gx0, gx1 = M + 52, R - 16
    gy0, gy1 = y + 4, y + 300

    def py(v):
        return gy1 - (v / 360.0) * (gy1 - gy0)

    for v in (0, 100, 200, 300):
        yy = py(v)
        d.line([(gx0, yy), (gx1, yy)], fill=(224, 219, 208) if v else LINE, width=1)
        d.text((gx0 - 10, yy - 10), f"{v}%", font=f(15), fill=SUB, anchor="ra")

    xs = [gx0 + 60 + i * ((gx1 - gx0 - 100) / 3) for i in range(4)]
    temps = ["25℃", "0℃", "−18℃", "−30℃"]
    out_ = [100, 63, 46, 30]
    need = [100, 165, 250, 350]

    for i in range(3):
        d.line([(xs[i], py(out_[i])), (xs[i + 1], py(out_[i + 1]))], fill=GREEN, width=4)
        d.line([(xs[i], py(need[i])), (xs[i + 1], py(need[i + 1]))], fill=ACCENT, width=4)
    for i in range(4):
        d.ellipse([xs[i] - 7, py(out_[i]) - 7, xs[i] + 7, py(out_[i]) + 7], fill=GREEN)
        d.ellipse([xs[i] - 7, py(need[i]) - 7, xs[i] + 7, py(need[i]) + 7], fill=ACCENT)
        d.text((xs[i], gy1 + 12), temps[i], font=f(19, True), fill=INK, anchor="ma")
    d.text((xs[1], py(63) + 16), "63%", font=f(18, True), fill=GREEN, anchor="ma")
    d.text((xs[2], py(46) + 16), "46%", font=f(18, True), fill=GREEN, anchor="ma")
    d.text((xs[2], py(250) - 30), "250%", font=f(18, True), fill=ACCENT, anchor="ma")
    d.text((xs[3], py(350) - 30), "350%", font=f(18, True), fill=ACCENT, anchor="ma")

    y = gy1 + 46
    d.line([(M + 8, y + 8), (M + 30, y + 8)], fill=GREEN, width=4)
    d.text((M + 38, y), "배터리가 낼 수 있는 힘", font=f(17), fill=SUB)
    d.line([(M + 250, y + 8), (M + 272, y + 8)], fill=ACCENT, width=4)
    d.text((M + 280, y), "엔진을 돌리는 데 필요한 힘", font=f(17), fill=SUB)
    y += 44

    d.rounded_rectangle([M, y, R, y + 156], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 14), "제조사가 붙인 문장", 19, ACCENT, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "\"−10℃ 이하에서 축전지가 50% 이하로 방전이 되었다면 엔진의 시동은 어려우므로 "
         "축전지는 항상 70~80% 이상 충전 상태를 유지할 수 있도록 하여야 한다.\"", 17, (110, 40, 30), R - M - 40, 1.36)
    d.text((R - 16, y + 136), "— 세방전지 「차량용 축전지의 취급방법」", font=f(14), fill=SUB, anchor="ra")

    brand(d, H, "세방전지 · Battery University")
    out = os.path.join(IMG, "dc-fig-cold.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 그림 4
def dc_hours():
    H = 900
    img, d, y = canvas(
        H, "블랙박스 · 녹화 시간",
        "같은 48시간이라도 28%와 6.5%,",
        "60Ah 배터리에서 갈립니다",
        "전류 = 소비전력 ÷ 12V. 모션 4.19W는 349mA, 저전력 0.97W는 81mA입니다.",
    )
    bx0, bx1 = M + 96, R - 66
    maxah = 18.0
    groups = [("6시간", 2.09, 0.48), ("12시간", 4.19, 0.97), ("24시간", 8.38, 1.94), ("48시간", 16.76, 3.88)]
    for lab, mo, lo in groups:
        d.text((M, y + 22), lab, font=f(20, True), fill=INK)
        bw = bx1 - bx0
        wm = int(bw * mo / maxah)
        wl = int(bw * lo / maxah)
        d.rounded_rectangle([bx0, y, bx0 + wm, y + 28], radius=8, fill=BLUE)
        d.text((bx0 + wm + 10, y + 2), f"{mo:.1f}Ah ({mo / 60 * 100:.1f}%)", font=f(16, True), fill=BLUE)
        d.rounded_rectangle([bx0, y + 32, bx0 + max(6, wl), y + 58], radius=8, fill=GREEN)
        d.text((bx0 + max(6, wl) + 10, y + 33), f"{lo:.2f}Ah ({lo / 60 * 100:.1f}%)", font=f(16, True), fill=GREEN)
        y += 78

    y += 2
    d.line([(M + 8, y + 8), (M + 30, y + 8)], fill=BLUE, width=6)
    d.text((M + 38, y), "모션 인식 4.19W", font=f(17), fill=SUB)
    d.line([(M + 230, y + 8), (M + 252, y + 8)], fill=GREEN, width=6)
    d.text((M + 260, y), "저전력 0.97W", font=f(17), fill=SUB)
    y += 44

    d.rounded_rectangle([M, y, R, y + 152], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "48시간 뒤 남는 충전량", 20, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "모션은 72.0%가 남아 세방전지의 70~80% 선에 겨우 걸치고, 저전력은 93.5%가 남습니다. "
         "70Ah·80Ah 배터리라면 모션 48시간에서도 76%·79%가 남습니다.", 18, (34, 78, 70), R - M - 40, 1.34)

    y += 166
    para(d, (M, y), "차량 자체의 암전류와 배선 손실은 넣지 않은 값입니다. 실제로는 더 빨리 줄어듭니다.",
         16, SUB, R - M, 1.3)

    brand(d, H, "아이나비 설명서 · 픽얼리 계산")
    out = os.path.join(IMG, "dc-fig-hours.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 1
def wf_bands():
    H = 850
    img, d, y = canvas(
        H, "와이파이 · 세 대역",
        "2.4GHz는 거리, 5GHz는 속도,",
        "6GHz는 같은 방",
        "대역마다 잘하는 일이 다릅니다. 한 대로 다 덮으려 하면 하나는 포기해야 합니다.",
    )
    cols = [
        ("2.4GHz", "거리", ["도달 거리  김", "속도  낮음", "간섭  많음", "채널  1~13"], "먼 방 · 스마트홈", BLUE, BLUE_BG),
        ("5GHz", "속도", ["도달 거리  중간", "속도  빠름", "간섭  적음", "채널  36~165"], "가까운 방 · PC·TV", GREEN, GREEN_BG),
        ("6GHz", "같은 방", ["도달 거리  짧음", "속도  가장 빠름", "간섭  가장 적음", "채널  1.2GHz 폭"], "같은 공간 · 최신 기기", ACCENT, WARM_BG),
    ]
    cw = (R - M - 24) // 3
    for i, (name, tag, rows, use, col, bg) in enumerate(cols):
        x = M + i * (cw + 12)
        d.rounded_rectangle([x, y, x + cw, y + 330], radius=14, fill=bg)
        text(d, (x + 16, y + 14), name, 26, col, x + cw - 16, bold=True)
        d.rounded_rectangle([x + 16, y + 54, x + 16 + tw(d, tag, 16) + 24, y + 82], radius=14, fill=WHITE)
        d.text((x + 28, y + 58), tag, font=f(16), fill=col)
        yy = y + 98
        for s in rows:
            a, b = s.split("  ")
            d.text((x + 16, yy), a, font=f(15), fill=SUB)
            d.text((x + cw - 16, yy), b, font=f(16, True), fill=INK, anchor="ra")
            yy += 38
        d.rectangle([x + 16, y + 256, x + cw - 16, y + 257], fill=(255, 255, 255, 160))
        d.text((x + 16, y + 268), "이럴 때", font=f(14), fill=SUB)
        para(d, (x + 16, y + 290), use, 16, col, cw - 32, 1.3)
    y += 350

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "그래서 구성은 이렇게", 19, INK, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "5GHz를 기본으로 두고, 닿지 않는 방은 2.4GHz나 유선 AP로 채웁니다. 6GHz는 공유기와 "
         "같은 공간의 기기에만 쓰는 보너스로 두는 편이 현실적입니다.", 18, (60, 62, 68), R - M - 40, 1.34)

    brand(d, H, "ipTIME 공식 안내 · 픽얼리 정리")
    out = os.path.join(IMG, "wf-fig-bands.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 2
def wf_ch24():
    H = 840
    img, d, y = canvas(
        H, "와이파이 · 2.4GHz",
        "겹치지 않는 채널은",
        "1 · 6 · 11 셋뿐입니다",
        "채널 간격은 5MHz, 채널 폭은 20MHz. 이웃 채널끼리 절반씩 겹칩니다.",
    )
    base = y + 190
    left, right = M + 10, R - 10
    n = 13
    step = (right - left) / (n - 1)
    span = 4 * step  # 20MHz = 채널 4칸 폭

    for ch in range(1, n + 1):
        x = left + (ch - 1) * step
        hot = ch in (1, 6, 11)
        col = GREEN if hot else (150, 148, 142)
        alpha = 185 if hot else 60
        d.arc([x - span / 2, base - span / 2, x + span / 2, base + span / 2],
              start=180, end=360, fill=col + (alpha,), width=4 if hot else 2)
    d.line([(left - 12, base), (right + 12, base)], fill=LINE, width=2)
    for ch in range(1, n + 1):
        x = left + (ch - 1) * step
        hot = ch in (1, 6, 11)
        if hot:
            d.ellipse([x - 6, base - 6, x + 6, base + 6], fill=GREEN)
        d.text((x, base + 12), str(ch), font=f(17, hot), fill=GREEN if hot else SUB, anchor="ma")

    y = base + 58
    d.rounded_rectangle([M, y, R, y + 96], radius=10, fill=GREEN_BG)
    text(d, (M + 18, y + 12), "1번 2,412MHz · 6번 2,437MHz · 11번 2,462MHz", 18, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 44), "25MHz씩 떨어져 20MHz 폭이 딱 붙지 않고 섭니다.", 16, (34, 78, 70), R - M - 36, 1.3)

    y += 116
    d.rounded_rectangle([M, y, R, y + 120], radius=10, fill=(255, 255, 255), outline=LINE)
    text(d, (M + 18, y + 12), "40MHz를 쓰면", 18, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 44),
         "채널 두 칸을 통째로 먹습니다. 이웃과 겹칠 확률만 높아지고 얻는 것이 거의 없어, "
         "2.4GHz는 20MHz가 실용적입니다.", 16, (70, 72, 78), R - M - 36, 1.32)

    brand(d, H, "ipTIME · TP-Link 공식 안내")
    out = os.path.join(IMG, "wf-fig-ch24.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 3
def wf_ch5():
    H = 760
    img, d, y = canvas(
        H, "와이파이 · 5GHz",
        "넓지만 절반은 레이더를",
        "비켜 줘야 합니다",
        "국내 5GHz. 52~64·100~140은 DFS라 레이더가 잡히면 채널을 옮깁니다.",
    )
    groups = [
        ("36 40 44 48", "5170~5250", False, GREEN),
        ("52 56 60 64", "5250~5330", True, ACCENT),
        ("100 ~ 140", "5490~5720", True, ACCENT),
        ("149 153 157 161 165", "5735~5835", False, GREEN),
    ]
    total = sum(len(g[0].split()) for g in groups)
    bx = M
    for chans, freq, dfs, col in groups:
        cnt = len(chans.split())
        bw = int((R - M) * cnt / total) - 6
        bg = WARM_BG if dfs else GREEN_BG
        d.rounded_rectangle([bx, y, bx + bw, y + 96], radius=10, fill=bg)
        d.text((bx + 12, y + 12), chans, font=f(17, True), fill=col, limit=bx + bw - 8, tag=chans)
        d.text((bx + 12, y + 40), freq + "MHz", font=f(14), fill=SUB)
        d.text((bx + 12, y + 66), "DFS" if dfs else "DFS 없음", font=f(15, True), fill=col)
        bx += bw + 6
    y += 112

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "사라졌다 나타나는 이유", 19, INK, R - 40, bold=True)
    items = [
        "켤 때 레이더 확인 — 보통 60초, 116~128번은 약 10분. 그동안 5GHz가 검색되지 않습니다.",
        "사용 중 레이더 감지 — 다른 채널로 옮기고, 연결된 기기가 잠시 끊겼다 다시 붙습니다.",
    ]
    yy = y + 46
    for s in items:
        badge(d, (M + 18, yy - 2), items.index(s) + 1, ACCENT)
        para(d, (M + 64, yy), s, 16, (60, 62, 68), R - M - 84, 1.32)
        yy += 52

    y += 164
    d.rounded_rectangle([M, y, R, y + 120], radius=10, fill=(255, 255, 255), outline=LINE)
    text(d, (M + 18, y + 12), "160MHz는 DFS를 피할 수 없습니다", 18, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 44),
         "36~64 또는 100~128을 묶으므로 어느 쪽이든 DFS가 들어갑니다. 폭을 80MHz로 낮추고 "
         "36~48·149~161에 고정하면 끊김이 줄어듭니다.", 16, (70, 72, 78), R - M - 36, 1.32)

    brand(d, H, "ipTIME · TP-Link 공식 안내")
    out = os.path.join(IMG, "wf-fig-ch5.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 4
def wf_wall():
    H = 1050
    img, d, y = canvas(
        H, "와이파이 · 벽",
        "벽 하나가 신호를",
        "10분의 1로 줄입니다",
        "화웨이 무선랜 설계 가이드. 120mm 벽돌벽 10dB(2.4GHz) · 20dB(5GHz).",
    )
    bx0, bx1 = M + 168, R - 118
    maxdb = 36.0
    rows = [
        ("나무문 40mm", 3, 4),
        ("유리 8mm", 4, 7),
        ("벽돌 120mm", 10, 20),
        ("벽돌 240mm", 15, 25),
        ("콘크리트 240mm", 25, 30),
        ("강판 80mm", 30, 35),
    ]
    for lab, a, b in rows:
        d.text((M, y + 8), lab, font=f(16, True), fill=INK, limit=bx0 - 8, tag=lab)
        wa = int((bx1 - bx0) * a / maxdb)
        wb = int((bx1 - bx0) * b / maxdb)
        d.rounded_rectangle([bx0, y, bx0 + wa, y + 20], radius=6, fill=BLUE)
        d.rounded_rectangle([bx0, y + 24, bx0 + wb, y + 44], radius=6, fill=ACCENT)
        d.text((bx1 + 6, y - 2), f"{a}", font=f(14), fill=BLUE)
        d.text((bx1 + 6, y + 22), f"{b}", font=f(14, True), fill=ACCENT)
        y += 62

    y += 2
    d.line([(M + 8, y + 8), (M + 30, y + 8)], fill=BLUE, width=6)
    d.text((M + 38, y), "2.4GHz", font=f(16), fill=SUB)
    d.line([(M + 140, y + 8), (M + 162, y + 8)], fill=ACCENT, width=6)
    d.text((M + 170, y), "5GHz", font=f(16), fill=SUB)
    y += 40

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "dB를 감으로 바꾸면", 19, INK, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "3dB는 절반, 10dB는 10분의 1, 20dB는 100분의 1입니다. 벽돌벽 하나에서 2.4GHz는 10분의 1, "
         "5GHz는 100분의 1이 됩니다.", 18, (60, 62, 68), R - M - 40, 1.34)

    y += 164
    d.rounded_rectangle([M, y, R, y + 124], radius=10, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "벽이 없어도 6.7dB 차이", 18, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 44),
         "자유공간에서도 5GHz는 같은 거리에서 약 6.7dB를 더 잃습니다. 층간 손실까지 더해지면 "
         "위층 방이 유독 약해집니다.", 16, (52, 74, 104), R - M - 36, 1.32)

    brand(d, H, "화웨이 WLAN 설계 가이드 · ITU-R P.1238")
    out = os.path.join(IMG, "wf-fig-wall.png")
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
    text(d, (70, 148), l1, 74, PAPER, w - 90, bold=True)
    text(d, (70, 240), l2, 74, PAPER, w - 90, bold=True)
    text(d, (72, 352), note, 26, SUB, w - 90)

    cy = 452
    for c in chips:
        wd = tw(d, c, 26)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 58], radius=29, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(26), fill=(228, 224, 216))
        cy += 74

    if kind == "battery":
        # 배터리 + 잔량 게이지
        bx, by = 1010, 210
        d.rounded_rectangle([bx, by, bx + 460, by + 320], radius=16, fill=(38, 42, 50), outline=(110, 116, 126), width=3)
        d.rectangle([bx + 28, by + 96, bx + 300, by + 214], fill=(26, 29, 34), outline=(150, 156, 166), width=2)
        d.rectangle([bx + 28, by + 140, bx + 146, by + 214], fill=(196, 52, 38))
        d.rectangle([bx + 300, by + 136, bx + 316, by + 174], fill=(150, 156, 166))
        d.text((bx + 24, by + 26), "잔존 44%", font=f(42, True), fill=(240, 150, 130))
        d.text((bx + 24, by + 232), "12.2V에서 차단", font=f(24), fill=(206, 200, 190))
        d.text((bx + 24, by + 270), "겨울 권장 70~80%", font=f(24, True), fill=(150, 200, 185))
    elif kind == "wifi":
        # 채널 막대 + DFS
        bx, by = 1000, 200
        d.rounded_rectangle([bx, by, bx + 500, by + 420], radius=16, fill=(34, 38, 46), outline=(104, 110, 120), width=2)
        cols = [(31, 120, 100), (196, 52, 38), (196, 52, 38), (31, 120, 100)]
        bw = 110
        for i, c in enumerate(cols):
            x = bx + 26 + i * (bw + 8)
            d.rounded_rectangle([x, by + 70, x + bw, by + 300], radius=10, fill=c)
            d.text((x + bw / 2, by + 110), "36" if i == 0 else ("52" if i == 1 else ("100" if i == 2 else "149")),
                   font=f(30, True), fill=(255, 255, 255), anchor="ma")
        d.text((bx + 26, by + 320), "DFS 없음", font=f(22, True), fill=(150, 200, 185))
        d.text((bx + 160, by + 320), "DFS", font=f(22, True), fill=(240, 150, 130))
        d.text((bx + 250, by + 320), "DFS", font=f(22, True), fill=(240, 150, 130))
        d.text((bx + 340, by + 320), "DFS 없음", font=f(22, True), fill=(150, 200, 185))
        d.text((bx + 26, by + 362), "160MHz는 항상 DFS 포함", font=f(22), fill=(206, 200, 190))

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
    text(d, (62, 108), l1, 46, PAPER, w - 100, bold=True)
    text(d, (62, 168), l2, 46, PAPER, w - 100, bold=True)
    text(d, (64, 266), note, 21, SUB, w - 100)

    cy = 218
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

    dc_three()
    dc_voltage()
    dc_cold()
    dc_hours()
    wf_bands()
    wf_ch24()
    wf_ch5()
    wf_wall()

    thumb("thumb-dashcam-battery.png", "WINTER · DASHCAM", "12.2V에서 꺼져도", "44%만 남습니다",
          ["모션 4.19W / 저전력 0.97W", "60Ah 48시간 = 28%", "영하 18℃ 출력 46%"],
          "블랙박스 주차녹화와 배터리 — 차단 전압·녹화 시간 계산", accent=BLUE, kind="battery")
    thumb("thumb-wifi-channel.png", "WI-FI · CHANNEL", "5GHz가 사라지는 건", "DFS 때문입니다",
          ["1·6·11 셋뿐", "36~48 / 149~161", "벽 하나에 -20dB"],
          "와이파이가 끊기는 이유 — 2.4GHz·5GHz 채널과 공유기 자리", accent=ACCENT, kind="wifi")

    og_card("og-dashcam-battery.png", "구매 가이드 · 블랙박스", "12.2V로 꺼져도", "44%만 남습니다",
            "제휴 링크 없는 정보성 가이드 · 2026-12-18 기준",
            ["60Ah 48h = 28%", "영하 18℃ 46%", "겨울엔 모드부터"], accent=BLUE)
    og_card("og-wifi-channel.png", "구매 가이드 · 와이파이", "끊김은 전파,", "사라짐은 DFS",
            "제휴 링크 없는 정보성 가이드 · 2026-12-18 기준",
            ["1·6·11", "36~48 / 149~161", "벽 하나 20dB"], accent=ACCENT)
