#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LG 퓨리케어 AI 오브제컬렉션 월핏(AS186LSAA) 글의 도해 2장 + 대표 사진 + 썸네일 + OG 카드."""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (22, 24, 29)
PAPER = (251, 249, 245)
ACCENT = (37, 71, 216)
ACCENT_D = (24, 48, 152)
SUB = (120, 122, 129)
LINE = (207, 202, 191)
CARD = (255, 255, 255)
WARN = (154, 52, 28)
WARN_BG = (248, 233, 226)
TINT = (237, 241, 251)
GOOD = (30, 92, 66)
GOOD_BG = (231, 241, 235)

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


def para(d, xy, s, sz, fill, maxw, lead=1.45, bold=False, tag=""):
    x, y = xy
    for line in wrap(d, s, sz, maxw, bold):
        text(d, (x, y), line, sz, fill, x + maxw, bold, tag)
        y += int(sz * lead)
    return y


def texture(d, w, h, alpha=7):
    for x in range(-h, w, 26):
        d.line([(x, h), (x + h, 0)], fill=(21, 23, 27, alpha), width=1)


def brand(d, h, note):
    d.line([(M, h - 66), (M + 52, h - 66)], fill=ACCENT, width=4)
    wm = text(d, (M + 64, h - 84), "PickEarly", 28, INK, bold=True)
    text(d, (M + 64 + wm + 18, h - 80), "얼리어답터 연구소", 22, SUB)
    d.text((R, h - 80), note, font=f(20), fill=SUB, anchor="ra")


# ---------------------------------------------------------------- 도해 1: 값의 구조
def figure_price():
    H = 1300
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "쿠팡 · LG 퓨리케어 월핏 (AS186LSAA)", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "87만 7,000원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "48만 9,000원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 3일 오전, 쿠팡 상품 페이지(9540605340)에서 직접 확인", 23, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 230], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가", 22, SUB)
    sw = text(d, (M + 30, y + 56), "877,000원", 46, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 116), "44% 할인", 24, ACCENT, bold=True)
    text(d, (M + 30, y + 152), "판매자 쿠팡(주) · 로켓설치", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 50), "489,000원", font=f(72, True), fill=GOOD)
    text(d, (M + 472, y + 146), "−388,000원 (44%)", 28, GOOD, bold=True)
    text(d, (M + 472, y + 186), "카테고리 쿠폰 50,000원 적용됨", 21, SUB)

    rows = [
        ("쿠폰", "50,000원", "화면에 ‘적용됨’으로 표시 · 결제 전 한 번 더 확인", GOOD, GOOD_BG),
        ("배송·설치", "0원", "로켓설치 — LG전자 기사 방문, 폐가전 무상 수거", GOOD, GOOD_BG),
        ("설치일", "12/16~1/3", "그 사이 날짜 중 지정 · 지금 주문하면 2주 뒤 설치", ACCENT_D, TINT),
        ("적립", "최대 4,890원", "쿠페이 머니 결제 시", SUB, TINT),
    ]
    ry = y + 254
    for label, value, note, col, bg in rows:
        d.rounded_rectangle([M, ry, R, ry + 104], radius=12, fill=bg)
        text(d, (M + 26, ry + 16), label, 21, col, bold=True)
        vw = text(d, (M + 26, ry + 46), value, 27, INK, bold=True)
        text(d, (M + 40 + max(vw, 150), ry + 50), note, 20, SUB, R - 26)
        ry += 118

    d.rounded_rectangle([M, ry, R, ry + 168], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 26, ry + 16), "같은 상품, 다른 판매자 3곳", 22, INK, bold=True)
    cols = [("쿠팡(주)", "489,000원", GOOD), ("올유원트", "698,000원", SUB), ("트윈스몰", "702,600원", SUB)]
    cx = M + 26
    for name, price, col in cols:
        d.text((cx, ry + 56), name, font=f(20), fill=SUB)
        d.text((cx, ry + 86), price, font=f(31, True), fill=col)
        cx += 310
    text(d, (M + 26, ry + 134), "판매자 평가는 쿠팡 98% · 올유원트 89% · 트윈스몰 82%", 19, SUB, R - 26)

    brand(d, H, "쿠팡 상품 페이지 · 다른 판매자 보기 (2026-12-03)")
    out = os.path.join(IMG, "puricare-wallfit-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2: 18cm와 조건
def figure_fit():
    H = 1310
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "LG 퓨리케어 AI 오브제컬렉션 월핏 · 59.4㎡", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "18cm 벽면 밀착,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "그 숫자와 조건", 50, INK, R + 40, bold=True)

    stats = [("180mm", "본체 두께"), ("10.1kg", "무게"), ("43W · 2등급", "소비전력"), ("23dB", "취침 모드")]
    sy = 246
    bw = (R - M - 3 * 16) // 4
    for i, (big, small) in enumerate(stats):
        x = M + i * (bw + 16)
        d.rounded_rectangle([x, sy, x + bw, sy + 124], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (x + 18, sy + 24), big, 28, INK, x + bw - 10, bold=True)
        text(d, (x + 18, sy + 78), small, 20, SUB, x + bw - 10)

    cols = [
        ("되는 것", GOOD, GOOD_BG, [
            "전면 흡입 · 위아래 토출 — 벽에 붙여도 바람이 나옵니다",
            "PM1.0(극초미세먼지) · 냄새 센서로 자동 운전",
            "AI 모드 — 오염도에 맞춰 세기와 전원을 제어",
            "ThinQ ‘절전’을 켜면 누적 소비전력 최대 30.5% 절감",
            "UV팬살균(UV-C) · 4단계 청정표시등 · 필터 알림",
        ]),
        ("확인할 것", WARN, WARN_BG, [
            "좌우 1m 간격 — LG 안내상 흡입·토출 공간이 필요합니다",
            "‘절전’은 ThinQ 앱에서 최초 1회 켜야 동작",
            "정품 ‘월핏 탈취청정 V2’ 필터여야 성능이 보장됩니다",
            "벽지·걸레받이·콘센트 위치 — 본체 560×540×180mm",
            "쿠팡 표기 제조국은 ‘한국·중국’, LG 공식은 ‘중국’",
        ]),
    ]
    cy = sy + 150
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 440], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 28), head, 27, col, x + cw2 - 20, bold=True)
        iy = cy + 86
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 21, INK, cw2 - 74, 1.34, tag=it) + 14

    # 같은 이름, 다른 품번
    vy = cy + 468
    text(d, (M, vy), "같은 ‘월핏’인데 품번마다 값이 다릅니다", 25, INK, R, bold=True)
    by = vy + 46
    d.rounded_rectangle([M, by, R, by + 200], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("AS186LSAA", "59.4㎡ · 스탠드", "489,000원", GOOD),
        ("AS185LGAA", "59.4㎡ · 스탠드 (다른 판매자)", "701,790원", SUB),
        ("AS186LSAAS", "59.4㎡ · 선반 키트 포함", "743,490원", SUB),
        ("AS356LSAA", "115㎡ · 스탠드", "840,000원", ACCENT_D),
    ]
    ry = by + 16
    for code, desc, price, col in rows:
        text(d, (M + 22, ry), code, 22, INK, bold=True)
        text(d, (M + 210, ry + 3), desc, 19, SUB, 640)
        d.text((R - 22, ry), price, font=f(23, True), fill=col, anchor="ra")
        ry += 42
    text(d, (M + 4, by + 208), "185와 186의 차이는 쿠팡 상품문의에서도 답을 받지 못했습니다 — 결제 전 품번을 보십시오", 18, WARN, R - 22)

    fy = by + 248
    para(d, (M, fy), "같은 값대 LG 360도 Hit 62㎡는 334,400원 — 이 제품은 ‘면적’이 아니라 ‘두께 18cm’에 값을 냅니다. 후기(2026-09-12)는 “조용하고 자리 차지 않는다”고 적었습니다.", 20, SUB, R - M, 1.5, tag="foot1")

    brand(d, H, "LG전자 제품 사양 · 쿠팡 상품 페이지 (2026-12-03)")
    out = os.path.join(IMG, "puricare-wallfit-fit.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/pc1.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "puricare-wallfit.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)


# ---------------------------------------------------------------- 썸네일
def thumb_card(photo):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=ACCENT)

    text(d, (72, 78), "쿠팡 · LG 퓨리케어 AI 월핏 · 48만 9,000원", 26, ACCENT, bold=True)
    text(d, (70, 146), "벽에 18cm만", 78, PAPER, 1010, bold=True)
    text(d, (70, 234), "내주고 산", 78, PAPER, 1010, bold=True)
    text(d, (70, 322), "59.4㎡ 공기청정기", 78, PAPER, 1010, bold=True)
    text(d, (72, 428), "AS186LSAA · 2등급 43W · 23dB · 로켓설치", 27, SUB, 1010)

    lines = [
        ("87만 7,000 → 48만 9,000원", "쿠폰 5만 원 · 배송·설치 0원"),
        ("다른 판매자는 69만~70만 원", "같은 상품, 21만 원 차이"),
        ("후기 15건 · 최고 평가 100%", "단, 판매자가 다른 후기 합산"),
    ]
    cy = 496
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 32), note, 22, (168, 166, 160), 1010)
        cy += 86

    card = (1100, 150, 1536, 700)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((400, 400), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-puricare-wallfit.png")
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

    text(d, (64, 58), "쿠팡 · LG 퓨리케어 AI 월핏", 23, ACCENT, bold=True)
    text(d, (62, 104), "벽에 18cm만 내주고 산", 50, PAPER, 760, bold=True)
    text(d, (62, 164), "59.4㎡ 공기청정기 48만 9천 원", 50, PAPER, 760, bold=True)
    text(d, (64, 240), "AS186LSAA · 877,000 → 489,000원 (44%) · 무료설치", 23, SUB, 740)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["59.4㎡ · 18평", "두께 180mm", "2등급 43W", "설치 12/16~1/3"]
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

    out = os.path.join(OG, "og-puricare-wallfit.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    product_photo()
    figure_price()
    figure_fit()
    photo = Image.open(os.path.join(IMG, "puricare-wallfit.jpg")).convert("RGB")
    thumb_card(photo)
    og_card(photo)
