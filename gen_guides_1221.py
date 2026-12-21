#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-21)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 스마트폰·노트북 배터리 수명 — 80% 충전, 사이클(500·1,000회), 전압·방전 깊이·온도, 보관
  ② 기계식 키보드 스위치 — 체리 MX 스펙(적·갈·청·흑·은축), 이동 거리, 핫스왑 3핀·5핀, 폴링레이트·홀 이펙트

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
PURPLE = (88, 60, 122)
PURPLE_BG = (238, 233, 245)
GOLD = (176, 128, 52)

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


# ============================================================ ① 배터리 그림 1
def bat_cycle():
    H = 980
    img, d, y = canvas(
        H, "배터리 · 사이클과 기준",
        "100% 한 번이 아니라,",
        "합계 100%가 1사이클",
        "애플은 아이폰 15 이후 모델에 1,000사이클(80% 용량), 14 이전 모델에 500사이클 기준을 둡니다. 2025년 6월 20일부터 EU에서 파는 스마트폰의 최소 요건은 800사이클입니다.",
    )
    # 75% + 25% = 1 cycle
    d.rounded_rectangle([M, y, R, y + 108], radius=12, fill=BLUE_BG)
    text(d, (M + 20, y + 14), "사이클의 정의", 18, BLUE, R - 30, bold=True)
    boxes = [("1일 차", "75% 사용", BLUE), ("밤", "충전", GREEN), ("2일 차", "25% 사용", BLUE)]
    bx = M + 20
    bw, bh = 164, 58
    for i, (lab, val, col) in enumerate(boxes):
        d.rounded_rectangle([bx, y + 44, bx + bw, y + 44 + bh], radius=10, fill=WHITE, outline=col, width=2)
        text(d, (bx + 12, y + 50), lab, 13, SUB)
        text(d, (bx + 12, y + 66), val, 19, col, px := bx + bw - 8, bold=True)
        bx += bw
        if i < 2:
            text(d, (bx + 7, y + 58), "+" if i == 1 else "→", 24, col, bx + 32, bold=True)
            bx += 34
    text(d, (bx + 4, y + 58), "= 1사이클", 21, ACCENT, R, bold=True)
    y += 124

    # three standard cards
    cards = [
        ("500회", "iPhone 14 이하", "80% 용량 유지 · Apple", BLUE),
        ("1,000회", "iPhone 15 이후", "80% 용량 유지 · Apple", GREEN),
        ("800회", "EU 스마트폰 최소", "80% 용량 · 2025-06-20~", ACCENT),
    ]
    cw = (R - M - 32) // 3
    for i, (num, who, desc, col) in enumerate(cards):
        x = M + i * (cw + 16)
        d.rounded_rectangle([x, y, x + cw, y + 128], radius=14, fill=WHITE, outline=LINE)
        d.rectangle([x, y, x + 8, y + 128], fill=col)
        text(d, (x + 22, y + 12), num, 40, col, x + cw - 10, bold=True)
        text(d, (x + 22, y + 68), who, 17, INK, x + cw - 10, bold=True)
        text(d, (x + 22, y + 94), desc, 14, SUB, x + cw - 8)
    y += 146

    # daily usage table
    d.rounded_rectangle([M, y, R, y + 274], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "하루 사용량별 500회·1,000회 도달 연수 (픽얼리 계산)", 19, INK, R - 30, bold=True)
    cols = [("하루 사용량", M + 20), ("연간 사이클", M + 190), ("500회까지", M + 400), ("1,000회까지", M + 585)]
    for lab, x in cols:
        text(d, (x, y + 50), lab, 15, SUB, x + 180, bold=True)
    rows = [("용량의 40%", "146회", "3.4년", "6.8년"),
            ("용량의 60%", "219회", "2.3년", "4.6년"),
            ("용량의 80%", "292회", "1.7년", "3.4년"),
            ("용량의 100%", "365회", "1.4년", "2.7년")]
    yy = y + 78
    for i, (a, b, c, e) in enumerate(rows):
        if i == 3:
            d.rectangle([M + 10, yy - 3, R - 10, yy + 25], fill=WARM_BG)
        text(d, (M + 20, yy), a, 17, INK)
        text(d, (M + 190, yy), b, 17, INK)
        text(d, (M + 400, yy), c, 17, BLUE, bold=True)
        text(d, (M + 585, yy), e, 17, GREEN, bold=True)
        yy += 34
    text(d, (M + 20, y + 224), "5,000mAh 폰을 하루 3,000mAh 쓰면 용량의 60% → 219회/년 → 500회 2.3년 · 1,000회 4.6년.", 15, SUB, R - 16)
    y += 290

    d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=WARM_BG)
    para(d, (M + 18, y + 13),
         "이상 조건(80% 용량 도달) 기준입니다. 실제 수명은 온도·충전 상태·충전 속도에 따라 더 짧아지고, 사이클 수는 아이폰 15 이후·iOS 17.4 이상에서 설정 > 배터리 > 배터리 성능 상태에서 볼 수 있습니다.",
         17, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "Apple · European Commission 공식")
    out = os.path.join(IMG, "bat-fig-cycle.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 배터리 그림 2
def bat_voltage():
    H = 950
    img, d, y = canvas(
        H, "배터리 · 충전 전압",
        "4.20V 완충이 300~500회,",
        "4.06V는 600~1,000회",
        "Battery University BU-808(코발트 계열 추정치, 70% 용량까지). 70mV 낮추면 용량이 약 10% 줄고, 0.10V 낮추면 사이클이 약 2배가 됩니다.",
    )
    rows = [
        ("4.20V", "100%", 300, 500, ACCENT),
        ("4.13V", "90%", 400, 700, ACCENT),
        ("4.06V", "81%", 600, 1000, BLUE),
        ("4.00V", "73%", 850, 1500, BLUE),
        ("3.92V", "65%", 1200, 2000, GREEN),
        ("3.85V", "60%", 2400, 4000, GREEN),
    ]
    x0, x1 = M + 158, R - 150
    maxv = 4200.0
    for lab, cap, lo, hi, col in rows:
        text(d, (M, y + 2), lab, 21, INK, x0 - 8, bold=True)
        text(d, (M + 92, y + 6), cap, 15, SUB, x0 - 4)
        d.rounded_rectangle([x0, y + 6, x0 + int((x1 - x0) * hi / maxv), y + 34], radius=9, fill=col)
        xa = x0 + int((x1 - x0) * lo / maxv)
        d.line([(xa, y + 8), (xa, y + 32)], fill=WHITE, width=3)
        text(d, (x1 + 10, y + 6), f"{lo:,}~{hi:,}회", 17, col, R + 6, bold=True)
        y += 62
    y += 10

    d.rounded_rectangle([M, y, R, y + 124], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "80% 제한이 대략 4.10~4.13V — 용량 90% 남기고 사이클 1.5~2배", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "충전 전압을 조금 낮추면 담는 용량을 10%쯤 덜 쓰는 대신 사이클이 크게 늘어납니다. 실제 전압·용량 곡선은 셀과 제조사마다 다르므로 이 표는 방향과 크기를 보는 기준입니다.",
         17, (110, 40, 30), R - M - 36, 1.36)
    y += 138

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 14),
         "BU-808은 30℃ 이상을 '높은 온도', 4.10V/cell 이상을 '높은 전압'으로 봅니다. 가장 나쁜 상태는 '완충된 배터리를 높은 온도에 두는 것'이고, 전압 스트레스를 줄이는 최적점으로 3.92V/cell을 꼽습니다.",
         17, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "Battery University BU-808 (2026-12 확인)")
    out = os.path.join(IMG, "bat-fig-voltage.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 배터리 그림 3
def bat_dod():
    H = 980
    img, d, y = canvas(
        H, "배터리 · 방전 깊이(DoD)",
        "100% 다 쓰면 300회,",
        "40%만 쓰면 1,000회",
        "BU-808 Table 2 — NMC(코발트 계열) 리튬이온이 70% 용량까지 견디는 사이클. 괄호 안은 100% 사이클로 환산한 총에너지(픽얼리 계산)입니다.",
    )
    rows = [
        ("100%", 300, 300, ACCENT, "100 → 0%"),
        ("80%", 400, 320, ACCENT, "100 → 20%"),
        ("60%", 600, 360, BLUE, "80 → 20%"),
        ("40%", 1000, 400, GREEN, "80 → 40%"),
        ("20%", 2000, 400, GREEN, "60 → 40%"),
    ]
    x0, x1 = M + 96, R - 250
    maxv = 2200.0
    for lab, cyc, eq, col, rng in rows:
        text(d, (M, y + 2), lab, 21, INK, x0 - 8, bold=True)
        w = int((x1 - x0) * cyc / maxv)
        d.rounded_rectangle([x0, y + 4, x0 + w, y + 34], radius=9, fill=col)
        text(d, (x0 + w + 10, y + 4), f"{cyc:,}회", 17, col, R - 150, bold=True)
        text(d, (R - 140, y + 5), f"환산 {eq}", 16, INK, R, bold=True)
        text(d, (x0, y + 38), rng, 13, SUB, x0 + 200)
        y += 66
    y += 6

    d.rounded_rectangle([M, y, R, y + 120], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 12), "같은 배터리에서 뽑는 총에너지 — 100% 300 → 40% 400 (+33%)", 19, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "100% 사이클 300회(300) · 80% 400회(320) · 60% 600회(360) · 40% 1,000회(400) · 20% 2,000회(400). "
         "40% 안팎에서 총에너지 이득이 가장 크고, 그보다 잘게 쪼개는 것은 실용적 이득이 줄어듭니다.",
         17, (34, 78, 70), R - M - 36, 1.36)
    y += 134

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 14),
         "부분 충전은 손상이 아니고 메모리 효과도 없습니다(BU-808). 0%까지 완전 방전은 피하고, 하루 중 20~80% 구간에서 쪼개 충전하면 전압 스트레스가 가장 적습니다. 애플도 '하루 중 부분 충전은 해가 없다'고 안내합니다.",
         17, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "Battery University BU-808 · Apple")
    out = os.path.join(IMG, "bat-fig-dod.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 배터리 그림 4
def bat_temp():
    H = 960
    img, d, y = canvas(
        H, "배터리 · 온도와 보관",
        "완충으로 1년 두면 25℃ 80%,",
        "40℃ 65% — 40% 충전은 96%·85%",
        "BU-808 Table 3 — 저장 전 충전량과 온도에 따른 1년 뒤 잔존 용량. 60℃의 값은 3개월 뒤. 애플 적정 환경은 16~22℃, 35℃ 이상 충전은 수명을 영구적으로 줄입니다.",
    )
    # legend
    d.rounded_rectangle([M, y + 4, M + 22, y + 24], radius=4, fill=GREEN)
    text(d, (M + 30, y), "40% 충전", 16, GREEN, bold=True)
    d.rounded_rectangle([M + 150, y + 4, M + 172, y + 24], radius=4, fill=ACCENT)
    text(d, (M + 180, y), "100% 충전", 16, ACCENT, bold=True)
    y += 40

    x0, x1 = M + 130, R - 90
    rows = [
        ("0℃", 98, 94, ""),
        ("25℃", 96, 80, ""),
        ("40℃", 85, 65, ""),
        ("60℃", 75, 60, " · 3개월"),
    ]
    for lab, v40, v100, note in rows:
        text(d, (M, y + 2), lab, 21, INK, x0 - 8, bold=True)
        if note:
            text(d, (M, y + 30), "3개월", 13, SUB, x0 - 6)
        # 40% charge
        w1 = int((x1 - x0) * v40 / 100.0)
        d.rounded_rectangle([x0, y + 2, x0 + w1, y + 26], radius=8, fill=GREEN)
        text(d, (x0 + w1 + 8, y + 2), f"{v40}%", 16, GREEN, R - 40, bold=True)
        # 100% charge
        w2 = int((x1 - x0) * v100 / 100.0)
        d.rounded_rectangle([x0, y + 32, x0 + w2, y + 56], radius=8, fill=ACCENT)
        text(d, (x0 + w2 + 8, y + 32), f"{v100}%", 16, ACCENT, R, bold=True)
        y += 78
        if lab == "40℃":
            d.line([(M, y - 4), (R, y - 4)], fill=LINE, width=1)
        y += 4
    y += 8

    d.rounded_rectangle([M, y, R, y + 124], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "여름 차 안·직사광선·이불 위 충전은 피합니다", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "아이폰은 너무 뜨겁거나 차가우면 충전을 멈추거나 80% 이상 충전을 제한하고, iOS 16부터는 잠금 화면에 '충전 일시 중지'를 띄웁니다. 충전 중 뜨거우면 케이스를 벗기고, 차 안 여름 대시보드는 배터리뿐 아니라 기기 전체에 해롭습니다.",
         17, (110, 40, 30), R - M - 36, 1.36)
    y += 138

    d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=BLUE_BG)
    para(d, (M + 18, y + 13),
         "장기 보관은 50% 충전·전원 끔·32℃ 미만 건조한 곳(Apple). 6개월이 넘으면 6개월마다 50%까지 채웁니다. 완전 방전 상태로 두면 다시 충전되지 않을 수 있습니다.",
         17, (52, 74, 104), R - M - 36, 1.36)

    brand(d, H, "Battery University BU-808 · Apple")
    out = os.path.join(IMG, "bat-fig-temp.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 키보드 그림 1
def kbd_switches():
    H = 1170
    img, d, y = canvas(
        H, "키보드 · 체리 MX 스펙",
        "적축 45cN, 갈축 55cN,",
        "청축·흑축은 60cN",
        "체리 MX2A 공식 제품 페이지 기준(1cN≈1gf). 갈축·청축은 데이터시트에 작동 힘과 압력점 힘을 따로 적습니다: 갈축 45/55cN, 청축 50/60cN.",
    )
    # table header
    cols = [("축", M + 16), ("특성", M + 218), ("동작 힘", M + 394), ("프리/토탈", M + 496), ("내구", M + 650)]
    for lab, x in cols:
        text(d, (x, y), lab, 15, SUB, x + 140, bold=True)
    y += 28
    rows = [
        ("Red 적축", "리니어", "45cN", "2.0 / 4.0mm", "> 1억", (196, 52, 38)),
        ("Brown 갈축", "택타일", "55cN", "2.0 / 4.0mm", "> 1억", (122, 80, 40)),
        ("Blue 청축", "택타일+클릭", "60cN", "2.2 / 4.0mm", "> 5,000만", (40, 72, 112)),
        ("Black 흑축", "리니어", "60cN", "2.0 / 4.0mm", "> 1억", (40, 42, 48)),
        ("Speed Silver 은축", "리니어", "45cN", "1.2 / 3.4mm", "> 1억", (146, 152, 162)),
        ("Silent Red 저소음", "리니어·저소음", "45cN", "1.9 / 3.7mm", "> 5,000만", (190, 96, 102)),
        ("Low Profile Red", "리니어", "45cN", "1.2 / 3.2mm", "> 1억", (196, 52, 38)),
        ("Low Profile Speed", "리니어", "45cN", "1.0 / 3.2mm", "> 1억", (146, 152, 162)),
    ]
    row_h = 50
    for i, (name, typ, force, trav, life, col) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y - 4, R, y + row_h - 8], radius=8, fill=GREY_BG)
        d.rounded_rectangle([M + 16, y + 8, M + 36, y + 28], radius=4, fill=col)
        text(d, (M + 46, y + 5), name, 17, INK, M + 214, bold=True)
        text(d, (M + 218, y + 6), typ, 15, (70, 72, 78), M + 390)
        text(d, (M + 394, y + 5), force, 17, BLUE if force == "45cN" else (ACCENT if force == "60cN" else GREEN), M + 490, bold=True)
        text(d, (M + 496, y + 6), trav, 15, INK, M + 640)
        text(d, (M + 650, y + 6), life, 15, SUB, R)
        y += row_h
    y += 8

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "같은 힘이어도 표기 항목이 다릅니다", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "체리 제품 페이지의 갈축 '동작 힘 55cN'은 데이터시트의 '압력점 힘 55cN'이고, 작동(접점) 힘은 45cN입니다. 청축도 페이지 60cN · 데이터시트 작동 50cN/압력점 60cN입니다. 비교할 때는 같은 항목을 맞춰야 합니다.",
         17, (52, 74, 104), R - M - 36, 1.36)
    y += 126

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "클론 브랜드는 gf 단위와 공차를 함께 봅니다", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "Gateron G Pro 3.0은 White 38±15gf, Red 45±15gf, Yellow 50±15gf, Brown 55±15gf(택타일), Blue 60±15gf(클리키), Black 60±15gf로 표기합니다. 공차가 ±15gf라 같은 이름의 스위치도 손맛이 조금씩 다릅니다.",
         17, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "CHERRY · GATERON 공식 스펙")
    out = os.path.join(IMG, "kbd-fig-switches.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 키보드 그림 2
def kbd_travel():
    H = 960
    img, d, y = canvas(
        H, "키보드 · 이동 거리",
        "2.0mm에서 눌리던 키가,",
        "은축 1.2mm · 로우프로파일 1.0mm",
        "프리트래블은 키가 눌리기 시작해 접점이 닿기까지, 토탈 트래블은 끝까지 누른 거리입니다. 체리는 MX SPEED가 MX RED보다 최대 40% 빠르다고 설명합니다.",
    )
    d.rounded_rectangle([M, y + 4, M + 20, y + 24], radius=4, fill=BLUE)
    text(d, (M + 28, y), "프리트래블(작동점)", 15, BLUE, bold=True)
    d.rounded_rectangle([M + 190, y + 4, M + 210, y + 24], radius=4, fill=(214, 208, 197))
    text(d, (M + 218, y), "토탈 트래블", 15, SUB, bold=True)
    y += 40
    rows = [
        ("MX Red 적축", 2.0, 4.0, BLUE),
        ("MX Speed Silver 은축", 1.2, 3.4, ACCENT),
        ("MX Silent Red", 1.9, 3.7, BLUE),
        ("MX Low Profile Red", 1.2, 3.2, GREEN),
        ("MX Low Profile Speed", 1.0, 3.2, ACCENT),
    ]
    x0, x1 = M + 242, R - 138
    maxv = 4.2
    for name, pre, tot, col in rows:
        text(d, (M, y + 4), name, 17, INK, x0 - 10, bold=True)
        # total travel bar
        wt = int((x1 - x0) * tot / maxv)
        d.rounded_rectangle([x0, y + 4, x0 + wt, y + 34], radius=9, fill=(226, 221, 211))
        wp = int((x1 - x0) * pre / maxv)
        d.rounded_rectangle([x0, y + 4, x0 + wp, y + 34], radius=9, fill=col)
        text(d, (x0 + wt + 10, y + 5), f"{pre:.1f} / {tot:.1f}mm", 17, col, R + 8, bold=True)
        y += 64
    y += 12

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 12), "로우 프로파일은 높이 11.9mm — 표준보다 약 35% 얇음", 19, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "노트북·슬림 키보드에 들어가고, 같은 45cN에 프리트래블만 1.0~1.2mm로 줄였습니다. 다만 1.0mm 작동점은 손이 스치기만 해도 눌릴 수 있어, 리뷰와 타건 샘플로 먼저 확인하십시오.",
         17, (34, 78, 70), R - M - 36, 1.36)
    y += 132

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "은축은 '빠른 만큼 오타'도 같이 봅니다", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "2.0mm → 1.2mm는 0.8mm 차이지만, 손가락이 키를 스치고 지나갈 때 걸리는 빈도는 확실히 달라집니다. FPS 게임이 아니면 일반 적축·갈축이 안전합니다.",
         17, (110, 40, 30), R - M - 36, 1.36)

    brand(d, H, "CHERRY 공식 제품 페이지 · CHERRY 블로그")
    out = os.path.join(IMG, "kbd-fig-travel.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 키보드 그림 3
def kbd_hotswap():
    H = 1130
    img, d, y = canvas(
        H, "키보드 · 핫스왑과 핀",
        "3핀인지 5핀인지,",
        "보드와 스위치를 맞춥니다",
        "핫스왑 소켓은 납땜 없이 스위치를 뽑고 바꾸는 구조입니다. MX 호환 스위치는 3핀(플레이트 마운트)과 5핀(PCB 마운트)으로 나뉩니다.",
    )
    cw = (R - M - 16) // 2
    cards = [
        ("3핀 · 플레이트 마운트", False, BLUE, BLUE_BG,
         "금속 핀 2개 + 가운데 플라스틱 기둥 1개. 핫스왑 보드 대부분이 받습니다."),
        ("5핀 · PCB 마운트", True, GREEN, GREEN_BG,
         "플러스 양옆 플라스틱 다리 2개. 보드에 그 구멍이 있어야 그대로 들어갑니다."),
    ]
    for i, (title, five, col, bg, desc) in enumerate(cards):
        x = M + i * (cw + 16)
        d.rounded_rectangle([x, y, x + cw, y + 402], radius=16, fill=bg)
        text(d, (x + 20, y + 14), title, 21, col, x + cw - 14, bold=True)
        # switch bottom drawing
        cx = x + cw // 2
        top = y + 60
        d.rounded_rectangle([cx - 78, top, cx + 78, top + 120], radius=14, fill=INK)
        d.rounded_rectangle([cx - 46, top + 20, cx + 46, top + 64], radius=8, fill=(60, 64, 72))
        d.text((cx, top + 42), "MX", font=f(20, True), fill=PAPER, anchor="mm")
        # metal pins
        for dx in (-36, 36):
            d.rounded_rectangle([cx + dx - 7, top + 120, cx + dx + 7, top + 196], radius=3, fill=GOLD)
        # center post
        d.rounded_rectangle([cx - 8, top + 120, cx + 8, top + 162], radius=3, fill=(130, 134, 142))
        if five:
            for dx in (-64, 64):
                d.rounded_rectangle([cx + dx - 7, top + 120, cx + dx + 7, top + 170], radius=3, fill=(180, 186, 196))
            d.text((cx, top + 214), "+ 옆 다리 2개", font=f(15, True), fill=col, anchor="ma")
            text(d, (x + 20, top + 246), "5핀 스위치", 17, col, bold=True)
        else:
            d.text((cx, top + 214), "금속 2 + 기둥 1", font=f(15, True), fill=col, anchor="ma")
            text(d, (x + 20, top + 246), "3핀 스위치", 17, col, bold=True)
        para(d, (x + 20, top + 274), desc, 15, (56, 58, 64), cw - 36, 1.36)
    y += 420

    boxes = [
        (GREEN_BG, GREEN, "5핀 보드 + 3핀 스위치 → 그대로 장착", "키캡을 뺄 때 스위치가 소켓과 함께 더 쉽게 빠질 수 있습니다(Glorious)."),
        (WARM_BG, ACCENT, "3핀 보드 + 5핀 스위치 → 플라스틱 다리 2개만 자르기", "금속 핀은 절대 자르지 않습니다. 핀을 자른 뒤에는 다시 원래 형태로 돌아가지 않습니다."),
        (GREY_BG, INK, "핀 수는 타건감을 바꾸지 않습니다", "지지력만 다릅니다(Gateron). Kailh 소켓 보드는 아래쪽 간섭으로 PCB 마운트 다리가 걸려 다리를 자르는 경우가 있고, 꽂을 때 금속 핀이 휘지 않았는지 확인합니다."),
    ]
    for bg, col, head, body in boxes:
        d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=bg)
        text(d, (M + 18, y + 10), head, 18, col, R - 30, bold=True)
        para(d, (M + 18, y + 40), body, 15, (60, 62, 68), R - M - 36, 1.36)
        y += 100

    brand(d, H, "Gateron · Glorious · Kailh 공식")
    out = os.path.join(IMG, "kbd-fig-hotswap.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 키보드 그림 4
def kbd_polling():
    H = 1000
    img, d, y = canvas(
        H, "키보드 · 폴링레이트와 아날로그",
        "1,000Hz는 1ms, 8,000Hz는",
        "0.125ms — 8배 자주 묻습니다",
        "USB 폴링은 PC가 키보드에 새 입력을 묻는 간격입니다. 8,000Hz는 키보드 안의 스캔까지 같은 주기로 돌아야 '진짜 8K'가 됩니다(Wooting).",
    )
    x0, x1 = M + 150, R - 20
    # 1kHz bar
    text(d, (M, y + 6), "1,000Hz", 20, INK, x0 - 8, bold=True)
    d.rounded_rectangle([x0, y + 4, x1, y + 40], radius=9, fill=BLUE)
    d.text(((x0 + x1) // 2, y + 22), "1ms에 한 번", font=f(18, True), fill=WHITE, anchor="mm")
    y += 56
    # 8kHz bar = 8 cells
    text(d, (M, y + 6), "8,000Hz", 20, INK, x0 - 8, bold=True)
    cellw = (x1 - x0) / 8.0
    for i in range(8):
        cx0 = int(x0 + i * cellw) + 2
        cx1 = int(x0 + (i + 1) * cellw) - 2
        d.rounded_rectangle([cx0, y + 4, cx1, y + 34], radius=6, fill=ACCENT if i % 2 == 0 else (214, 92, 74))
    text(d, (x0, y + 40), "0.125ms마다 한 번 — 1ms 안에 8번 (칸 하나가 0.125ms)", 14, ACCENT, R, tag="8k-caption")
    y += 76

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "공식 수치 두 가지", 18, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "Wooting 80HE: True 8kHz, 0.125ms, USB 2.0 이상이면 됨. Razer Huntsman V3 Pro 8KHz: 평균 0.48ms(0.1mm 작동점·8kHz, 스위치 접점부터 USB 포트까지 측정).",
         16, (52, 74, 104), R - M - 36, 1.36)
    y += 106

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "NKRO와 6키 롤오버", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 44),
         "USB 부팅 프로토콜(BIOS용)은 수정키 8개 + 일반키 6개까지만 보냅니다. OS가 쓰는 HID 보고서 프로토콜은 NKRO(동시 입력 전부)를 지원합니다. Keychron 블루투스는 모델에 따라 5키·6키 롤오버이고 유선은 NKRO입니다.",
         16, (60, 62, 68), R - M - 36, 1.36)
    y += 126

    d.rounded_rectangle([M, y, R, y + 140], radius=12, fill=PURPLE_BG)
    text(d, (M + 18, y + 12), "홀 이펙트 — 작동점을 0.1~4.0mm에서 고릅니다", 19, PURPLE, R - 30, bold=True)
    para(d, (M + 18, y + 44),
         "줄기 안 자석 + 보드 위 홀 센서로 눌린 깊이를 읽습니다(Wooting Lekker). 키마다 작동점 0.1~4.0mm 조절, Rapid Trigger 최소 0.1mm, 내구 1억 회, 토탈 4.0mm. 핫스왑은 다른 Lekker 스위치끼리만 됩니다.",
         16, (66, 44, 94), R - M - 36, 1.36)
    y += 154

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "내구 1억 회를 입력량으로 바꾸면", 18, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "하루 10,000타 × 365일 = 365만 타/년 → 1억 회 27.4년, 5,000만 회 13.7년. 하루 20,000타면 1억 회 13.7년, 5,000만 회 6.8년입니다(픽얼리 계산, 스위치 1개 기준·실험실 값).",
         16, (34, 78, 70), R - M - 36, 1.36)

    brand(d, H, "Wooting · Razer · Keychron 공식")
    out = os.path.join(IMG, "kbd-fig-polling.png")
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
        bx, by = 1010, 150
        # phone/battery block
        d.rounded_rectangle([bx, by, bx + 470, by + 500], radius=36, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        d.rounded_rectangle([bx + 60, by + 70, bx + 410, by + 390], radius=24, fill=(16, 18, 22), outline=(120, 126, 136), width=4)
        # 80% fill
        d.rounded_rectangle([bx + 76, by + 178, bx + 394, by + 374], radius=14, fill=(31, 95, 85))
        d.rounded_rectangle([bx + 76, by + 86, bx + 394, by + 166], radius=14, fill=(22, 26, 32))
        d.text((bx + 235, by + 244), "80%", font=f(86, True), fill=(240, 250, 246), anchor="mm")
        d.text((bx + 235, by + 120), "충전 한도 80%", font=f(30, True), fill=(206, 200, 190), anchor="mm")
        d.text((bx + 235, by + 430), "1,000 cycles", font=f(34, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 235, by + 474), "iPhone 15 이후 · 80% 용량", font=f(22), fill=(206, 200, 190), anchor="ma")
    elif kind == "keyboard":
        bx, by = 1000, 140
        d.rounded_rectangle([bx, by, bx + 500, by + 520], radius=24, fill=(28, 31, 37), outline=(96, 102, 112), width=4)
        keys = [("적", (196, 52, 38)), ("갈", (122, 80, 40)),
                ("청", (40, 72, 112)), ("흑", (58, 60, 68))]
        for i, (lab, col) in enumerate(keys):
            kx = bx + 40 + (i % 2) * 220
            ky = by + 46 + (i // 2) * 200
            d.rounded_rectangle([kx, ky, kx + 190, ky + 170], radius=18, fill=col, outline=(210, 214, 222), width=3)
            d.text((kx + 95, ky + 82), lab, font=f(70, True), fill=(250, 248, 244), anchor="mm")
        d.text((bx + 250, by + 452), "45 / 55 / 60 cN · 2.0mm", font=f(30, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 250, by + 496), "체리 MX2A 공식 스펙", font=f(22), fill=(206, 200, 190), anchor="ma")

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

    bat_cycle()
    bat_voltage()
    bat_dod()
    bat_temp()

    kbd_switches()
    kbd_travel()
    kbd_hotswap()
    kbd_polling()

    thumb("thumb-battery-80.png", "BATTERY · CHARGE GUIDE", "100% 충전이 나쁠까,", "80% 제한일까",
          ["iPhone 15 1,000사이클 · 14↓ 500", "4.06V 600~1,000회", "35℃는 넘기지 말 것"],
          "스마트폰·노트북 배터리 수명 — 80% 충전과 500·1,000 사이클", accent=GREEN, kind="battery")
    thumb("thumb-kb-switch.png", "KEYBOARD · SWITCH GUIDE", "적축 45cN·갈축 55cN·", "청축 60cN의 차이",
          ["은축 1.2mm · 최대 40% 빠름", "핫스왑 3핀 vs 5핀", "1,000Hz 1ms · 8,000Hz 0.125ms"],
          "기계식 키보드 스위치 고르는 법 — 적축·갈축·청축·은축과 핫스왑", accent=BLUE, kind="keyboard")

    og_card("og-battery-80.png", "구매 가이드 · 배터리", "100% 충전이 나쁠까,", "80% 제한일까",
            "제휴 링크 없는 정보성 가이드 · 2026-12-21 기준",
            ["iPhone 15+ 1,000회", "4.06V 600~1,000회", "16~22℃ · 50% 보관"], accent=GREEN)
    og_card("og-kb-switch.png", "구매 가이드 · 키보드", "적축 45cN·갈축 55cN·", "청축 60cN의 차이",
            "제휴 링크 없는 정보성 가이드 · 2026-12-21 기준",
            ["은축 1.2mm", "핫스왑 3핀·5핀", "8,000Hz = 0.125ms"], accent=BLUE)
