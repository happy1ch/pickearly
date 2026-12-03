#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""S80 Pro 휴대용 AI 번역기 글의 도해 2장 + 대표 사진 + 썸네일 + OG 카드."""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (22, 24, 29)
PAPER = (251, 249, 245)
ACCENT = (226, 70, 45)
ACCENT_D = (168, 44, 26)
SUB = (120, 122, 129)
LINE = (207, 202, 191)
CARD = (255, 255, 255)
WARN = (154, 52, 28)
WARN_BG = (248, 233, 226)
TINT = (247, 238, 233)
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


# ---------------------------------------------------------------- 도해 1
def figure_price():
    H = 1290
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "알리 · S80 Pro AI 번역기 · 4만 6,903원", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "5만 3,877원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "4만 6,903원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 3일 오전, 알리익스프레스 상품 페이지(1005009966073464)에서 확인", 22, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 220], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가", 22, SUB)
    sw = text(d, (M + 30, y + 56), "₩53,877", 44, SUB, bold=True)
    d.line([(M + 28, y + 88), (M + 28 + sw + 4, y + 88)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "Choice 한정딜", 22, ACCENT, bold=True)
    text(d, (M + 30, y + 148), "색상 S80Pro 단일", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 48), "₩46,903", font=f(72, True), fill=GOOD)
    text(d, (M + 472, y + 142), "−₩6,974 · 배송비 0원", 27, GOOD, bold=True)
    text(d, (M + 472, y + 180), "5만 원 아래 — 화면·카메라가 있는 값", 20, SUB)

    rows = [
        ("배송", "12/7~9", "무료배송 · CJLogistics / Korea ePOST", GOOD, GOOD_BG),
        ("한도", "1인 3개", "이 가격에 살 수 있는 수량이 정해져 있습니다", WARN, WARN_BG),
        ("판매", "800+", "유사 상품 합산 수치 · 판매자 평점 92.7%", SUB, TINT),
        ("후기", "4.6 (188)", "5★ 151 · 4★ 18 · 3★ 3 · 2★ 7 · 1★ 9", SUB, TINT),
    ]
    ry = y + 244
    for label, value, note, col, bg in rows:
        d.rounded_rectangle([M, ry, R, ry + 100], radius=12, fill=bg)
        text(d, (M + 26, ry + 14), label, 21, col, bold=True)
        vw = text(d, (M + 26, ry + 44), value, 27, INK, bold=True)
        text(d, (M + 44 + max(vw, 150), ry + 48), note, 20, SUB, R - 26)
        ry += 112

    d.rounded_rectangle([M, ry, R, ry + 176], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 26, ry + 14), "같은 화면, 화면·카메라가 있는 138개 언어대", 22, INK, bold=True)
    comp = [
        ("S80 Pro (이 글)", "46,903", "4.6"),
        ("Touch 148+", "48,100", "4.9"),
        ("S85PRO", "55,900", "4.9"),
        ("Z2", "57,200", "4.9"),
        ("ChatGPT 138", "57,700", "4.8"),
        ("Z8", "60,200", "4.9"),
    ]
    cx = M + 22
    step = (R - M - 40) // 6
    for name, price, rate in comp:
        d.text((cx, ry + 54), name, font=f(17), fill=SUB)
        col = GOOD if name.startswith("S80") else INK
        d.text((cx, ry + 84), "₩" + price, font=f(24, True), fill=col)
        d.text((cx, ry + 124), "★ " + rate, font=f(18), fill=SUB)
        cx += step

    brand(d, H, "알리익스프레스 상품·추천 카드 (2026-12-03)")
    out = os.path.join(IMG, "s80pro-translator-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2
def figure_limits():
    H = 1330
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "S80 Pro · 되는 일과, 3회의 벽", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "138개 언어를 번역하지만", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "ChatGPT는 하루 3번입니다", 46, INK, R + 40, bold=True)

    stats = [("138", "온라인 언어"), ("19", "오프라인 언어"), ("74", "사진 번역(온라인)"), ("3회", "ChatGPT 무료")]
    sy = 230
    bw = (R - M - 3 * 16) // 4
    for i, (big, small) in enumerate(stats):
        x = M + i * (bw + 16)
        d.rounded_rectangle([x, sy, x + bw, sy + 122], radius=12, fill=CARD, outline=LINE, width=2)
        col = WARN if big == "3회" else INK
        text(d, (x + 18, sy + 22), big, 40, col, x + bw - 10, bold=True)
        text(d, (x + 18, sy + 78), small, 19, SUB, x + bw - 10)

    cols = [
        ("되는 것", GOOD, GOOD_BG, [
            "말하면 바로 번역 — 실시간 음성 통역",
            "3.0인치 터치스크린에 원문·번역문을 함께 표시",
            "5MP 카메라로 메뉴·안내문을 찍어 사진 번역",
            "단체 대화 최대 117명이 한 기기로",
            "녹음·음악·환율 25종 계산 — 보조 기능까지",
        ]),
        ("확인할 것", WARN, WARN_BG, [
            "ChatGPT 3.5는 하루 3회까지 무료, 그 이상은 유료",
            "KC 인증 ‘미제공’ — 국내 A/S 창구가 없습니다",
            "오프라인은 19개 언어만 (사진은 40개 언어)",
            "안드로이드 5.1 · MTK6582 — 10년 전 사양의 칩",
            "1500mAh · 충전 2시간 · 대기 10일",
        ]),
    ]
    cy = sy + 148
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 452], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 28), head, 27, col, x + cw2 - 20, bold=True)
        iy = cy + 86
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 21, INK, cw2 - 74, 1.34, tag=it) + 14

    # ChatGPT 경고
    wy = cy + 480
    d.rounded_rectangle([M, wy, R, wy + 118], radius=12, fill=WARN_BG)
    text(d, (M + 24, wy + 14), "구매자들이 가장 많이 지적한 것 — ‘오프라인은 제한적’", 23, WARN, R - 24, bold=True)
    para(d, (M + 24, wy + 52), "후기 키워드 ‘limited offline capabilities’ 8건. 오프라인 19개 언어로는 간단한 대화만 되고, 메뉴·안내문처럼 맥락이 필요한 번역은 Wi-Fi가 있을 때 낫습니다.", 20, SUB, R - 24, 1.4, tag="warn")

    by = wy + 142
    text(d, (M, by), "상자에 들어 있는 것 · 본체 116.6 × 50 × 12.6mm", 23, INK, R, bold=True)
    d.rounded_rectangle([M, by + 40, R, by + 132], radius=12, fill=CARD, outline=LINE, width=2)
    items = [("본체", "S80 Pro (그레이)"), ("동봉", "USB-C · 목걸이 줄"), ("설명서", "영문 매뉴얼"), ("보증", "알리 무료 반품")]
    ix = M + 26
    for name, val in items:
        d.text((ix, by + 58), name, font=f(19), fill=SUB)
        d.text((ix, by + 88), val, font=f(20, True), fill=INK)
        ix += 221

    para(d, (M, by + 148), "같은 값이면 화면이 3.1인치인 Z2(57,200원)·Z8(60,200원)이 낫습니다. 이 제품은 ‘5만 원 아래’에서 화면과 카메라를 함께 갖는 쪽에 서 있습니다.", 20, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "알리 상품 설명·후기 (2026-12-03)")
    out = os.path.join(IMG, "s80pro-translator-limits.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/s80pro-hero.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "s80pro-translator.jpg")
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

    text(d, (72, 78), "알리 · S80 Pro AI 번역기 · 5만 원 아래", 26, ACCENT, bold=True)
    text(d, (70, 146), "주머니 속 통역사", 78, PAPER, 1010, bold=True)
    text(d, (70, 234), "138개 언어,", 78, PAPER, 1010, bold=True)
    text(d, (70, 322), "5만 원 아래", 78, PAPER, 1010, bold=True)
    text(d, (72, 428), "3.0인치 터치 · 5MP 사진번역 · 19개 오프라인", 26, SUB, 1010)

    lines = [
        ("46,903원 · 배송비 0원", "12월 7~9일 도착 · 1인 3개"),
        ("800+ 판매 · 4.6점 (188건)", "한국어 후기 32건에서 확인"),
        ("ChatGPT는 하루 3회 무료", "그 이상은 유료 — 본문에서 정리"),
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

    out = os.path.join(IMG, "thumb-s80pro-translator.png")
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

    text(d, (64, 58), "알리 · 휴대용 AI 번역기", 23, ACCENT, bold=True)
    text(d, (62, 104), "주머니 속 통역사", 52, PAPER, 760, bold=True)
    text(d, (62, 168), "138개 언어, 4만 6,903원", 52, PAPER, 760, bold=True)
    text(d, (64, 244), "S80 Pro · 3.0인치 · 5MP 사진번역 · 19개 오프라인 · ChatGPT 3회", 22, SUB, 740)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["₩46,903", "배송 12/7~9", "4.6점 · 188건", "무료 반품"]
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

    out = os.path.join(OG, "og-s80pro-translator.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    product_photo()
    figure_price()
    figure_limits()
    photo = Image.open(os.path.join(IMG, "s80pro-translator.jpg")).convert("RGB")
    thumb_card(photo)
    og_card(photo)
