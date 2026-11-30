#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LG 디오스 AI 오브제컬렉션 냉장고 832L(S836MWW002·S836MEQ032) 글의
실사 2장 + 도해 4장 + 썸네일 + OG 카드.

본문 figure 는 폭 600px 로 표시되므로 1080px 캔버스에 글자를 크게 잡았다.
"""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (196, 40, 62)
SUB = (122, 124, 130)
LINE = (206, 200, 188)
CARD = (255, 255, 255)
WARN = (150, 60, 30)
WARN_BG = (247, 233, 226)
TINT = (241, 237, 229)
GOOD = (32, 92, 70)
GOOD_BG = (231, 240, 235)
BLUE = (40, 72, 112)
BLUE_BG = (232, 237, 244)

W = 1080
M = 72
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
        print(f"  ! OVERFLOW {tag or s[:18]!r}: {xy[0] + w:.0f} > {limit}")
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


def texture(d, w, h, alpha=7):
    for x in range(-h, w, 26):
        d.line([(x, h), (x + h, 0)], fill=(21, 23, 27, alpha), width=1)


def brand(d, h, note):
    d.line([(M, h - 66), (M + 52, h - 66)], fill=ACCENT, width=4)
    wm = text(d, (M + 64, h - 84), "PickEarly", 28, INK, bold=True)
    text(d, (M + 64 + wm + 18, h - 80), "얼리어답터 연구소", 22, SUB)
    d.text((R, h - 80), note, font=f(20), fill=SUB, anchor="ra")


# ---------------------------------------------------------------- 실사
def product_photos():
    src = "/workspace/downloads/lgdios-white-1000.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "lg-dios-832l-white.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)

    src2 = "/workspace/downloads/coupang-1201-1.jpg"
    beige = Image.open(src2).convert("RGB")
    if beige.size[0] < 900:
        beige = beige.resize((900, int(beige.size[1] * 900 / beige.size[0])), Image.LANCZOS)
    out2 = os.path.join(IMG, "lg-dios-832l-beige.jpg")
    beige.save(out2, quality=92, optimize=True)
    print(out2, beige.size)
    return im, beige


# ---------------------------------------------------------------- 도해 1 · 색상별 가격
def figure_price():
    H = 1150
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "LG 디오스 AI 오브제컬렉션 832L · 2026-12-01 확인", 24, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "화이트를 고르면", 54, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "152,790원이 빠집니다", 54, INK, R + 40, bold=True)
    text(d, (M, 240), "같은 상품 페이지에서 색상만 바꾼 값 · 쿠폰 적용 후 표시가", 21, SUB, R)

    # --- 두 옵션 카드
    cy = 300
    cardh = 330
    half = (R - M - 28) // 2
    cards = [
        ("화이트 · S836MWW002", "1,650,000원", "33%", "1,097,410원", "쿠폰 100,500원", ACCENT, True),
        ("베이지·화이트 · S836MEQ032", "1,950,000원", "35%", "1,250,200원", "쿠폰 218,300원", (138, 134, 126), False),
    ]
    for idx, (name, full, rate, now, coupon, col, mine) in enumerate(cards):
        x0 = M + idx * (half + 28)
        x1 = x0 + half
        d.rounded_rectangle([x0, cy, x1, cy + cardh], radius=16,
                            fill=CARD if mine else (247, 244, 238),
                            outline=col if mine else LINE, width=3 if mine else 2)
        if mine:
            d.rounded_rectangle([x0, cy, x0 + 118, cy + 40], radius=10, fill=ACCENT)
            d.text((x0 + 16, cy + 7), "이 글의 제품", font=f(20, True), fill=PAPER)
        text(d, (x0 + 22, cy + 56), name, 21, INK if mine else (70, 68, 64), x1 - 14, bold=True)
        text(d, (x0 + 22, cy + 96), full, 26, SUB, x1 - 14)
        text(d, (x0 + 22, cy + 140), rate, 30, col, x1 - 14, bold=True)
        text(d, (x0 + 22, cy + 190), now, 40, INK, x1 - 14, bold=True)
        text(d, (x0 + 22, cy + 250), coupon, 20, SUB, x1 - 14)
        text(d, (x0 + 22, cy + 282), "무료배송 · 무료설치", 20, SUB, x1 - 14)

    # --- 차액
    y = cy + cardh + 34
    d.rounded_rectangle([M, y, R, y + 104], radius=14, fill=INK)
    text(d, (M + 24, y + 16), "실제 결제 차액", 22, (196, 192, 184), M + 300, bold=True)
    d.text((M + 24, y + 46), "152,790원", font=f(44, True), fill=PAPER)
    d.text((R - 24, y + 52), "1,250,200 − 1,097,410", font=f(22), fill=(196, 192, 184), anchor="ra")

    # --- 함정 안내
    y += 130
    d.rounded_rectangle([M, y, R, y + 128], radius=14, fill=WARN_BG)
    text(d, (M + 24, y + 16), "옵션 버튼에는 화이트가 “−180,500원”으로 적혀 있습니다", 22, WARN, R - 20, bold=True)
    for i, ln in enumerate(wrap(d, "그런데 색상별로 쿠폰 금액이 달라(100,500원 / 218,300원) 실제로 빠지는 돈은 152,790원입니다. 결제 화면의 최종 금액을 기준으로 보십시오.", 20, R - M - 48)):
        text(d, (M + 24, y + 52 + i * 28), ln, 20, WARN, R - 20)

    y += 152
    for i, ln in enumerate(wrap(d, "카드 할인(와우카드·신한·BC·우리·KB국민·농협·하나) 1,097,410원 · 적립 최대 10,000원(쿠페이 머니) · 설치일 12/2~1/1 지정", 20, R - M)):
        text(d, (M, y + i * 28), ln, 20, SUB, R)

    brand(d, H, "쿠팡 상품 페이지 (2026-12-01)")
    out = os.path.join(IMG, "lg-dios-832l-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2 · 같은 날 비교
def figure_compare():
    H = 1130
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "같은 날 쿠팡 화면 · 2026-12-01 07:26", 24, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "832L 2도어,", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "이 값이 어디쯤인가", 52, INK, R + 40, bold=True)
    text(d, (M, 236), "막대는 쿠폰 적용 후 표시가 · 옵션·쿠폰에 따라 달라집니다", 20, SUB, R)

    lb = M + 392
    barw = R - lb - 168
    scale = 1_600_000
    items = [
        ("LG 화이트 S836MWW002 (이 글)", 1_097_410, ACCENT, True),
        ("LG 베이지·화이트 S836MEQ032", 1_250_200, (138, 134, 126), False),
        ("LG S836MEE012 832L", 1_244_050, (138, 134, 126), False),
        ("LG S836MDS002 그레이", 1_250_650, (138, 134, 126), False),
        ("LG S836MRQ112 832L", 1_514_100, (138, 134, 126), False),
        ("LG 4도어 T876MEE012 870L", 1_717_000, BLUE, False),
        ("삼성 비스포크 852L", 1_004_450, (90, 88, 84), False),
        ("TCL 814L 4도어 P810CDG", 1_002_350, (150, 146, 138), False),
    ]
    y = 288
    for name, price, col, mine in items:
        if mine:
            d.rounded_rectangle([M, y - 6, R, y + 56], radius=10, fill=TINT)
        nm = 22 if tw(d, name, 22, mine) <= (lb - M - 24) else 19
        text(d, (M + 14, y + 9), name, nm, INK, lb - 10, bold=mine)
        ln = max(24, int(barw * price / scale))
        d.rounded_rectangle([lb, y + 8, lb + ln, y + 42], radius=6, fill=col)
        d.text((R - 8, y + 10), f"{price:,}원", font=f(21, mine), fill=INK, anchor="ra")
        y += 64

    # 읽는 법
    y += 16
    d.rounded_rectangle([M, y, R, y + 196], radius=14, fill=TINT)
    text(d, (M + 24, y + 16), "읽는 법 세 갈래", 22, INK, R - 20, bold=True)
    lines = [
        ("같은 LG 832L 안에서", "S836MEE012·S836MDS002보다 15만 원, S836MRQ112보다 42만 원 낮습니다."),
        ("4도어로 올라가면", "870L T876MEE012는 1,717,000원. 62만 원 차이가 용량·도어 값입니다."),
        ("타사와 견주면", "삼성 비스포크 852L 1,004,450원이 9.3만 원 더 쌉니다. 마감·정온에서 갈립니다."),
    ]
    yy = y + 56
    for head, body in lines:
        d.rounded_rectangle([M + 24, yy + 8, M + 34, yy + 18], radius=5, fill=ACCENT)
        text(d, (M + 46, yy), head, 20, INK, M + 236, bold=True)
        text(d, (M + 246, yy), body, 19, (80, 78, 74), R - 24)
        yy += 44

    brand(d, H, "쿠팡 상품 페이지·검색 결과 (2026-12-01)")
    out = os.path.join(IMG, "lg-dios-832l-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 3 · AI 3기능 + 스펙
def figure_features():
    H = 1120
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "LG 공식 표기 그대로 · S836MWW002", 24, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "AI는 세 가지 이름으로", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "들어 있습니다", 50, INK, R + 40, bold=True)
    text(d, (M, 232), "LG전자 제품 페이지의 기능 설명을 줄인 것 · 추측한 기능은 넣지 않았습니다", 20, SUB, R)

    feats = [
        ("AI 신선케어 SYSTEM",
         "딥러닝이 사용 패턴을 학습해, 필요할 때 2시간 전에 미리 최적의 냉기를 공급합니다.",
         "ThinQ 앱 등록·Wi-Fi 상시 연결이 조건입니다."),
        ("AI 세이빙 모드",
         "균형절전은 주변 온도·습도·도어 개폐를, 최대절전은 3주 사용 패턴을 학습해 설정온도를 1도 높입니다.",
         "절감 1단계 최대 5.5% · 2단계 최대 7.0%(TÜV 라인란트 검증)."),
        ("냉기케어 SYSTEM",
         "±0.5℃ 편차로 24시간 자동정온. 도어 쪽까지 냉기를 보내 자주 여닫아도 온도를 지킵니다.",
         "24시간 자동정온은 냉장실에만 적용됩니다."),
    ]
    y = 286
    for name, body, note in feats:
        d.rounded_rectangle([M, y, R, y + 150], radius=14, fill=CARD, outline=LINE, width=2)
        d.rectangle([M, y + 18, M + 8, y + 132], fill=ACCENT)
        text(d, (M + 28, y + 18), name, 27, INK, R - 20, bold=True)
        for i, ln in enumerate(wrap(d, body, 21, R - M - 60)):
            text(d, (M + 28, y + 60 + i * 28), ln, 21, (60, 58, 55), R - 20)
        text(d, (M + 28, y + 118), note, 19, SUB, R - 20)
        y += 166

    # 스펙 박스
    y += 6
    d.rounded_rectangle([M, y, R, y + 252], radius=16, fill=INK)
    text(d, (M + 24, y + 14), "숫자로 보는 스펙", 22, (196, 192, 184), R - 20, bold=True)
    cols = [
        ("용량", "832L"),
        ("냉장 · 냉동", "524 · 308L"),
        ("크기 mm", "913×1790×913"),
        ("무게", "112kg"),
        ("소음", "36dB"),
        ("소비전력", "49.0kWh/월"),
    ]
    cw = (R - M - 40) // 3
    for i, (k, v) in enumerate(cols):
        cx = M + 24 + (i % 3) * cw
        cyy = y + 52 + (i // 3) * 72
        vs = 27 if tw(d, v, 27, True) <= cw - 20 else 23
        text(d, (cx, cyy), k, 18, (152, 148, 140), cx + cw - 12)
        text(d, (cx, cyy + 22), v, vs, PAPER, cx + cw - 12, bold=True)
    text(d, (M + 24, y + 214), "에너지 2등급 · 220V/60Hz · 출시 2025.06 · 제조 중국(타이저우LG)", 18, (150, 146, 140), R - 20)

    brand(d, H, "LG전자 제품 페이지 (2026-12-01)")
    out = os.path.join(IMG, "lg-dios-832l-ai.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 4 · 색상별 기능 차이
def figure_colors():
    H = 960
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "같은 832L, 같은 AI — 다른 것은 색만이 아닙니다", 24, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "15만 원 차이의 정체", 52, INK, R + 40, bold=True)
    text(d, (M, 176), "LG전자 상세 스펙 대조 · 2026-12-01", 20, SUB, R)

    # 표
    colx = [M + 10, 512, 760]
    rows = [
        ("무빙도어 아이스메이커", "없음", "있음 · 각얼음"),
        ("디스펜서 · 정수 기능", "없음", "없음"),
        ("도어쿨링+", "없음", "있음"),
        ("오토 클로징", "없음", "있음(좌/우)"),
        ("신선보관야채실+", "없음", "있음"),
        ("무게", "112kg", "120kg"),
        ("쿠팡 표시가", "1,097,410원", "1,250,200원"),
    ]
    y = 214
    # 헤더
    d.rounded_rectangle([M, y, R, y + 86], radius=10, fill=INK)
    text(d, (colx[0], y + 16), "항목", 20, (196, 192, 184), bold=True)
    text(d, (colx[1], y + 14), "화이트", 22, PAPER, bold=True)
    text(d, (colx[1], y + 44), "S836MWW002", 16, (170, 166, 158))
    text(d, (colx[2], y + 14), "베이지·화이트", 22, PAPER, bold=True)
    text(d, (colx[2], y + 44), "S836MEQ032", 16, (170, 166, 158))
    y += 86
    for i, (k, a, b) in enumerate(rows):
        rh = 60
        if i % 2 == 0:
            d.rectangle([M, y, R, y + rh], fill=TINT)
        text(d, (colx[0], y + 18), k, 21, INK, colx[1] - 12, bold=True)
        ca = ACCENT if a.startswith("없음") else GOOD
        cb = ACCENT if b.startswith("없음") else GOOD
        text(d, (colx[1], y + 18), a, 21, ca, colx[2] - 8, bold=True)
        text(d, (colx[2], y + 18), b, 21, cb, R - 10, bold=True)
        y += rh

    y += 20
    d.rounded_rectangle([M, y, R, y + 112], radius=14, fill=WARN_BG)
    text(d, (M + 24, y + 14), "정수·얼음이 필요하면 화이트는 답이 아닙니다", 22, WARN, R - 20, bold=True)
    for i, ln in enumerate(wrap(d, "화이트는 아이스메이커와 디스펜서가 아예 없습니다(LG 스펙 X). 얼음은 베이지·화이트에만 붙는 무빙도어 아이스메이커로 나옵니다.", 20, R - M - 48)):
        text(d, (M + 24, y + 52 + i * 26), ln, 20, WARN, R - 20)

    brand(d, H, "LG전자 제품 상세 스펙 (2026-12-01)")
    out = os.path.join(IMG, "lg-dios-832l-colors.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 썸네일
def thumb_card(photo):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=ACCENT)

    text(d, (72, 74), "LG 디오스 AI 오브제컬렉션 832L · 화이트 1,097,410원", 26, ACCENT, bold=True)
    text(d, (70, 132), "화이트 고르면", 80, PAPER, 1010, bold=True)
    text(d, (70, 232), "15만 원 싸지는", 80, PAPER, 1010, bold=True)
    text(d, (70, 332), "832L AI 냉장고", 80, PAPER, 1010, bold=True)
    text(d, (72, 440), "S836MWW002 · 832L · 36dB · 에너지 2등급", 26, SUB, 1000)

    lines = [
        ("1,650,000원 → 1,097,410원 (33%)", "베이지·화이트 1,250,200원보다 15만 원 낮게"),
        ("LG 832L 네 모델 중 최저가", "S836MRQ112 1,514,100원과는 42만 원 차"),
        ("상품평 6,248건 · 최고 87%", "소음 조용 86% · 디자인 83%"),
    ]
    cy = 496
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 32), note, 22, (168, 166, 160), 1010)
        cy += 86

    card = (1100, 150, 1536, 640)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((380, 420), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-lg-dios-832l.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- OG
def og_card(photo):
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 300, 0, w, 8], fill=ACCENT)

    text(d, (64, 58), "쿠팡 · LG 디오스 AI 냉장고 832L", 23, ACCENT, bold=True)
    text(d, (62, 104), "화이트 고르면", 54, PAPER, 760, bold=True)
    text(d, (62, 172), "15만 원 싸지는", 54, PAPER, 760, bold=True)
    text(d, (62, 240), "832L AI 냉장고", 54, PAPER, 780, bold=True)
    text(d, (64, 330), "S836MWW002 · 1,097,410원 · 832L · 36dB · 상품평 6,248건", 21, SUB, 720)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["33% 쿠폰 적용", "최고 평가 87%", "로켓설치 무료"]
    cx = 64
    for c in chips:
        wd = tw(d, c, 22)
        d.rounded_rectangle([cx, 404, cx + wd + 44, 454], radius=25, outline=(255, 255, 255, 55), width=2)
        d.text((cx + 22, 416), c, font=f(22), fill=(228, 224, 216))
        cx += wd + 60

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-lg-dios-832l.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    white, beige = product_photos()
    figure_price()
    figure_compare()
    figure_features()
    figure_colors()
    thumb_card(white)
    og_card(white)
