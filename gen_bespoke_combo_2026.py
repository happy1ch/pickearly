#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""비스포크 AI 콤보 2026(WD80H25BHW) 글의 실사 1장 + 도해 3장 + 썸네일 + OG.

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
BLUE = (37, 71, 216)
BLUE_BG = (232, 236, 248)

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
    src = "/workspace/downloads/pickearly-2/ai-combo-white.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "bespoke-combo-white.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)
    return im


# ---------------------------------------------------------------- 도해 1 · 가격 사다리
def figure_price():
    H = 1215
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "삼성 비스포크 AI 콤보 25/18kg · 2026-12-04 확인", 23, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "정가 319만 9천,", 54, INK, R + 40, bold=True)
    text(d, (M - 2, 160), "실제로는 275만 2,220원", 54, INK, R + 40, bold=True)
    text(d, (M, 242), "쿠팡 표시가 · 쿠폰과 카드 조건에 따라 세 단계로 내려갑니다", 21, SUB, R)

    steps = [
        ("정가", "3,199,000원", "판매처 표시 정가 (삼성닷컴 기준가와 같음)", (150, 146, 138)),
        ("즉시 할인 1%", "3,149,000원", "쿠폰 없이 결제할 때 화면에 찍히는 값", (90, 122, 170)),
        ("와우쿠폰 + KB국민카드", "2,752,220원", "쿠팡 표시 기준 13% · 조건을 맞춰야 나오는 값", BLUE),
    ]
    y = 306
    for i, (head, price, note, col) in enumerate(steps):
        d.rounded_rectangle([M, y, R, y + 150], radius=16,
                            fill=CARD if i < 2 else (236, 240, 251),
                            outline=col, width=3 if i == 2 else 2)
        text(d, (M + 26, y + 20), head, 22, col, M + 420, bold=True)
        d.text((R - 26, y + 16), price, font=f(42, True), fill=INK, anchor="ra")
        text(d, (M + 26, y + 66), note, 20, (96, 94, 90), R - 26)
        if i < 2:
            d.line([(M + 52, y + 150), (M + 52, y + 186)], fill=LINE, width=4)
            d.polygon([(M + 44, y + 180), (M + 60, y + 180), (M + 52, y + 192)], fill=LINE)
        y += 186

    # 역전 카드
    d.rounded_rectangle([M, y + 6, R, y + 176], radius=16, fill=WARN_BG)
    text(d, (M + 24, y + 22), "같은 모델코드인데 358만 3,360원인 판매처도 있습니다", 22, WARN, R - 20, bold=True)
    for i, ln in enumerate(wrap(d, "WD80H25B 그레이지(BHY)는 다른 판매처에 3,583,360원으로 올라와 있습니다. 색상이 다르고 재고가 4개뿐이지만, 모델명만 보고 주문하면 43만 원을 더 냅니다.", 20, R - M - 48)):
        text(d, (M + 24, y + 62 + i * 28), ln, 20, WARN, R - 20)

    y += 202
    for i, ln in enumerate(wrap(d, "무료배송 · 무료 기본설치 · 설치일 12/7~1/4 선택 · 상품평 263건 5.0", 20, R - M)):
        text(d, (M, y + i * 28), ln, 20, SUB, R)

    brand(d, H, "쿠팡 상품 페이지·파트너스 상품 정보 (2026-12-04)")
    out = os.path.join(IMG, "bespoke-combo-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2 · 모델코드
def figure_modelcode():
    H = 1150
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "삼성 세탁건조기 이름표 · 2026 라인업", 23, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "WD80H25BHW를", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "풀어 읽으면", 52, INK, R + 40, bold=True)
    text(d, (M, 240), "상품명을 읽는 것만으로 용량과 기능이 보입니다", 21, SUB, R)

    rows = [
        ("WD80", "일체형 콤보 · 건조 18kg", "세탁은 WD90과 같이 25kg. WD90은 건조 20kg"),
        ("H25", "2026년형", "2025년형은 F25 — 값이 비슷한 2025년형이 남아 있습니다"),
        ("B", "기본 트림", "A는 7형 화면 · 오토 오픈 도어+ · 음성 · 쾌속 69분"),
        ("W", "화이트", "S 다크스틸 · Y 그레이지 · B 블랙캐비어 · N1 수납함"),
    ]
    y = 302
    for code, short, long in rows:
        d.rounded_rectangle([M, y, M + 176, y + 96], radius=12, fill=INK)
        d.text((M + 88, y + 24), code, font=f(34, True), fill=PAPER, anchor="ma")
        text(d, (M + 204, y + 10), short, 26, INK, R, bold=True)
        text(d, (M + 204, y + 52), long, 19, (96, 94, 90), R)
        y += 112

    # 결론 띠
    y += 8
    d.rounded_rectangle([M, y, R, y + 96], radius=14, fill=TINT)
    text(d, (M + 24, y + 16), "그래서 이 제품은", 20, SUB, R, bold=True)
    text(d, (M + 24, y + 46), "세탁 25kg · 건조 18kg · 2026년형 · 기본 트림 · 화이트", 25, INK, R - 20, bold=True)

    y += 120
    for i, ln in enumerate(wrap(d, "주의 — '69분'은 A 트림(WD90H25AH) 기준입니다. 이 제품(B 트림)의 쾌속 코스는 89분입니다.", 20, R - M)):
        text(d, (M, y + i * 28), ln, 20, WARN, R)

    brand(d, H, "삼성전자 뉴스룸(2026-03-26)·삼성닷컴 사양 기준")
    out = os.path.join(IMG, "bespoke-combo-modelcode.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 3 · 세 모델 차이
def figure_dry():
    H = 1180
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "같은 25kg, 다른 세 모델 · 쿠팡 표시가 (2026-12-04)", 23, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "134만 원은", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "무엇의 값인가", 52, INK, R + 40, bold=True)
    text(d, (M, 238), "세탁 25kg는 같고, 건조 용량·화면·문 열림·쾌속 시간이 다릅니다", 20, SUB, R)

    colx = [M + 16, M + 336, M + 566, M + 796]
    y = 296
    d.rounded_rectangle([M, y, R, y + 86], radius=10, fill=INK)
    text(d, (colx[0], y + 30), "항목", 21, (196, 192, 184), bold=True)
    heads = [("WD80H25BH", "이 글 · 2,752,220원"), ("WD90H25BH", "3,299,990원"), ("WD90H25AH", "4,099,000원")]
    for i, (nm, pr) in enumerate(heads):
        text(d, (colx[i + 1], y + 14), nm, 21, PAPER, bold=True)
        text(d, (colx[i + 1], y + 46), pr, 16, (176, 172, 164))
    y += 86

    rows = [
        ("건조 용량", "18kg", "20kg", "20kg"),
        ("쾌속 코스", "89분", "89분", "69분"),
        ("건조 방식", "인버터 히트펌프", "인버터 히트펌프", "히트펌프+부스터"),
        ("건조 정격", "1,000W", "1,000W", "1,700W"),
        ("화면", "2.8형 + 다이얼", "7형 LCD", "7형 LCD"),
        ("오토 오픈 도어+", "없음", "없음", "있음"),
        ("음성(빅스비)", "없음", "있음", "있음"),
    ]
    for i, (k, a, b, c) in enumerate(rows):
        rh = 62
        if i == 0:
            d.rounded_rectangle([M, y, R, y + rh], radius=0, fill=TINT)
        elif i % 2 == 0:
            d.rectangle([M, y, R, y + rh], fill=(247, 244, 238))
        text(d, (colx[0], y + 18), k, 20, INK, colx[1] - 12, bold=True)
        vals = [a, b, c]
        for j, v in enumerate(vals):
            col = ACCENT if v.startswith("없음") else INK
            if k == "쾌속 코스" and v == "69분":
                col = GOOD
            text(d, (colx[j + 1], y + 18), v, 19, col, (colx[j + 2] - 11 if j < 2 else R), bold=(j == 0))
        y += rh

    d.rounded_rectangle([M, y, R, y + 26], radius=0, fill=PAPER)
    d.rounded_rectangle([M, y, R, y + 150], radius=14, fill=BLUE_BG)
    text(d, (M + 24, y + 16), "고르는 기준", 21, BLUE, R - 20, bold=True)
    for i, ln in enumerate(wrap(d, "'69분'이 필요하면 A 트림(409만 9천). 건조 20kg·7형이면 B 트림(329만 9,990). 세탁 25kg와 값이면 이 글의 제품(275만 2,220).", 20, R - M - 48)):
        text(d, (M + 24, y + 52 + i * 28), ln, 20, (34, 48, 92), R - 20)

    brand(d, H, "쿠팡 검색 결과·삼성닷컴 사양 (2026-12-04)")
    out = os.path.join(IMG, "bespoke-combo-dry.png")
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

    text(d, (72, 74), "삼성 비스포크 AI 콤보 2026 · 25/18kg", 26, (232, 128, 96), bold=True)
    text(d, (70, 132), "같은 25kg인데", 76, PAPER, 1010, bold=True)
    text(d, (70, 228), "100만 원 차이", 76, PAPER, 1010, bold=True)
    text(d, (70, 324), "모델코드부터 확인", 60, PAPER, 1010, bold=True)
    text(d, (72, 418), "WD80H25BHW · 25kg/18kg · 1등급 · 2026년 3월", 25, SUB, 1000)

    lines = [
        ("319만 9천 → 275만 2,220원", "와우쿠폰·KB국민카드 조건 · 기본 314만 9천"),
        ("20kg 건조 모델은 329만 9,990원", "건조 2kg·7형 화면에 54만 7,770원"),
        ("쿠팡 5.0 · 상품평 263건", "같은 모델 다른 판매처 358만 3,360원도"),
    ]
    cy = 486
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 33), note, 21, (168, 166, 160), 1010)
        cy += 84

    card = (1100, 150, 1536, 640)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((380, 420), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-bespoke-combo-2026.png")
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

    text(d, (64, 58), "쿠팡 · 삼성 비스포크 AI 콤보 2026 (25/18kg)", 22, (232, 128, 96), bold=True)
    text(d, (62, 104), "같은 25kg인데", 50, PAPER, 760, bold=True)
    text(d, (62, 166), "100만 원 차이", 50, PAPER, 760, bold=True)
    text(d, (62, 228), "모델코드부터 확인", 40, PAPER, 780, bold=True)
    text(d, (64, 312), "WD80H25BHW · 275만 2,220원 · 25kg/18kg · 1등급", 20, SUB, 720)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["정가 319만 9천", "최대 275만 2,220", "상품평 263건 5.0"]
    cx = 64
    for c in chips:
        wd = tw(d, c, 21)
        d.rounded_rectangle([cx, 384, cx + wd + 44, 432], radius=24, outline=(255, 255, 255, 55), width=2)
        d.text((cx + 22, 396), c, font=f(21), fill=(228, 224, 216))
        cx += wd + 60

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-bespoke-combo-2026.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    white = product_photo()
    figure_price()
    figure_modelcode()
    figure_dry()
    thumb_card(white)
    og_card(white)
