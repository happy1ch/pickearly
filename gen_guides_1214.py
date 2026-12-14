#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-14)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 로봇청소기 센서 5종 — LDS·dToF·자이로·vSLAM·회피/안전 센서
  ② 무선 카플레이·안드로이드오토 동글 끊김·지연

도해는 모바일에서도 읽히도록 캔버스를 840px로 좁게 잡고 글자를 크게 쓴다.
"""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (196, 52, 38)
SUB = (116, 118, 124)
LINE = (204, 198, 186)
CARD = (255, 255, 255)
GREEN = (31, 95, 85)
GREEN_BG = (232, 242, 239)
WARM_BG = (247, 233, 226)
BLUE = (40, 72, 112)
BLUE_BG = (232, 237, 244)
GREY_BG = (238, 236, 232)
DARK_BG = (46, 48, 54)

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
        para(d, (M, y + 6), sub, 21, SUB, R - M, 1.36)
        y += 6 + int(21 * 1.36) * len(wrap(d, sub, 21, R - M))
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
def sensor_role():
    H = 1080
    img, d, y = canvas(
        H, "로봇청소기 센서 · 세 가지 역할",
        "센서는 세 가지 일을",
        "나눠 맡습니다",
        "라이다가 있다고 전선까지 피하는 것은 아닙니다. 지도·회피·안전은 다른 센서의 몫입니다",
    )

    rows = [
        ("주행 · 지도", ["LDS", "dToF", "자이로", "vSLAM"],
         "벽과 가구까지의 거리를 재 지도를 그리고 내 위치를 잡습니다.",
         "바닥의 얇은 물체, 유리문 너머, 거울 뒤편은 보지 못합니다.", BLUE, BLUE_BG),
        ("장애물 회피", ["구조광", "3D ToF", "RGB 카메라"],
         "앞쪽 물체의 깊이와 종류를 읽어 우회 폭을 정합니다.",
         "얇은 전선, 투명·반사·검은 물체는 인식이 떨어집니다.", ACCENT, WARM_BG),
        ("안전", ["낙하", "범퍼", "초음파"],
         "계단·단차를 감지하고, 충돌을 완충하며, 투명 장애물을 보완합니다.",
         "검은 바닥은 빛을 흡수해 '낭떠러지'로 오인합니다.", GREEN, GREEN_BG),
    ]
    for i, (title, chips, do, cannot, col, bg) in enumerate(rows):
        bh = 214
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=bg)
        badge(d, (M + 20, y + 20), i + 1, col)
        text(d, (M + 72, y + 18), title, 25, INK, R - 24, bold=True, tag=title)
        cx = M + 72
        for c in chips:
            cw = chip(d, (cx, y + 56), c, col, (255, 255, 255))
            cx += cw + 8
        text(d, (M + 22, y + 106), "하는 일", 16, SUB, M + 120)
        para(d, (M + 92, y + 104), do, 19, (48, 50, 56), R - M - 116, 1.3, tag=title + "do")
        text(d, (M + 22, y + 156), "못 하는 일", 16, SUB, M + 120)
        para(d, (M + 108, y + 154), cannot, 19, col, R - M - 132, 1.3, tag=title + "no")
        y += bh + 16

    brand(d, H, "LG전자 · 로보락 · 에코백스 공식 안내")
    out = os.path.join(IMG, "sensor-fig-role.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 2
def sensor_lidar():
    H = 1060
    img, d, y = canvas(
        H, "주행 센서 · LDS와 dToF",
        "자리를 읽는 방식,",
        "시간을 읽는 방식",
        "둘 다 레이저를 쓰지만 거리를 푸는 단서가 다릅니다. 유리·거울의 약점은 같습니다",
    )

    pw = (R - M - 20) // 2
    ph = 360
    # 왼쪽: 삼각측량
    x0 = M
    d.rounded_rectangle([x0, y, x0 + pw, y + ph], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (x0 + 20, y + 16), "LDS · 삼각측량", 23, BLUE, x0 + pw - 16, bold=True)
    base = y + 190
    ex, rx = x0 + 54, x0 + 136
    tx, ty = x0 + 250, y + 66
    d.line([(ex, base), (rx, base)], fill=SUB, width=2)
    d.line([(ex, base), (tx, ty)], fill=ACCENT, width=3)
    d.line([(tx, ty), (rx, base)], fill=BLUE, width=3)
    d.ellipse([ex - 7, base - 7, ex + 7, base + 7], fill=ACCENT)
    d.ellipse([rx - 7, base - 7, rx + 7, base + 7], fill=BLUE)
    d.rectangle([tx - 6, ty - 6, tx + 6, ty + 6], fill=INK)
    text(d, (ex - 20, base + 10), "발광", 15, ACCENT)
    text(d, (rx - 16, base + 10), "수광", 15, BLUE)
    text(d, (tx - 26, ty - 34), "물체", 15, INK, bold=True)
    text(d, (x0 + 146, base - 44), "삼각형", 15, SUB)
    for i, s in enumerate([
        "수광부에 빛이 맺힌 자리로 거리 계산",
        "가까운 곳은 촘촘, 먼 곳은 정밀도 저하",
        "회전부가 위로 솟아 본체가 높아짐",
    ]):
        para(d, (x0 + 20, y + 246 + i * 31), "· " + s, 17, (62, 64, 70), pw - 40, 1.28, tag="lds")

    # 오른쪽: dToF
    x1 = M + pw + 20
    d.rounded_rectangle([x1, y, x1 + pw, y + ph], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (x1 + 20, y + 16), "dToF · 비행시간", 23, GREEN, x1 + pw - 16, bold=True)
    d.rounded_rectangle([x1 + 40, y + 100, x1 + 116, y + 190], radius=10, fill=GREY_BG, outline=SUB, width=2)
    text(d, (x1 + 52, y + 132), "센서", 17, INK, bold=True)
    wx = x1 + 268
    d.line([(wx, y + 60), (wx, y + 206)], fill=SUB, width=3)
    text(d, (wx + 8, y + 210), "벽", 15, SUB)
    ay = y + 112
    d.line([(x1 + 120, ay), (wx - 6, ay)], fill=ACCENT, width=3)
    d.line([(wx - 6, ay + 40), (x1 + 120, ay + 40)], fill=GREEN, width=3)
    d.polygon([(wx - 6, ay), (wx - 22, ay - 8), (wx - 22, ay + 8)], fill=ACCENT)
    d.polygon([(x1 + 120, ay + 40), (x1 + 136, ay + 32), (x1 + 136, ay + 48)], fill=GREEN)
    text(d, (x1 + 130, ay - 26), "t 왕복", 16, ACCENT, bold=True)
    for i, s in enumerate([
        "빛이 오간 시간으로 거리 계산",
        "먼 곳까지 오차가 고르게 유지",
        "회전부 없이 매립, 본체를 낮출 수 있음",
    ]):
        para(d, (x1 + 20, y + 246 + i * 31), "· " + s, 17, (62, 64, 70), pw - 40, 1.28, tag="dtof")

    # 비교 표
    ty0 = y + ph + 26
    rows = [
        ("재는 단서", "수광부에 맺힌 자리", "빛이 오간 시간"),
        ("먼 거리", "정밀도가 떨어짐", "비교적 고르게 유지"),
        ("본체 높이", "돌출로 높아지는 편", "매립 가능, 낮게 설계"),
        ("가격", "저렴·보급형", "비싸·상위 모델"),
        ("유리·거울", "취약", "취약 (같은 한계)"),
    ]
    d.rounded_rectangle([M, ty0, R, ty0 + 40 + len(rows) * 40], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 20, ty0 + 11), "비교", 18, SUB, M + 140, bold=True)
    text(d, (M + 250, ty0 + 11), "LDS", 18, BLUE, M + 420, bold=True)
    text(d, (M + 460, ty0 + 11), "dToF", 18, GREEN, R - 20, bold=True)
    d.line([(M + 16, ty0 + 42), (R - 16, ty0 + 42)], fill=LINE, width=1)
    ry = ty0 + 52
    for i, (k, a, b) in enumerate(rows):
        text(d, (M + 20, ry), k, 17, SUB, M + 240)
        text(d, (M + 250, ry), a, 17, (58, 60, 66), M + 450, tag=k + "a")
        text(d, (M + 460, ry), b, 17, (58, 60, 66) if i != 4 else ACCENT, R - 20, tag=k + "b")
        ry += 40

    note_y = ty0 + 40 + len(rows) * 40 + 16
    d.rounded_rectangle([M, note_y, R, note_y + 84], radius=12, fill=WARM_BG)
    para(d, (M + 20, note_y + 18),
         "dToF로 바꿔도 유리와 거울 문제는 사라지지 않습니다. 레이저가 통과하고 반사하는 성질은 그대로입니다.",
         18, (120, 56, 32), R - M - 40, 1.34, tag="note")

    brand(d, H, "SLAMTEC · 로보락 · LG전자")
    out = os.path.join(IMG, "sensor-fig-lidar.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 3
def sensor_blind():
    H = 1360
    img, d, y = canvas(
        H, "센서가 못 보는 것 · 제조사 안내",
        "거울·유리·검은 바닥에서",
        "로봇이 멈추는 이유",
        "고장이 아니라 센서의 원리입니다. 집에서 미리 막아 둘 수 있는 네 가지",
    )

    rows = [
        ("거울", "정반사로 지도에 없던 방이 생기고, 거울을 문으로 오인해 충돌", "거울 하단 15cm 가리기 · 가상벽", ACCENT),
        ("유리문", "레이저가 통과해 '벽 없는 길'로 지도에 남음", "매핑 중 임시로 가리기 · 금지구역", BLUE),
        ("검은 카펫", "적외선 낙하 센서가 빛을 흡수해 낭떠러지로 오인", "금지구역 · 경계 스트립 (센서 끄기 불가)", GREEN),
        ("검은 타일", "같은 원리로 청소를 거부하거나 가장자리에서 멈춤", "금지구역으로 분리", GREEN),
        ("얇은 전선", "구조광·ToF가 폭 5cm·높이 3cm 미만을 놓침", "청소 전 정리 · 가상벽", SUB),
        ("투명 물체", "빛이 통과해 거리 측정이 빗나감", "바닥에 두지 않기", SUB),
    ]
    for i, (head, why, fix, col) in enumerate(rows):
        bh = 142
        d.rounded_rectangle([M, y, R, y + bh], radius=13, fill=CARD, outline=LINE, width=2)
        d.rectangle([M, y, M + 7, y + bh], fill=col)
        text(d, (M + 24, y + 14), head, 23, INK, M + 190, bold=True, tag=head)
        para(d, (M + 24, y + 50), why, 18, (66, 68, 74), R - M - 48, 1.3, tag=head + "w")
        text(d, (M + 24, y + 104), "→ " + fix, 17, col, R - 22, bold=True, tag=head + "f")
        y += bh + 10

    by = y + 4
    d.rounded_rectangle([M, by, R, by + 96], radius=12, fill=WARM_BG)
    para(d, (M + 20, by + 18),
         "낙하 센서를 테이프로 가리는 방법은 쓰지 마십시오. 계단이 있는 집에서는 추락으로 이어집니다.",
         18, (120, 56, 32), R - M - 40, 1.34, tag="warn")

    brand(d, H, "로보락 · 샤오미 · 티피링크 · 에코백스")
    out = os.path.join(IMG, "sensor-fig-blind.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 4
def sensor_threshold():
    H = 1270
    img, d, y = canvas(
        H, "문턱 등반 · 제조사 최대값",
        "20mm가 기준선,",
        "숫자의 조건을 읽어야 합니다",
        "단일 문턱과 이중 문턱은 다른 숫자입니다. 45mm·24mm도 시험 조건 위의 최대값입니다",
    )

    base_y = y + 380
    bars = [
        ("LG R5·로니", "20mm", 20, 150, (150, 152, 158)),
        ("에코백스 X11", "24mm", 24, 180, BLUE),
        ("삼성 스팀 울트라", "45mm", 45, 300, ACCENT),
    ]
    bw, gap = 190, 46
    x0 = M + 20
    for i, (name, val, mm, bh, col) in enumerate(bars):
        bx = x0 + i * (bw + gap)
        d.rounded_rectangle([bx, base_y - bh, bx + bw, base_y], radius=8, fill=col)
        d.text((bx + bw / 2, base_y - bh - 52), val, font=f(30, True), fill=INK, anchor="ma")
        d.text((bx + bw / 2, base_y + 14), name, font=f(18, True), fill=(58, 60, 66), anchor="ma")
    d.line([(x0 - 8, base_y), (x0 + 3 * (bw + gap) - gap + 8, base_y)], fill=SUB, width=2)

    ly = base_y + 58
    d.rounded_rectangle([M, ly, R, ly + 140], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 20, ly + 14), "이중 문턱은 따로 봅니다", 20, INK, R - 20, bold=True)
    para(d, (M + 20, ly + 50),
         "로보락 Saros Z70은 이중 40mm, S10 MaxV Ultra Steam은 이중 88mm입니다. 88mm는 첫 턱 4.5cm 이하·간격 12~14cm·둘째 턱 4.3cm 이하라는 시험 조건이 붙은 값입니다.",
         17, (66, 68, 74), R - M - 40, 1.32, tag="double")

    ry = ly + 162
    d.rounded_rectangle([M, ry, R, ry + 300], radius=12, fill=GREEN_BG)
    text(d, (M + 20, ry + 14), "경사로 길이 = 턱 높이 ÷ tan(각도)", 20, GREEN, R - 20, bold=True)
    head = ["턱 높이", "10°", "15°", "20°"]
    xs = [M + 24, M + 230, M + 390, M + 550]
    for x, htxt in zip(xs, head):
        text(d, (x, ry + 54), htxt, 16, SUB, R - 20, bold=True)
    calc = [("20mm", "113mm", "75mm", "55mm"),
            ("30mm", "170mm", "112mm", "82mm"),
            ("45mm", "255mm", "168mm", "124mm")]
    cy = ry + 86
    for row in calc:
        for x, cell in zip(xs, row):
            text(d, (x, cy), cell, 18, (34, 78, 70), R - 20, bold=(x == xs[0]))
        cy += 40
    para(d, (M + 20, cy + 6),
         "각도가 급하면 바퀴가 헛돕니다. 문 앞 여유가 10cm도 안 되면 경사로보다 그 방을 따로 돌리는 편이 낫습니다.",
         16, (51, 95, 85), R - M - 40, 1.3, tag="ramp")

    brand(d, H, "LG전자 FAQ · 제조사 공식 페이지")
    out = os.path.join(IMG, "sensor-fig-threshold.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 1
def carplay_flow():
    H = 1150
    img, d, y = canvas(
        H, "무선 카플레이 · 연결 구조",
        "블루투스가 문을 열고,",
        "와이파이가 화면을 나릅니다",
        "Apple WWDC17: 블루투스는 검색·재연결, 와이파이는 영상·음성·iAP2 전부",
    )

    # 폰 ↔ 차 다이어그램
    py, phh = y, 210
    d.rounded_rectangle([M, py, M + 190, py + phh], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 52, py + 24), "아이폰", 22, INK, bold=True)
    text(d, (M + 40, py + 60), "안드로이드 폰", 17, SUB)
    d.rounded_rectangle([M + 46, py + 108, M + 144, py + 190], radius=10, fill=GREY_BG)
    d.rounded_rectangle([M + 60, py + 120, M + 130, py + 176], radius=4, fill=(255, 255, 255))

    cx0, cx1 = M + 210, R - 210
    by1, by2 = py + 74, py + 140
    # BT 점선
    for x in range(cx0, cx1, 16):
        d.line([(x, by1), (x + 8, by1)], fill=BLUE, width=3)
    d.polygon([(cx1 - 2, by1), (cx1 - 18, by1 - 8), (cx1 - 18, by1 + 8)], fill=BLUE)
    text(d, (cx0, by1 - 32), "블루투스 · 페어링과 재연결", 16, BLUE, bold=True)
    # Wi-Fi 실선
    d.line([(cx0, by2), (cx1, by2)], fill=ACCENT, width=4)
    d.polygon([(cx1 - 2, by2), (cx1 - 18, by2 - 8), (cx1 - 18, by2 + 8)], fill=ACCENT)
    text(d, (cx0, by2 + 14), "와이파이 5GHz · 영상·음성·제어", 16, ACCENT, bold=True)

    d.rounded_rectangle([R - 190, py, R, py + phh], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (R - 160, py + 24), "차 헤드유닛", 22, INK, bold=True)
    text(d, (R - 168, py + 60), "(동글은 유선처럼 보임)", 15, SUB)
    d.rounded_rectangle([R - 156, py + 108, R - 34, py + 190], radius=8, fill=DARK_BG)
    d.rectangle([R - 144, py + 120, R - 46, py + 176], fill=(74, 78, 88))

    steps = [
        ("블루투스 페어링", "폰과 차가 서로를 찾습니다. 이때는 데이터가 거의 오가지 않습니다.", BLUE, BLUE_BG),
        ("접속 정보 전달", "차가 와이파이 이름과 암호를 폰에 넘깁니다.", INK, GREY_BG),
        ("와이파이 세션", "화면·소리·제어가 전부 이 링크로 갑니다. 통화 음성도 여기로.", ACCENT, WARM_BG),
    ]
    sy = py + phh + 28
    for i, (head, body, col, bg) in enumerate(steps):
        bh = 132
        d.rounded_rectangle([M, sy, R, sy + bh], radius=13, fill=bg)
        badge(d, (M + 20, sy + 20), i + 1, col)
        text(d, (M + 72, sy + 20), head, 23, INK, R - 20, bold=True, tag=head)
        para(d, (M + 24, sy + 64), body, 18, (66, 68, 74), R - M - 48, 1.3, tag=head + "b")
        sy += bh + 12

    wy = sy + 2
    d.rounded_rectangle([M, wy, R, wy + 116], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 20, wy + 14), "2.4GHz를 쓰는 설계라면", 19, ACCENT, R - 20, bold=True)
    para(d, (M + 20, wy + 48),
         "Apple은 세션 중 블루투스를 완전히 끄라고 안내합니다. 같은 대역을 쓰면 간섭이 생기기 때문입니다. 요즘 동글은 5GHz가 기본입니다.",
         17, (66, 68, 74), R - M - 40, 1.32, tag="24")

    brand(d, H, "Apple WWDC17 · Google Android Auto")
    out = os.path.join(IMG, "carplay-fig-flow.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 2
def carplay_symptoms():
    H = 1310
    img, d, y = canvas(
        H, "증상별 원인 지도",
        "같은 끊김이",
        "아닙니다",
        "증상을 먼저 나누면 점검할 곳이 절반으로 줄어듭니다",
    )

    rows = [
        ("시동 후 화면이 안 뜸", "차량 부팅 타이밍 · 폰 자동 연결", "Startup Delay · 10초 뒤 재연결", ACCENT),
        ("주행 중 끊기고 재연결", "USB 접촉·전원 부족 · 발열", "동봉 케이블 · 데이터 포트 · 개방 공간", BLUE),
        ("음악·알림 소리만 늦음", "오디오 버퍼(Media Delay)", "1000ms → 300~500ms", GREEN),
        ("터치가 밀리거나 몰림", "블루투스 링크 · 폰 부하", "백그라운드 정리 · 재페어링", SUB),
        ("통화에서 에코", "차 순정 블루투스 동시 연결", "순정 BT 페어링 삭제", ACCENT),
        ("1시간 넘으면 끊김", "발열", "밀폐 수납함에서 꺼내기", BLUE),
    ]
    for head, cause, fix, col in rows:
        bh = 136
        d.rounded_rectangle([M, y, R, y + bh], radius=13, fill=CARD, outline=LINE, width=2)
        d.rectangle([M, y, M + 7, y + bh], fill=col)
        text(d, (M + 24, y + 12), head, 22, INK, R - 20, bold=True, tag=head)
        text(d, (M + 24, y + 50), "원인 · " + cause, 17, SUB, R - 20, tag=head + "c")
        text(d, (M + 24, y + 90), "→ " + fix, 17, col, R - 20, bold=True, tag=head + "f")
        y += bh + 10

    by = y + 6
    d.rounded_rectangle([M, by, R, by + 84], radius=12, fill=WARM_BG)
    para(d, (M + 20, by + 18),
         "유선 카플레이가 먼저 되는지 확인하십시오. 유선이 안 되면 동글 문제가 아닙니다.",
         18, (120, 56, 32), R - M - 40, 1.3, tag="first")

    brand(d, H, "카링킷 공식 FAQ · FLIXIVI 설명서")
    out = os.path.join(IMG, "carplay-fig-symptoms.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 3
def carplay_channel():
    H = 1080
    img, d, y = canvas(
        H, "5GHz 채널 · 동글이 만드는 자기 네트워크",
        "채널을 바꾸는 것이",
        "가장 빠른 처방입니다",
        "자동 선택이 붐비는 채널을 잡는 경우가 있습니다. 149부터 하나씩",
    )

    # 스펙트럼 바
    gy = y + 70
    d.rounded_rectangle([M, gy, R, gy + 88], radius=10, fill=GREY_BG)
    u1a, u1b = M + 20, M + 250
    u3a, u3b = M + 420, R - 20
    d.rounded_rectangle([u1a, gy + 14, u1b, gy + 74], radius=8, fill=BLUE)
    d.rounded_rectangle([u3a, gy + 14, u3b, gy + 74], radius=8, fill=GREEN)
    text(d, (u1a + 18, gy + 30), "UNII-1", 19, (255, 255, 255), bold=True)
    text(d, (u1a + 18, gy + 54), "36 · 40 · 44 · 48", 15, (226, 232, 240))
    text(d, (u3a + 18, gy + 30), "UNII-3 · 5.8GHz", 19, (255, 255, 255), bold=True)
    text(d, (u3a + 18, gy + 54), "149 · 153 · 157 · 161", 15, (226, 240, 236))
    text(d, (M, gy + 100), "5.180GHz", 14, SUB)
    d.text((R, gy + 100), "5.805GHz", font=f(14), fill=SUB, anchor="ra")
    # 149 강조
    hx = u3a + 12
    d.rounded_rectangle([hx - 6, gy - 34, hx + 86, gy + 2], radius=6, fill=ACCENT)
    text(d, (hx + 2, gy - 30), "먼저 149", 16, (255, 255, 255), bold=True)

    # 설정 주소
    ay = gy + 140
    d.rounded_rectangle([M, ay, R, ay + 196], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 20, ay + 14), "설정 화면 주소는 제품마다 다릅니다", 20, INK, R - 20, bold=True)
    rows = [
        ("FLIXIVI", "192.168.1.101", "채널 · Online Update"),
        ("카링킷 3.0·4.0·5.0", "192.168.50.2", "Media Delay · Wi-Fi band"),
        ("카링킷 미니", "192.168.50.100", "Audio Delay · Hotspot Band"),
    ]
    ry = ay + 56
    for name, addr, items in rows:
        text(d, (M + 20, ry), name, 18, SUB, M + 210)
        text(d, (M + 216, ry), addr, 19, INK, M + 400, bold=True)
        text(d, (M + 410, ry), items, 17, (66, 68, 74), R - 20, tag=name)
        ry += 44

    # 간섭원
    iy = ay + 218
    d.rounded_rectangle([M, iy, R, iy + 176], radius=12, fill=WARM_BG)
    text(d, (M + 20, iy + 14), "차 안의 간섭원", 20, ACCENT, R - 20, bold=True)
    items = ["차량 자체 와이파이 핫스폿", "와이파이 블랙박스", "동승자 폰 핫스폿", "옆 차의 동글·건물 공유기"]
    for i, s in enumerate(items):
        text(d, (M + 24 + (i % 2) * 350, iy + 58 + (i // 2) * 46), "· " + s, 18, (110, 58, 36), M + 350 * (i % 2) + 330)

    by = iy + 198
    d.rounded_rectangle([M, by, R, by + 92], radius=12, fill=GREY_BG)
    para(d, (M + 20, by + 20),
         "2.4GHz만 지원하는 동글은 블루투스와 같은 대역을 써 구조적으로 불리합니다. 5GHz 표기를 확인하십시오.",
         17, (66, 68, 74), R - M - 40, 1.32, tag="24")

    brand(d, H, "FLIXIVI 매뉴얼 · 카링킷 공식 안내")
    out = os.path.join(IMG, "carplay-fig-channel.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 4
def carplay_delay():
    H = 1240
    img, d, y = canvas(
        H, "오디오 지연 · 버퍼가 만드는 값",
        "소리가 늦는 것은",
        "버퍼 때문입니다",
        "카링킷 계열 기본 Media Delay는 1000ms, 조정 범위는 300~2000ms",
    )

    base_y = y + 380
    bars = [
        ("기본 1000ms", "2초 초과", 300, (150, 152, 158)),
        ("300ms로 조정", "약 1.5초", 220, GREEN),
    ]
    bw, gap = 240, 80
    x0 = M + 70
    for i, (name, val, bh, col) in enumerate(bars):
        bx = x0 + i * (bw + gap)
        d.rounded_rectangle([bx, base_y - bh, bx + bw, base_y], radius=8, fill=col)
        d.text((bx + bw / 2, base_y - bh - 50), val, font=f(28, True), fill=INK, anchor="ma")
        d.text((bx + bw / 2, base_y + 16), name, font=f(18, True), fill=(58, 60, 66), anchor="ma")
    d.line([(x0 - 20, base_y), (x0 + 2 * (bw + gap) - gap + 20, base_y)], fill=SUB, width=2)

    # 통화 RTT
    ry = base_y + 62
    d.rounded_rectangle([M, ry, R, ry + 250], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 20, ry + 14), "통화 왕복 지연(RTT) 측정", 20, INK, R - 20, bold=True)
    rtt = [("카플레이 없이", "약 300ms", 60, (150, 152, 158)),
           ("유선 카플레이", "약 600ms", 120, BLUE),
           ("동글 경유", "약 800ms", 160, ACCENT)]
    bx0 = M + 190
    for i, (name, val, wid, col) in enumerate(rtt):
        by = ry + 58 + i * 52
        text(d, (M + 20, by), name, 17, SUB, M + 186)
        d.rounded_rectangle([bx0, by, bx0 + wid * 1.6, by + 26], radius=5, fill=col)
        text(d, (bx0 + wid * 1.6 + 12, by - 1), val, 17, (48, 50, 56), R - 20, bold=True)
    para(d, (M + 20, ry + 202), "카링킷 5.0 실사용 리뷰의 측정값. 턴바이턴 안내 음성은 제때 도착했습니다.",
         15, SUB, R - M - 40, 1.2, tag="rtt")

    ny = ry + 272
    d.rounded_rectangle([M, ny, R, ny + 190], radius=12, fill=GREEN_BG)
    text(d, (M + 20, ny + 14), "조정 원칙", 20, GREEN, R - 20, bold=True)
    rules = [
        "소리가 끊기면 딜레이를 올립니다 (버퍼를 키움).",
        "입모양·앨범 표지와 어긋나면 내립니다.",
        "한 번에 100~200ms씩, 한 항목만 바꿉니다.",
    ]
    for i, s in enumerate(rules):
        text(d, (M + 24, ny + 54 + i * 38), "· " + s, 17, (34, 78, 70), R - 20, tag=s[:8])

    brand(d, H, "카링킷 공식 FAQ · 실사용 리뷰")
    out = os.path.join(IMG, "carplay-fig-delay.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 썸네일
def thumb(name, kicker, l1, l2, chips, note, accent=ACCENT, kind="none"):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=accent)

    text(d, (72, 78), kicker, 28, accent, bold=True)
    text(d, (70, 150), l1, 80, PAPER, w - 90, bold=True)
    text(d, (70, 250), l2, 80, PAPER, w - 90, bold=True)
    text(d, (72, 378), note, 28, SUB, w - 90)

    cy = 470
    for c in chips:
        wd = tw(d, c, 26)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 58], radius=29, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(26), fill=(228, 224, 216))
        cy += 74

    if kind == "sensor":
        # 위에서 본 방: 라이다 링 + 거울 + 문턱
        cx, cyy = 1120, 390
        for r in (70, 120, 170):
            d.ellipse([cx - r, cyy - r, cx + r, cyy + r], outline=(255, 255, 255, 40), width=2)
        d.ellipse([cx - 16, cyy - 16, cx + 16, cyy + 16], fill=accent)
        d.rectangle([cx + 210, cyy - 120, cx + 280, cyy + 90], fill=(168, 176, 190))
        d.rectangle([cx + 210, cyy + 50, cx + 280, cyy + 90], fill=(232, 226, 214))
        d.text((cx + 208, cyy - 158), "거울", font=f(24), fill=(206, 200, 190))
        d.rectangle([cx - 230, cyy + 240, cx + 180, cyy + 262], fill=(120, 122, 128))
        d.text((cx - 230, cyy + 276), "문턱 20mm", font=f(24), fill=(206, 200, 190))
    elif kind == "carplay":
        # 폰과 차 사이 BT/Wi-Fi
        px, py = 980, 300
        d.rounded_rectangle([px, py, px + 110, py + 200], radius=16, fill=(48, 50, 56), outline=(120, 122, 128), width=2)
        d.rounded_rectangle([px + 12, py + 20, px + 98, py + 172], radius=6, fill=(70, 74, 84))
        hx0, hy0 = 1180, 330
        d.rounded_rectangle([hx0, hy0, hx0 + 320, hy0 + 190], radius=14, fill=(48, 50, 56), outline=(120, 122, 128), width=2)
        d.rectangle([hx0 + 22, hy0 + 24, hx0 + 298, hy0 + 166], fill=(70, 74, 84))
        d.text((hx0 + 72, hy0 + 78), "CARPLAY", font=f(28, True), fill=(206, 200, 190))
        for x in range(px + 118, hx0 - 8, 18):
            d.line([(x, py + 56), (x + 9, py + 56)], fill=(96, 132, 176), width=3)
        d.line([(px + 118, py + 120), (hx0 - 8, py + 120)], fill=accent, width=4)
        d.text((px, py + 232), "BT · Wi-Fi 5GHz", font=f(24), fill=(206, 200, 190))
        d.rectangle([px, py + 292, px + 520, py + 304], fill=(70, 72, 78))
        d.text((px, py + 318), "끊김 → 149 채널 · USB 전원", font=f(23), fill=(206, 200, 190))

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
    text(d, (62, 110), l1, 52, PAPER, w - 100, bold=True)
    text(d, (62, 178), l2, 52, PAPER, w - 100, bold=True)
    text(d, (64, 278), note, 22, SUB, w - 100)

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

    sensor_role()
    sensor_lidar()
    sensor_blind()
    sensor_threshold()
    carplay_flow()
    carplay_symptoms()
    carplay_channel()
    carplay_delay()

    thumb("thumb-robot-sensor.png", "ROBOT VACUUM · SENSORS", "센서는 무엇을", "못 보는가",
          ["라이다 vs dToF", "거울 하단 15cm", "문턱 20mm의 조건"],
          "로봇청소기 센서 5종 — 거울·검은 바닥·문턱", kind="sensor")
    thumb("thumb-carplay-dongle.png", "CARPLAY · TROUBLESHOOTING", "끊김은 다섯 가지,", "지연은 버퍼",
          ["USB 0.12~0.21A", "5GHz 채널 149", "Media Delay 1000ms"],
          "무선 카플레이·안드로이드오토 동글 끊김과 지연", accent=GREEN, kind="carplay")

    og_card("og-robot-sensor.png", "구매 가이드 · 로봇청소기", "센서 5종과", "못 보는 것",
            "제휴 링크 없는 정보성 가이드 · 2026-12-14 기준",
            ["라이다·dToF", "거울·검은 카펫", "문턱 20mm"])
    og_card("og-carplay-dongle.png", "구매 가이드 · 카플레이", "동글 끊김과", "오디오 지연",
            "제휴 링크 없는 정보성 가이드 · 2026-12-14 기준",
            ["5GHz 채널", "USB 전원", "버퍼 300~2000ms"], accent=GREEN)
