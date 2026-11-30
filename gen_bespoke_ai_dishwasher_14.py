#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""삼성 비스포크 AI 식기세척기 14인용 글의 실사 1장 + 도해 2장 + 썸네일 + OG 카드.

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
def product_photo():
    src = "/workspace/downloads/coupang-cand-3.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "bespoke-ai-dishwasher-14.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)
    return im


# ---------------------------------------------------------------- 도해 1 · 가격
def figure_price():
    H = 1520
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "삼성 비스포크 AI 식기세척기 14인용 · DW80F73X1UEWS", 25, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "191만 원이 99만 원이", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "되는 계산", 52, INK, R + 40, bold=True)
    text(d, (M, 236), "쿠팡 표시가 기준 · 2026-11-30 09:20 확인", 21, SUB, R)

    # --- 가격 워터폴
    y = 292
    full = 1_910_000
    bx0, bx1 = M + 250, R - 176
    bw = bx1 - bx0
    rows = [
        ("정가", "1,910,000원", 1.0, (206, 200, 188), "48% 할인 −920,000원"),
    ]
    for label, val, ratio, col, cap in rows:
        d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=CARD)
        text(d, (M + 22, y + 26), label, 24, INK, M + 240, bold=True)
        d.rounded_rectangle([bx0, y + 24, bx0 + int(bw * ratio), y + 60], radius=8, fill=col)
        d.text((bx1 + 16, y + 24), val, font=f(24, True), fill=INK)
        text(d, (bx0, y + 92), cap, 19, ACCENT, R - 20, bold=True)
        y += 84

    y += 46
    d.rounded_rectangle([M, y, R, y + 78], radius=12, fill=WARN_BG)
    text(d, (M + 22, y + 22), "쿠폰할인", 24, WARN, M + 240, bold=True)
    text(d, (M + 250, y + 24), "50,000원 · 쿠폰 적용됨", 23, WARN, R - 24)
    y += 100

    # 최종가
    d.rounded_rectangle([M, y, R, y + 128], radius=16, fill=INK)
    text(d, (M + 24, y + 20), "실구매 표시가", 24, (206, 201, 192), M + 300, bold=True)
    d.text((M + 24, y + 52), "990,000원", font=f(58, True), fill=PAPER)
    d.text((R - 24, y + 54), "92만 원 인하 · 적립 최대 9,900원", font=f(21), fill=(196, 192, 184), anchor="ra")

    # --- 비교 막대
    y += 178
    text(d, (M, y), "같은 날, 쿠팡 화면의 다른 모델", 30, INK, R, bold=True)
    y += 44
    text(d, (M, y), "막대 길이는 표시가 비율 · 쿠폰·판매처에 따라 달라집니다", 20, SUB, R)
    y += 40

    lb = M + 330
    barw = R - lb - 170
    items = [
        ("삼성 14인용 (이 글)", 990_000, ACCENT, True),
        ("LG 디오스 DUE5BGL2E 14인용", 1_020_000, (138, 134, 126), False),
        ("보쉬 SMI46MS03E 14인용", 1_127_470, (138, 134, 126), False),
        ("LG 디오스 DUE6BGL3E 14인용", 1_177_990, (138, 134, 126), False),
        ("삼성 12인용 DW80F71Y1UEWS", 780_000, BLUE, False),
        ("쿠쿠 14인용 CDW-BS1410BWE", 577_780, (138, 134, 126), False),
        ("삼성 6인용 카운터탑", 577_150, (138, 134, 126), False),
    ]
    scale = 1_240_000
    for name, price, col, mine in items:
        if mine:
            d.rounded_rectangle([M, y - 8, R, y + 58], radius=10, fill=TINT)
        nm = 22 if tw(d, name, 22, mine) <= (lb - M - 24) else 19
        text(d, (M + 14, y + 8), name, nm, INK, lb - 10, bold=mine)
        ln = max(24, int(barw * price / scale))
        d.rounded_rectangle([lb, y + 6, lb + ln, y + 44], radius=6, fill=col)
        d.text((R - 8, y + 10), f"{price:,}원", font=f(21, mine), fill=INK, anchor="ra")
        y += 68

    # 각주
    y += 4
    d.rounded_rectangle([M, y, R, y + 92], radius=14, fill=TINT)
    text(d, (M + 24, y + 16), "12인용과의 차이 21만 원 · LG 14인용과의 차이 3만 원", 21, INK, R - 20, bold=True)
    text(d, (M + 24, y + 52), "표시가는 쿠폰 적용 후 금액이며, 결제 직전 화면에서 다시 확인하십시오.", 19, SUB, R - 20)

    brand(d, H, "쿠팡 상품 페이지 (2026-11-30)")
    out = os.path.join(IMG, "bespoke-ai-dishwasher-14-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2 · 설치
def figure_fit():
    H = 1540
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "설치 조건 · DW80F73X1UEWS", 25, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "제품은 815mm,", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "가구장은 870mm", 52, INK, R + 40, bold=True)
    text(d, (M, 236), "쿠팡 상품문의 답변 두 개를 같은 자로 다시 그린 그림 · 2026-11-30", 20, SUB, R)

    # --- 단면 도해
    floor = 1060
    s = 0.72  # px per mm
    x0, x1 = 232, 500
    h870 = int(870 * s)
    h815 = int(815 * s)
    h100 = int(100 * s)
    y870 = floor - h870
    y815 = floor - h815

    # 상판 (윗면이 y870 — 이 선부터 바닥까지가 870mm)
    d.rectangle([186, y870, 546, y870 + 22], fill=(90, 88, 84))
    text(d, (186, y870 - 38), "가구장 상판 윗면 = 870mm 이상", 21, ACCENT, 620, bold=True)

    # 870 기준 점선
    for xx in range(150, 546, 16):
        d.line([(xx, y870), (xx + 8, y870)], fill=ACCENT, width=3)

    # 제품 본체
    d.rounded_rectangle([x0, y815, x1, floor], radius=6, fill=CARD, outline=INK, width=3)
    text(d, (x0 + 20, y815 + 26), "식기세척기", 22, INK, x1 - 10, bold=True)
    text(d, (x0 + 20, y815 + 58), "595 × 815 × 572", 19, SUB, x1 - 10)
    text(d, (x0 + 20, y815 + 108), "3단 바구니", 18, SUB, x1 - 10)
    for i in range(3):
        yy = y815 + 142 + i * 62
        d.line([(x0 + 20, yy), (x1 - 20, yy)], fill=(206, 200, 188), width=2)

    # 걸레받이
    d.rectangle([x0, floor - h100, x1, floor], fill=(226, 221, 210))
    d.line([(x0, floor - h100), (x1, floor - h100)], fill=(150, 146, 138), width=2)
    text(d, (x0 + 20, floor - h100 + 14), "걸레받이 100mm", 18, INK, x1 - 10, bold=True)

    # 바닥
    d.line([(140, floor), (566, floor)], fill=INK, width=4)

    # 높이 치수선 (815)
    d.line([(196, y815), (196, floor)], fill=INK, width=2)
    d.line([(188, y815), (204, y815)], fill=INK, width=2)
    d.line([(188, floor), (204, floor)], fill=INK, width=2)
    d.text((106, (y815 + floor) // 2 - 12), "815", font=f(21, True), fill=INK)

    # 여유 구간 (870-815=55mm)
    d.line([(520, y870), (520, y815)], fill=ACCENT, width=3)
    d.line([(512, y870), (528, y870)], fill=ACCENT, width=3)
    d.line([(512, y815), (528, y815)], fill=ACCENT, width=3)
    d.text((534, (y870 + y815) // 2 - 16), "55mm", font=f(21, True), fill=ACCENT)
    d.text((534, (y870 + y815) // 2 + 12), "여유", font=f(18), fill=ACCENT)

    # --- 오른쪽: 확인 항목
    cx = 620
    cw = R - cx
    y = 318
    d.rounded_rectangle([cx, y, R, y + 232], radius=16, fill=INK)
    text(d, (cx + 22, y + 16), "제품 치수", 21, (206, 201, 192), R - 12, bold=True)
    for lab, val, yy in [("가로", "595mm", 54), ("높이", "815mm", 94), ("깊이", "572mm", 134), ("무게", "44kg", 174)]:
        text(d, (cx + 22, y + yy), lab, 20, (152, 148, 140), cx + 100)
        d.text((R - 22, y + yy - 5), val, font=f(25, True), fill=PAPER, anchor="ra")
    y += 254

    d.rounded_rectangle([cx, y, R, y + 128], radius=14, fill=WARN_BG)
    text(d, (cx + 20, y + 12), "두 답변이 다릅니다", 20, WARN, R - 10, bold=True)
    for i, ln in enumerate(wrap(d, "Q&A에는 870mm(상판~바닥)와 815mm(최소)가 함께 달려 있습니다.", 17, cw - 40)):
        text(d, (cx + 20, y + 42 + i * 24), ln, 17, WARN, R - 10)
    y += 148

    d.rounded_rectangle([cx, y, R, y + 148], radius=14, fill=CARD)
    text(d, (cx + 20, y + 12), "걸레받이", 20, INK, R - 10, bold=True)
    for i, ln in enumerate(wrap(d, "높이 100mm · 도어 간섭 없는 최소 85mm. 커팅하면 추가 비용이 붙을 수 있습니다.", 17, cw - 40)):
        text(d, (cx + 20, y + 42 + i * 24), ln, 17, SUB, R - 10)
    y += 168

    d.rounded_rectangle([cx, y, R, y + 130], radius=14, fill=BLUE_BG)
    text(d, (cx + 20, y + 12), "설치비", 20, BLUE, R - 10, bold=True)
    for i, ln in enumerate(wrap(d, "무료 기본설치(환경별 상이) · 규격장 철거 무료 · 리폼은 별도.", 17, cw - 40)):
        text(d, (cx + 20, y + 42 + i * 24), ln, 17, BLUE, R - 10)

    # --- 하단 체크리스트
    y = 1146
    text(d, (M, y), "배송 전 해피콜에서 확인할 네 가지", 27, INK, R, bold=True)
    y += 44
    checks = [
        ("01", "상판 아래 높이", "줄자로 상판 윗면에서 바닥까지. 여유 5cm를 남깁니다."),
        ("02", "폭과 깊이", "폭 600mm 규격장인지, 깊이 572mm에 문 열림 여유가 있는지."),
        ("03", "걸레받이", "100mm 기준. 85mm보다 낮으면 커팅과 비용을 물어봅니다."),
        ("04", "급수·배수", "수전에 다른 기기가 물려 있으면 설치 방식이 달라집니다."),
    ]
    cw2 = (R - M - 20) // 2
    for n, (num, head, note) in enumerate(checks):
        bx = M + (n % 2) * (cw2 + 20)
        by = y + (n // 2) * 110
        d.rounded_rectangle([bx, by, bx + cw2, by + 96], radius=12, fill=CARD)
        text(d, (bx + 16, by + 12), num, 20, ACCENT, bx + 60, bold=True)
        text(d, (bx + 52, by + 10), head, 20, INK, bx + cw2 - 12, bold=True)
        for i, ln in enumerate(wrap(d, note, 17, cw2 - 70)):
            text(d, (bx + 52, by + 40 + i * 23), ln, 17, SUB, bx + cw2 - 12)

    brand(d, H, "쿠팡 상품문의·삼성전자 사양 (2026-11-30)")
    out = os.path.join(IMG, "bespoke-ai-dishwasher-14-fit.png")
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

    text(d, (72, 78), "삼성 비스포크 AI · 14인용 빌트인 · 990,000원", 26, ACCENT, bold=True)
    text(d, (70, 150), "99만 원에 14인용", 84, PAPER, 1010, bold=True)
    text(d, (70, 254), "열풍건조 식기세척기", 84, PAPER, 1010, bold=True)
    text(d, (72, 386), "DW80F73X1UEWS · 100℃ 열풍건조 · 에너지 1등급", 27, SUB, 1000)

    lines = [
        ("정가 191만 원 → 99만 원 (48%)", "쿠폰 5만 원 적용 · 적립 최대 9,900원"),
        ("같은 날 LG 14인용보다 3만 원 낮게", "12인용과의 21만 원 차이가 용량 차이"),
        ("상품평 689건 · 최고 평가 93%", "크기 적당 74% · 조작 직관 81%"),
    ]
    cy = 462
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 28, PAPER, 1010, bold=True)
        text(d, (112, cy + 34), note, 23, (168, 166, 160), 1010)
        cy += 90

    card = (1100, 150, 1536, 700)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((400, 400), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-bespoke-ai-dishwasher-14.png")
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

    text(d, (64, 58), "쿠팡 · 삼성 비스포크 AI 식기세척기", 23, ACCENT, bold=True)
    text(d, (62, 104), "99만 원 14인용", 54, PAPER, 760, bold=True)
    text(d, (62, 172), "열풍건조 식기세척기", 54, PAPER, 760, bold=True)
    text(d, (62, 240), "정가 191만 원에서 48% 인하", 54, PAPER, 780, bold=True)
    text(d, (64, 330), "DW80F73X1UEWS · 14인용 빌트인 · 에너지 1등급 · 상품평 689건", 21, SUB, 720)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["쿠폰 5만 원 적용", "최고 평가 93%", "무료배송·기본설치"]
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

    out = os.path.join(OG, "og-bespoke-ai-dishwasher-14.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    photo = product_photo()
    figure_price()
    figure_fit()
    thumb_card(photo)
    og_card(photo)
