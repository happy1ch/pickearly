#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-15)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 보조배터리·리튬배터리 기내 반입 (2026-04-20 ICAO 기준)
  ② 공기청정기 표준사용면적·CADR·필터·전기요금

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
def pb_tiers():
    H = 1130
    img, d, y = canvas(
        H, "보조배터리 · 기내 반입 3단계",
        "용량은 세 갈래,",
        "개수는 2개가 상한",
        "2026년 4월 20일부터 국제기준이 바뀌었습니다. 용량과 개수를 따로 확인해야 합니다.",
    )
    rows = [
        ("100Wh 이하", "2개", "27,000mAh 이하 (3.7V 환산)",
         "승인 없이 반입. 단, 2개 한도 안에서 센다.",
         "2개를 모두 여기서 채우면 더는 넣을 수 없다.", GREEN, GREEN_BG),
        ("100Wh 초과 ~ 160Wh", "승인 + 2개", "27,000 ~ 43,000mAh",
         "항공사 승인 필요. 체크인 카운터에서 확인과 스티커.",
         "보조배터리와 교체용 배터리를 합쳐 2개까지.", ACCENT, WARM_BG),
        ("160Wh 초과", "반입 금지", "43,000mAh 초과",
         "캠핑용 대형, 차량 점프스타터가 여기 해당.",
         "위탁수하물로도 보낼 수 없다.", BLUE, BLUE_BG),
    ]
    for i, (t, cnt, cap, do, cannot, col, bg) in enumerate(rows):
        bh = 196
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=bg)
        badge(d, (M + 20, y + 20), i + 1, col)
        text(d, (M + 72, y + 18), t, 26, INK, R - 150, bold=True, tag=t)
        cw = tw(d, cnt, 19) + 30
        d.rounded_rectangle([R - cw - 22, y + 18, R - 22, y + 52], radius=17, fill=col)
        d.text((R - cw - 7, y + 25), cnt, font=f(19, True), fill=(255, 255, 255))
        text(d, (M + 72, y + 58), cap, 19, col, R - 40, bold=True)
        text(d, (M + 22, y + 100), "반입", 16, SUB, M + 110)
        para(d, (M + 82, y + 98), do, 19, (48, 50, 56), R - M - 106, 1.3, tag=t + "do")
        text(d, (M + 22, y + 150), "주의", 16, SUB, M + 110)
        para(d, (M + 82, y + 148), cannot, 19, col, R - M - 106, 1.3, tag=t + "no")
        y += bh + 16

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=GREY_BG)
    text(d, (M + 20, y + 14), "모든 보조배터리 공통", 19, INK, R - 40, bold=True)
    text(d, (M + 20, y + 48), "위탁수하물 금지 · 기내 선반 보관 금지 · 단자 절연(테이프·지퍼백·캡) 필수",
         17, (60, 62, 68), R - 20, tag="common")
    text(d, (M + 20, y + 76), "선반 대신 몸에 지니거나 좌석 앞주머니에 둡니다.",
         17, (60, 62, 68), R - 20, tag="common2")

    brand(d, H, "국토교통부 2026-04-08 · ICAO Doc 9284")
    out = os.path.join(IMG, "pb-fig-tiers.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 2
def pb_wh():
    H = 960
    img, d, y = canvas(
        H, "보조배터리 · Wh 계산",
        "mAh만 보고는",
        "공항에서 돌아섭니다",
        "항공사는 Wh로 판정합니다. 표시된 mAh와 공칭전압을 곱해 1,000으로 나눕니다.",
    )

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=DARK)
    text(d, (M + 24, y + 18), "Wh  =  mAh  ÷  1,000  ×  전압(V)", 32, (255, 255, 255), R - 20, bold=True)
    text(d, (M + 24, y + 62), "예: 20,000mAh × 3.7V ÷ 1,000 = 74Wh", 20, (206, 200, 190), R - 20)
    y += 120

    text(d, (M, y), "같은 mAh, 다른 Wh — 3.7V 기준", 22, INK, R, bold=True)
    y += 40
    rows = [
        ("10,000mAh", "37Wh", "어디에도 걸리지 않음", GREEN),
        ("20,000mAh", "74Wh", "2개까지, 승인 불필요", GREEN),
        ("27,000mAh", "100Wh", "경계값. 이하는 승인 불필요", GREEN),
        ("43,000mAh", "160Wh", "경계값. 초과는 반입 금지", ACCENT),
        ("50,000mAh", "185Wh", "반입 금지 (위탁도 불가)", BLUE),
    ]
    for i, (mah, wh, note, col) in enumerate(rows):
        bg = (255, 255, 255) if i % 2 == 0 else GREY_BG
        rh = 52
        d.rectangle([M, y, R, y + rh], fill=bg)
        text(d, (M + 18, y + 13), mah, 20, INK, M + 240, bold=True)
        text(d, (M + 250, y + 13), wh, 20, col, M + 360, bold=True)
        text(d, (M + 370, y + 15), note, 18, (60, 62, 68), R - 16)
        y += rh
    y += 22

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 14), "여기서 갈리는 두 가지", 21, ACCENT, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "① 5V를 곱하면 값이 커집니다. 20,000mAh에 5V를 넣으면 100Wh가 되어, 74Wh 제품이 경계값처럼 보입니다. "
         "제품에 Wh가 적혀 있으면 그 값을 먼저 믿으십시오.", 18, (74, 42, 34), R - M - 36, 1.35, tag="w1")
    para(d, (M + 20, y + 100),
         "② 전압·용량 표시가 없으면 운송이 거절될 수 있습니다. 항공사는 mAh와 V가 모두 보이는 제품만 받습니다.",
         18, (74, 42, 34), R - M - 36, 1.35, tag="w2")

    brand(d, H, "제주항공 반입 규정 · 국토교통부 안내")
    out = os.path.join(IMG, "pb-fig-wh.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 3
def pb_flow():
    H = 1100
    img, d, y = canvas(
        H, "보조배터리 · 공항 동선",
        "네 자리에서",
        "네 번 확인합니다",
        "집에서 계산하고, 체크인에서 승인받고, 보안검색에서 꺼내고, 기내에서 손 닿는 곳에 둡니다.",
    )
    steps = [
        ("집", "용량 확인", "Wh를 계산하고 2개 한도를 센다. 리콜·부풀음 여부도 확인."),
        ("체크인 카운터", "100Wh 초과 승인", "승인 대상이면 여기서 확인을 받고 스티커를 붙인다."),
        ("보안검색", "꺼내서 보여줌", "절연 처리한 상태로 가방에서 꺼내기 쉽게 둔다."),
        ("기내", "손 닿는 곳", "선반 금지. 좌석 앞주머니나 몸에 지닌다. 충전·사용 금지."),
    ]
    for i, (where, what, how) in enumerate(steps):
        bh = 140
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=(255, 255, 255), outline=LINE, width=1)
        badge(d, (M + 20, y + 22), i + 1, ACCENT)
        text(d, (M + 74, y + 18), where, 25, INK, M + 300, bold=True)
        text(d, (M + 74, y + 56), what, 20, ACCENT, R - 20, bold=True)
        para(d, (M + 74, y + 92), how, 18, (60, 62, 68), R - M - 100, 1.32, tag=where)
        if i < 3:
            d.line([(M + 38, y + bh + 2), (M + 38, y + bh + 14)], fill=LINE, width=3)
        y += bh + 12

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "순서를 뒤집으면 생기는 일", 20, GREEN, R - 40, bold=True)
    text(d, (M + 20, y + 48), "보안검색대에서 승인 없는 100Wh 초과 제품이 나오면, 그 자리에서 버리거나",
         18, (34, 78, 70), R - 20, tag="a")
    text(d, (M + 20, y + 72), "항공사에 인계해야 합니다. 집에서 계산하는 10분이 이 일을 막습니다.",
         18, (34, 78, 70), R - 20, tag="b")

    brand(d, H, "제주항공 · 대한항공 안내 기준")
    out = os.path.join(IMG, "pb-fig-flow.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 4
def pb_cabin():
    H = 1000
    img, d, y = canvas(
        H, "보조배터리 · 기내",
        "들고 탈 수는 있어도",
        "쓰지는 못합니다",
        "2026년 4월 20일부터 기내에서 보조배터리 충전과 사용이 모두 금지됩니다.",
    )

    # 두 패널
    ph = 250
    d.rounded_rectangle([M, y, M + 356, y + ph], radius=14, fill=WARM_BG)
    text(d, (M + 20, y + 16), "선반 보관", 22, ACCENT, bold=True)
    text(d, (M + 20, y + 52), "금지", 46, ACCENT, bold=True)
    para(d, (M + 20, y + 120), "발열을 늦게 발견해 초기 대응이 늦어집니다. 2025년 3월부터 금지되었습니다.",
         18, (74, 42, 34), 320, 1.35, tag="shelf")

    d.rounded_rectangle([M + 380, y, R, y + ph], radius=14, fill=GREEN_BG)
    text(d, (M + 400, y + 16), "손 닿는 곳", 22, GREEN, bold=True)
    text(d, (M + 400, y + 52), "허용", 46, GREEN, bold=True)
    para(d, (M + 400, y + 120), "몸에 지니거나 좌석 앞주머니, 앞좌석 아래. 이상 징후를 바로 알아채기 위해서입니다.",
         18, (34, 78, 70), 320, 1.35, tag="pocket")
    y += ph + 26

    text(d, (M, y), "기내에서 하지 말 것 · 해도 되는 것", 22, INK, R, bold=True)
    y += 42
    rows = [
        ("스마트폰을 보조배터리로 충전", "금지", ACCENT),
        ("좌석 USB·콘센트로 보조배터리 충전", "금지", ACCENT),
        ("보조배터리 소지 자체", "허용", GREEN),
        ("의료기기(POC 등) 사용·충전", "항공사 확인", BLUE),
    ]
    for label, verdict, col in rows:
        d.rectangle([M, y, R, y + 50], fill=(255, 255, 255) if col == GREEN else GREY_BG)
        text(d, (M + 18, y + 12), label, 19, INK, R - 200)
        vw = tw(d, verdict, 19, True) + 28
        d.rounded_rectangle([R - vw - 16, y + 9, R - 16, y + 41], radius=16, fill=col)
        d.text((R - vw - 2, y + 15), verdict, font=f(19, True), fill=(255, 255, 255))
        y += 50
    y += 20

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=BLUE_BG)
    text(d, (M + 20, y + 14), "항공사마다 시행일이 다릅니다", 19, BLUE, R - 40, bold=True)
    text(d, (M + 20, y + 46), "대한항공·아시아나·진에어·에어부산·에어서울 2026-01-26, 제주항공 2026-01-22부터.",
         17, (36, 46, 62), R - 20, tag="air1")
    text(d, (M + 20, y + 70), "국제선 환승·외국 항공사는 그 나라 규정을 따로 확인하십시오.",
         17, (36, 46, 62), R - 20, tag="air2")

    brand(d, H, "국토교통부 · 한진그룹 · 제주항공 공지")
    out = os.path.join(IMG, "pb-fig-cabin.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 1
def ap_area():
    H = 1010
    img, d, y = canvas(
        H, "공기청정기 · 표준사용면적",
        "라벨의 ㎡는",
        "우리 집 면적이 아닙니다",
        "1시간에 1회 환기되는 방에서 10분 만에 먼지를 절반으로 낮추는 넓이입니다(천장 2.4m 기준).",
    )

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=DARK)
    text(d, (M + 24, y + 16), "표준사용면적 40㎡", 30, (255, 255, 255), bold=True)
    text(d, (M + 24, y + 58), "≠ 40㎡ 방에 딱 맞는 제품", 22, (206, 200, 190), R - 20)
    y += 128

    text(d, (M, y), "우리 집 면적 × 배수 = 골라야 할 표준사용면적", 21, INK, R, bold=True)
    y += 40
    head = ["공간(바닥)", "㎡", "×1.3", "×1.5 여유"]
    xs = [M + 16, M + 220, M + 360, M + 540]
    d.rectangle([M, y, R, y + 42], fill=INK)
    for h, x in zip(head, xs):
        text(d, (x, y + 10), h, 18, (255, 255, 255), bold=True)
    y += 42
    rows = [
        ("침실 4평", "13.2", "17.2㎡", "19.8㎡"),
        ("원룸 7평", "23.1", "30.1㎡", "34.7㎡"),
        ("거실 10평", "33.1", "43.0㎡", "49.6㎡"),
        ("거실 13평", "43.0", "55.9㎡", "64.5㎡"),
        ("거실+주방 18평", "59.5", "77.4㎡", "89.3㎡"),
    ]
    for i, r in enumerate(rows):
        d.rectangle([M, y, R, y + 50], fill=(255, 255, 255) if i % 2 == 0 else GREY_BG)
        for v, x in zip(r, xs):
            text(d, (x, y + 12), v, 19, INK if v == r[0] else (48, 50, 56))
        y += 50
    y += 10
    text(d, (M, y), "1평 = 3.3058㎡ · 1.3배는 한국소비자원 권장, 1.5배는 업계 여유값(공식 기준 아님)",
         16, SUB, R, tag="note")
    y += 32

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "면적은 이렇게 잽니다", 20, GREEN, R - 40, bold=True)
    text(d, (M + 20, y + 48), "① 아파트 평수(공급면적)가 아니라 벽으로 나뉜 공간을 잰다.",
         17, (34, 78, 70), R - 20, tag="m1")
    text(d, (M + 20, y + 72), "② 거실과 주방이 트여 있으면 두 면적을 더한다. ③ 가로 × 세로로 확인한다.",
         17, (34, 78, 70), R - 20, tag="m2")

    brand(d, H, "한국소비자원 · 삼성전자 뉴스룸 · LG전자 FAQ")
    out = os.path.join(IMG, "ap-fig-area.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 2
def ap_cadr():
    H = 960
    img, d, y = canvas(
        H, "공기청정기 · CADR 환산",
        "청정화능력만 적힌",
        "제품을 만났을 때",
        "국내 라벨은 ㎡, 해외 제품은 ㎥/h나 CFM입니다. 단위를 맞춰야 비교가 됩니다.",
    )

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=DARK)
    text(d, (M + 24, y + 16), "표준사용면적 ≈ 7.9 × 청정화능력(㎥/min)", 27, (255, 255, 255), R - 20, bold=True)
    text(d, (M + 24, y + 58), "협회 단체표준의 적용면적식은 A = 7.7 × P — 같은 값을 조금 보수적으로 잡습니다",
         18, (206, 200, 190), R - 20, tag="f")
    y += 116

    text(d, (M, y), "청정화능력 → 면적", 21, INK, R, bold=True)
    y += 38
    head = ["㎥/h", "㎥/min", "표준사용면적(약)", "평"]
    xs = [M + 16, M + 190, M + 350, M + 620]
    d.rectangle([M, y, R, y + 40], fill=INK)
    for h, x in zip(head, xs):
        text(d, (x, y + 9), h, 18, (255, 255, 255), bold=True)
    y += 40
    rows = [
        ("240", "4.0", "31.7㎡", "9.6평"),
        ("300", "5.0", "39.6㎡", "12.0평"),
        ("360", "6.0", "47.5㎡", "14.4평"),
        ("480", "8.0", "63.3㎡", "19.1평"),
        ("600", "10.0", "79.1㎡", "23.9평"),
    ]
    for i, r in enumerate(rows):
        d.rectangle([M, y, R, y + 48], fill=(255, 255, 255) if i % 2 == 0 else GREY_BG)
        for v, x in zip(r, xs):
            text(d, (x, y + 11), v, 19, INK if v == r[0] else (48, 50, 56))
        y += 48
    y += 16

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=BLUE_BG)
    text(d, (M + 20, y + 14), "미국식 기준(AHAM)으로 계산하면", 20, BLUE, R - 40, bold=True)
    text(d, (M + 20, y + 48), "필요 CADR(㎥/h) = 바닥면적(㎡) × 천장고(m) × 시간당 환기 횟수(기본 4.8)",
         17, (36, 46, 62), R - 20, tag="aham")
    text(d, (M + 20, y + 74), "예: 33.1㎡ × 2.4m × 4.8 = 381㎥/h → 6.35㎥/min",
         18, (36, 46, 62), R - 20, bold=True, tag="ex")
    text(d, (M + 20, y + 106), "1㎥/min = 60㎥/h, 1 CFM ≈ 1.699㎥/h. 단위를 섞으면 두 배 차이가 납니다.",
         17, (36, 46, 62), R - 20, tag="unit")

    brand(d, H, "SPS-KACA002-0132 인용 · AHAM 기준")
    out = os.path.join(IMG, "ap-fig-cadr.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 3
def ap_filter():
    H = 1000
    img, d, y = canvas(
        H, "공기청정기 · 필터 관리",
        "씻는 필터와",
        "가는 필터를 나눕니다",
        "같은 '필터'라도 물세척이 되는 것과 안 되는 것이 다릅니다. 잘못 씻으면 성능이 떨어집니다.",
    )

    layers = [
        ("극세필터", "큰 먼지·털", "세척", GREEN),
        ("필터세이버(대전)", "정전기 부여", "세척", GREEN),
        ("집진필터", "미세먼지", "교체", ACCENT),
        ("탈취필터", "냄새·가스", "교체", ACCENT),
    ]
    for i, (name, role, kind, col) in enumerate(layers):
        bh = 62
        d.rectangle([M, y, R, y + bh], fill=(255, 255, 255) if i % 2 == 0 else GREY_BG)
        text(d, (M + 16, y + 18), str(i + 1), 18, SUB, M + 60, bold=True)
        text(d, (M + 52, y + 16), name, 21, INK, M + 300, bold=True)
        text(d, (M + 300, y + 20), role, 18, (70, 72, 78), M + 470)
        vw = tw(d, kind, 18, True) + 26
        d.rounded_rectangle([R - vw - 16, y + 15, R - 16, y + 47], radius=16, fill=col)
        d.text((R - vw - 3, y + 21), kind, font=f(18, True), fill=(255, 255, 255))
        y += bh
    y += 22

    text(d, (M, y), "제조사가 안내하는 주기", 21, INK, R, bold=True)
    y += 40
    rows = [
        ("LG 퓨리케어 360", "극세 월 1회 청소 · 집진·탈취 12개월"),
        ("LG 퓨리케어 미니", "집진 6개월"),
        ("삼성 큐브", "극세 2주 · 세이버 2개월 · 탈취·집진 6개월~2년 알림"),
        ("다이슨", "헤파+탄소 12개월 (하루 12시간 기준)"),
    ]
    for i, (name, cyc) in enumerate(rows):
        d.rectangle([M, y, R, y + 62], fill=(255, 255, 255) if i % 2 == 0 else GREY_BG)
        text(d, (M + 16, y + 10), name, 18, INK, M + 230, bold=True)
        para(d, (M + 240, y + 10), cyc, 17, (60, 62, 68), R - M - 256, 1.25, tag=name)
        y += 62
    y += 14
    text(d, (M, y), "삼성 큐브 주기는 '하루 24시간 사용' 기준입니다. 하루 몇 시간만 쓰면 그만큼 늘어납니다.",
         16, SUB, R, tag="tn")

    brand(d, H, "LG전자 · 삼성전자서비스 · 다이슨 공식 안내")
    out = os.path.join(IMG, "ap-fig-filter.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 4
def ap_cost():
    H = 950
    img, d, y = canvas(
        H, "공기청정기 · 전기요금",
        "30W로 하루 8시간,",
        "한 달이면 얼마일까",
        "소비전력 × 시간 = 전력량, 전력량 × 마지막 1kWh 단가 = 요금. 순서대로 곱하면 됩니다.",
    )

    steps = [
        ("① 전력량", "30W × 8시간 × 30일 ÷ 1,000", "= 7.2kWh/월"),
        ("② 단가", "누진 단계의 마지막 1kWh 단가", "151.4 · 258.2 · 363.0원"),
        ("③ 요금", "7.2kWh × 단가", "1,090 · 1,860 · 2,614원"),
    ]
    for i, (title, formula, result) in enumerate(steps):
        bh = 128
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=(255, 255, 255), outline=LINE)
        badge(d, (M + 20, y + 20), i + 1, BLUE)
        text(d, (M + 74, y + 18), title, 23, INK, R - 30, bold=True)
        text(d, (M + 74, y + 54), formula, 18, (70, 72, 78), R - 20, tag=title + "f")
        text(d, (M + 74, y + 86), result, 24, BLUE, R - 20, bold=True, tag=title + "r")
        y += bh + 14

    d.rounded_rectangle([M, y, R, y + 168], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "단가가 집집마다 다른 이유", 20, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "주택용 전력은 200kWh·400kWh에서 단가가 바뀝니다. 공기청정기를 더 돌릴 때 늘어나는 요금은 "
         "'우리 집이 지금 몇 단계인가'로 정해집니다.", 17, (34, 78, 70), R - M - 36, 1.35, tag="tier")
    text(d, (M + 20, y + 116), "겨울(12~2월) 1,000kWh 초과분은 슈퍼유저 736.2원/kWh가 따로 적용됩니다.",
         17, (34, 78, 70), R - 20, tag="super")

    brand(d, H, "한국전력 요금표 · 픽얼리 계산")
    out = os.path.join(IMG, "ap-fig-cost.png")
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

    if kind == "bank":
        bx, by = 1040, 300
        d.rounded_rectangle([bx, by, bx + 230, by + 330], radius=28, fill=(48, 50, 56), outline=(120, 122, 128), width=3)
        d.rounded_rectangle([bx + 40, by + 40, bx + 190, by + 120], radius=8, fill=(70, 74, 84))
        d.text((bx + 56, by + 58), "74Wh", font=f(40, True), fill=(232, 226, 214))
        for i in range(3):
            d.rectangle([bx + 40, by + 160 + i * 26, bx + 190, by + 176 + i * 26], fill=(120, 122, 128))
        d.ellipse([bx + 96, by + 268, bx + 136, by + 308], fill=accent)
        d.text((bx + 20, by + 348), "2개까지 · 충전 금지", font=f(24), fill=(206, 200, 190))
        d.line([(bx - 90, by + 420), (bx + 480, by + 420)], fill=(96, 132, 176), width=4)
        d.text((bx - 90, by + 440), "100Wh · 160Wh 경계", font=f(23), fill=(206, 200, 190))
    elif kind == "purifier":
        cx, cyy = 1180, 250
        d.rounded_rectangle([cx, cyy, cx + 260, cyy + 400], radius=24, fill=(48, 50, 56), outline=(120, 122, 128), width=3)
        for i, r in enumerate((26, 22, 18)):
            rr = r * 4
            d.ellipse([cx + 130 - rr, cyy + 170 - rr, cx + 130 + rr, cyy + 170 + rr],
                      outline=(96, 132, 176), width=3 - i)
        d.text((cx + 34, cyy + 322), "40㎡", font=f(36, True), fill=(232, 226, 214))
        d.text((cx + 34, cyy + 372), "표준사용면적", font=f(20), fill=(206, 200, 190))
        d.text((cx - 20, cyy + 430), "×1.3 = 52㎡", font=f(26), fill=(206, 200, 190))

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

    pb_tiers()
    pb_wh()
    pb_flow()
    pb_cabin()
    ap_area()
    ap_cadr()
    ap_filter()
    ap_cost()

    thumb("thumb-powerbank-cabin.png", "POWER BANK · CABIN RULES", "들고 탈 수는 있어도", "쓰지는 못합니다",
          ["2개 · 160Wh", "100Wh 승인", "충전·사용 금지"],
          "보조배터리 기내 반입 2026 — 2개·160Wh·충전 금지", kind="bank")
    thumb("thumb-air-purifier-size.png", "AIR PURIFIER · SIZE & FILTER", "라벨의 ㎡는", "우리 집 면적이 아닙니다",
          ["표준사용면적 ×1.3", "CADR 7.9배", "필터 6~12개월"],
          "공기청정기 평수 계산과 필터 교체 — 표준사용면적·CADR", accent=GREEN, kind="purifier")

    og_card("og-powerbank-cabin.png", "구매 가이드 · 기내 반입", "보조배터리 2개와", "160Wh의 경계",
            "제휴 링크 없는 정보성 가이드 · 2026-12-15 기준",
            ["ICAO 2026-04-20", "100Wh 승인", "충전·사용 금지"])
    og_card("og-air-purifier-size.png", "구매 가이드 · 공기청정기", "표준사용면적과", "필터 교체 주기",
            "제휴 링크 없는 정보성 가이드 · 2026-12-15 기준",
            ["1.3배·1.5배", "CADR 환산", "6~12개월"], accent=GREEN)
