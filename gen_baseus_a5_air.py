#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baseus A5 Air 무선 청소기 글의 도해 2장 + 썸네일 + OG 카드 + 대표 사진.

본문 figure 는 폭 600px 로 표시되므로 1080px 캔버스에 글자를 크게 잡았다
(표시 배율 0.55 → 본문 28px 는 화면에서 약 15px).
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
ACCENT = (226, 80, 43)
SUB = (122, 124, 130)
LINE = (206, 200, 188)
CARD = (255, 255, 255)
WARN = (150, 60, 30)
WARN_BG = (247, 233, 226)
TINT = (241, 237, 229)
GOOD = (32, 92, 70)
GOOD_BG = (231, 240, 235)
BLUE = (38, 74, 116)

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


# ---------------------------------------------------------------- 도해 1: 가격 구조
def figure_price():
    H = 1430
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "Baseus A5 Air · 4만 7,767원의 구조", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "42% 할인은 진짜입니다.", 48, INK, R + 30, bold=True)
    text(d, (M - 2, 156), "다만 코드는 이미 끝났습니다", 48, INK, R + 30, bold=True)
    text(d, (M, 226), "2026년 11월 29일 밤, 결제 화면에서 공용 코드 8종을 직접 넣어 본 결과", 23, SUB, R)

    # 정가 → 할인가 카드
    y = 282
    d.rounded_rectangle([M, y, R, y + 210], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 24), "정가", 22, SUB)
    strikew = text(d, (M + 30, y + 58), "₩82,937", 44, SUB, bold=True)
    d.line([(M + 28, y + 84), (M + 28 + strikew + 4, y + 84)], fill=SUB, width=3)
    text(d, (M + 30, y + 126), "판매 페이지 표시가 · 42% 할인", 21, SUB)

    text(d, (M + 470, y + 18), "블프 할인가", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "₩47,767", font=f(76, True), fill=GOOD)
    text(d, (M + 472, y + 148), "−₩35,170 (42.4%)", 26, GOOD, bold=True)

    # 실제로 되는 수단
    y2 = y + 240
    text(d, (M, y2), "지금 실제로 되는 것", 26, INK, R, bold=True)
    rows = [
        ("상품 자체 할인", "₩47,767", "적용됨 · 12/3 23:59 행사 종료 표기", GOOD, GOOD_BG),
        ("2개 묶음 3%", "₩92,668", "개당 ₩46,334 · 1인 3개까지", GOOD, GOOD_BG),
        ("결제수단 할인", "최대 ₩8,000", "상품 합계 10만 원 이상 · 토스페이/네이버페이", BLUE, TINT),
        ("블프 공용 코드 8종", "₩0", "전부 \"fully claimed\" (수량 소진)", WARN, WARN_BG),
    ]
    ry = y2 + 52
    for label, val, note, col, bg in rows:
        d.rounded_rectangle([M, ry, R, ry + 96], radius=12, fill=bg)
        text(d, (M + 26, ry + 16), label, 24, INK, 520, bold=True)
        text(d, (M + 26, ry + 54), note, 19, col if bg != TINT else SUB, 620, tag=label)
        d.text((R - 26, ry + 18), val, font=f(30, True), fill=col, anchor="ra")
        ry += 110

    # 문턱 계산
    cy = ry + 6
    d.rounded_rectangle([M, cy, R, cy + 156], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 28, cy + 18), "10만 원 문턱까지 얼마나 남았나", 23, SUB)
    text(d, (M + 28, cy + 56), "1개 47,767원 · 2개 92,668원 → 둘 다 100,000원 미달", 25, INK, R - 28, bold=True)
    text(d, (M + 28, cy + 100), "2개 + 다른 상품 7,332원 이상을 담아야 토스·네이버페이 할인이 뜹니다.", 21, SUB, R - 28)

    fy = cy + 180
    fy = para(d, (M, fy), "공용 코드(GONG03·GONG08·GONG13·POUT13·SUKR03 등)는 11월 29일 밤 결제 화면에서 모두 수량 소진 상태였습니다. 코드 재고는 다시 풀릴 수 있으니 결제 때 한 번 넣어 보고, 안 되면 위 세 가지로 계산하십시오.", 20, SUB, R - M, 1.5, tag="foot1")
    para(d, (M, fy + 6), "결제수단 할인의 문턱이 '쿠폰 적용 후 금액' 기준인지는 화면만으로 확정하지 못했습니다. 결제창에 뜨는 금액이 기준입니다.", 20, WARN, R - M, 1.5, tag="foot2")

    brand(d, H, "판매 페이지 · 결제 화면 확인 (2026-11-29)")
    out = os.path.join(IMG, "baseus-a5-air-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2: 되는 일 / 안 되는 일
def figure_limits():
    H = 1375
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "Baseus A5 Air · 스펙과 한계", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "무엇이 되고,", 50, INK, R + 30, bold=True)
    text(d, (M - 2, 156), "무엇이 안 되는가", 50, INK, R + 30, bold=True)
    text(d, (M, 228), "12,000Pa·90W는 '차량용 미니 청소기'의 중간값입니다. 가정용 메인 청소기와는 다른 급입니다", 22, SUB, R)

    # 스펙 스트립
    specs = [("90W", "최대 출력"), ("12,000Pa", "흡입력"), ("25분", "에코 모드"), ("2.5시간", "USB-C 충전"), ("0.75kg", "무게")]
    sy = 288
    cw = (R - M - 4 * 14) // 5
    for i, (v, k) in enumerate(specs):
        x = M + i * (cw + 14)
        d.rounded_rectangle([x, sy, x + cw, sy + 118], radius=12, fill=CARD, outline=LINE, width=2)
        d.text((x + 20, sy + 20), v, font=f(34, True), fill=INK)
        text(d, (x + 22, sy + 76), k, 19, SUB, x + cw - 12)

    # 두 칼럼
    y = sy + 150
    cw2 = (R - M - 28) // 2
    cols = [
        ("되는 일", GOOD, GOOD_BG, [
            "차량 매트·시트 틈의 모래와 먼지",
            "컵홀더·콘솔·에어컨 송풍구 주변",
            "책상·키보드·서랍의 가벼운 먼지",
            "걸레받이·창틀처럼 큰 청소기가 못 드는 곳",
            "에어매트·튜브의 공기를 빼 보관",
        ]),
        ("기대하면 안 되는 일", WARN, WARN_BG, [
            "집 전체 바닥 청소 (가정용 메인 대용)",
            "두꺼운 카펫 깊숙한 먼지",
            "물·젖은 먼지 흡입 (건식 전용)",
            "반려동물 털이 넓게 깔린 공간",
            "송풍(에어 더스터) — 이 모델 설명에 없음",
        ]),
    ]
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, y, x + cw2, y + 372], radius=16, fill=bg)
        d.rectangle([x, y, x + cw2, y + 8], fill=col)
        text(d, (x + 24, y + 28), head, 26, col, x + cw2 - 20, bold=True)
        iy = y + 82
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 21, INK, cw2 - 74, 1.32, tag=it) + 12
        _ = iy

    # 후기 키워드 막대
    ky = y + 400
    text(d, (M, ky), "후기 384건의 키워드 — 흡입력 평가는 갈립니다", 25, INK, R, bold=True)
    bars = [
        ("기대보다 약한 흡입력", 11, WARN),
        ("강한 흡입력 (2개 키워드 합)", 18, GOOD),
        ("성능 좋음", 11, BLUE),
        ("훌륭함", 16, BLUE),
    ]
    bx = M + 400
    bmax = R - bx - 90
    by = ky + 54
    for label, val, col in bars:
        text(d, (M, by + 6), label, 20, INK, bx - 14, tag=label)
        bw = int(bmax * val / 18)
        d.rounded_rectangle([bx, by, bx + bw, by + 32], radius=7, fill=col)
        d.text((bx + bw + 14, by + 2), str(val), font=f(22, True), fill=col)
        by += 54

    fy = by + 14
    fy = para(d, (M, fy), "같은 화면에 16,000Pa(₩83,572)·21kPa(₩67,200) 제품이 함께 떠 있고, '998,000PA'를 내건 2만 원대 제품도 있습니다. 표기 단위가 제각각이라 Pa 숫자만으로 순위를 매기기는 어렵습니다.", 19, SUB, R - M, 1.5, tag="foot1")
    para(d, (M, fy + 4), "이 글은 12,000Pa를 '차량 틈새·가벼운 먼지에 충분한 급'으로만 판단했습니다.", 19, WARN, R - M, 1.5, tag="foot2")

    brand(d, H, "판매 페이지 스펙 · 후기 키워드 (2026-11-29)")
    out = os.path.join(IMG, "baseus-a5-air-limits.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/ali-bf-3.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "baseus-a5-air.jpg")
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

    text(d, (72, 78), "차량용 무선청소기 · 47,767원 · 후기 384건", 26, ACCENT, bold=True)
    text(d, (70, 150), "42% 할인은 진짜,", 84, PAPER, 1010, bold=True)
    text(d, (70, 250), "블프 코드는 이미 끝", 84, PAPER, 1010, bold=True)
    text(d, (72, 380), "Baseus A5 Air · 90W·12,000Pa·0.75kg·최대 25분", 28, SUB, 1010)

    lines = [
        ("정가 82,937 → 47,767원, 12/5~10 도착", "2개는 3% 더, 92,668원"),
        ("KC 인증 표기는 없습니다 (CE만)", "판매자가 인증 정보를 제공하지 않습니다"),
        ("후기 11건 '기대보다 약한 흡입력'", "차량 틈새·책상용, 가정 메인은 무리"),
    ]
    cy = 458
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

    out = os.path.join(IMG, "thumb-baseus-a5-air.png")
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

    text(d, (64, 58), "알리 · 차량용 무선청소기", 23, ACCENT, bold=True)
    text(d, (62, 104), "42% 할인은 진짜,", 52, PAPER, 760, bold=True)
    text(d, (62, 168), "블프 코드는 이미 끝", 52, PAPER, 760, bold=True)
    text(d, (64, 244), "Baseus A5 Air · 47,767원 · 90W·12,000Pa·0.75kg", 23, SUB, 740)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["KC 표기 없음", "후기 11건 '약한 흡입력'", "12/5~10 도착"]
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

    out = os.path.join(OG, "og-baseus-a5-air.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    product_photo()
    figure_price()
    figure_limits()
    photo = Image.open(os.path.join(IMG, "baseus-a5-air.jpg")).convert("RGB")
    thumb_card(photo)
    og_card(photo)
