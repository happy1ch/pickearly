#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tuya 8-in-1 공기질 측정기 글의 도해 2장 + 썸네일 + OG 카드 + 대표 사진 정리.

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
ACCENT = (226, 80, 43)
SUB = (122, 124, 130)
LINE = (206, 200, 188)
CARD = (255, 255, 255)
WARN = (150, 60, 30)
WARN_BG = (247, 233, 226)
GOOD = (32, 92, 70)
GOOD_BG = (231, 240, 235)
TINT = (241, 237, 229)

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
def figure_ppm():
    H = 1500
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "TUYA 8 IN 1 · 숫자를 읽는 법", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "400은 바깥 공기,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "1,000은 환기 신호", 50, INK, R + 40, bold=True)

    # ---------------------------------------------------------- CO2 눈금
    y0 = 262
    d.rounded_rectangle([M, y0, R, y0 + 560], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y0 + 22), "CO2 (이산화탄소) — ppm", 28, INK, R - 30, bold=True)
    text(d, (M + 30, y0 + 62), "이 기기의 측정 범위는 400~5,000ppm, 오차는 ±(50 + 측정값의 5%)ppm입니다.", 20, SUB, R - 30)

    bx0, bx1 = M + 30, R - 30
    by = y0 + 156

    def px(v):
        return bx0 + (bx1 - bx0) * (v - 400) / (5000 - 400)

    d.rounded_rectangle([bx0, by, bx1, by + 26], radius=13, fill=(236, 231, 221))
    for a, b, col in [(400, 1000, (150, 200, 175)), (1000, 2000, (232, 196, 130)), (2000, 5000, (216, 142, 118))]:
        d.rectangle([px(a), by, px(b), by + 26], fill=col)

    marks = [(400, "400", INK), (1000, "1,000", INK), (2000, "2,000", INK), (5000, "5,000", INK)]
    for v, lab, col in marks:
        x = px(v)
        d.line([(x, by - 12), (x, by + 40)], fill=(70, 70, 74), width=3)
        lw = tw(d, lab, 30, True)
        tx = min(max(x - lw / 2, bx0), bx1 - lw)
        text(d, (tx, by - 58), lab, 30, col, bold=True)

    # 기준선 설명 (두 줄로 엇갈리게 — 좁은 구간에서 겹치지 않게)
    text(d, (bx0, by + 52), "야외 공기", 20, GOOD, bx1, bold=True)
    x1k = px(1000)
    w1 = tw(d, "환기 기준선", 20, True)
    text(d, (x1k - w1 / 2, by + 84), "환기 기준선", 20, (150, 110, 30), bold=True)
    x2k = px(2000)
    w2 = tw(d, "졸음·두통", 20, True)
    text(d, (x2k - w2 / 2, by + 52), "졸음·두통", 20, WARN, bold=True)
    w5 = tw(d, "기기 상한", 20, True)
    text(d, (bx1 - w5, by + 52), "기기 상한", 20, SUB, bold=True)

    rows = [
        ("창문을 열면", "400~450ppm 근처로 내려옵니다. 야외와 같아졌다는 뜻입니다.", GOOD_BG, GOOD),
        ("1,000ppm을 넘으면", "국내 다중이용시설·교실 실내공기질 기준선입니다. 환기할 때입니다.", (247, 241, 226), (150, 110, 30)),
        ("2,000ppm을 넘으면", "졸음과 집중력 저하가 나타나는 구간. 난로를 켠 밀폐된 방이 여기로 갑니다.", WARN_BG, WARN),
    ]
    ry = by + 118
    for head, body, bg, col in rows:
        d.rounded_rectangle([M + 26, ry, R - 26, ry + 82], radius=10, fill=bg)
        text(d, (M + 46, ry + 14), head, 23, col, R - 60, bold=True)
        text(d, (M + 46, ry + 46), body, 19, (90, 80, 74), R - 46)
        ry += 92

    # ---------------------------------------------------------- 미세먼지 표
    ty = y0 + 590
    d.rounded_rectangle([M, ty, R, ty + 350], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, ty + 22), "미세먼지 — μg/m³ (환경부 예보 등급 기준)", 26, INK, R - 30, bold=True)
    cols = [(M + 30, "등급"), (M + 300, "PM2.5"), (M + 590, "PM10")]
    hy = ty + 78
    for cx, lab in cols:
        text(d, (cx, hy), lab, 21, SUB)
    d.line([(M + 24, hy + 32), (R - 24, hy + 32)], fill=LINE, width=2)
    grades = [
        ("좋음", "0~15", "0~30", (110, 180, 140)),
        ("보통", "16~35", "31~80", (222, 178, 70)),
        ("나쁨", "36~75", "81~150", (214, 120, 80)),
        ("매우나쁨", "76 이상", "151 이상", (176, 70, 70)),
    ]
    for n, (g, p25, p10, col) in enumerate(grades):
        ry = hy + 40 + n * 50
        d.rounded_rectangle([M + 26, ry + 7, M + 44, ry + 25], radius=4, fill=col)
        text(d, (M + 58, ry), g, 26, INK, M + 290, bold=True)
        text(d, (M + 300, ry + 2), p25, 25, INK, M + 570)
        text(d, (M + 590, ry + 2), p10, 25, INK, R - 30)
        if n < 3:
            d.line([(M + 24, ry + 42), (R - 24, ry + 42)], fill=(234, 229, 219), width=1)
    text(d, (M + 30, ty + 312), "실외 예보 기준입니다. 실내 값은 창문·조리·청소에 따라 달라집니다.", 19, SUB, R - 30)

    # ---------------------------------------------------------- 주의 상자
    wy = ty + 378
    d.rounded_rectangle([M, wy, R, wy + 168], radius=16, fill=WARN_BG)
    text(d, (M + 30, wy + 20), "이 기기가 재지 않는 것", 24, ACCENT, R - 30, bold=True)
    yy = wy + 58
    for ln in [
        "일산화탄소(CO)가 없습니다. 난로·보일러의 불완전 연소를 보는 값은 CO이고, 이 제품은 CO2입니다.",
        "HCHO·TVOC는 mg/m³ 소수점 셋째 자리까지 나오지만, 절대값보다 같은 자리의 변화를 보십시오.",
    ]:
        yy = para(d, (M + 30, yy), "· " + ln, 20, WARN, R - 60, 1.42)

    brand(d, H, "알리 상품 페이지 기준 (2026-11-30)")

    out = os.path.join(IMG, "tuya-8in1-air-quality-ppm.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2
def figure_usage():
    uses = [
        ("01", "난로·벽난로 옆", "등유난로를 켜면 CO2가 2,000을 넘습니다. 환기 전후를 눈으로 비교하는 자리입니다."),
        ("02", "자는 방", "문 닫고 8시간이면 CO2가 가장 크게 오릅니다. 아침 숫자가 그 밤의 공기입니다."),
        ("03", "주방", "가스레인지를 켜면 CO2와 미세먼지가 같이 올라갑니다. 조리 중 잠깐 옆에 둡니다."),
        ("04", "서재·사무실", "사람이 여럿 모이는 방의 환기 타이밍. 앱 기록으로 남길 수 있습니다."),
    ]
    traps = [
        ("공용 할인코드는 소진", "GONG08 등은 오늘도 실패합니다. 그래도 코드 없이 ₩44,706이 적용되고, 행사는 12/3 23:59에 끝납니다."),
        ("KC 인증 표기가 없습니다", "후면은 CE·FC·PSE·RoHS입니다. 개인 사용은 무방하나 재판매·양도는 걸립니다."),
        ("와이파이 2.4GHz 전용", "공유기의 5GHz만 켜 두면 붙지 않습니다. 2.4GHz 대역이 켜져 있는지 먼저 확인하십시오."),
        ("배터리는 350mAh", "3점 후기 2건이 '배터리가 빨리 준다'고 적었습니다. USB-C 상시 전원이 정상 사용법입니다."),
        ("평점 4.9는 유사 상품 합산", "페이지에 '이 판매자 501건 / 전체 487건'이 병기됩니다. 같은 제품 타 판매처는 4.6(501), ₩51,600입니다."),
        ("정확도는 소비자용", "CO2 ±(50+5%)ppm, PM ±10%. 환기 판단에는 충분하고 계측기 대체는 아닙니다."),
    ]

    # ---- 1패스: 높이 계산 (본문 폭 기준 줄 수)
    scratch = Image.new("RGB", (W, 10), PAPER)
    ds = ImageDraw.Draw(scratch)
    bodyw = R - M - 90
    trap_h = []
    for head, body in traps:
        lines = wrap(ds, body, 19, bodyw)
        trap_h.append(30 + len(lines) * 26 + 14)

    y_cards = 300
    cards_h = len(uses) * 130
    box_top = y_cards + cards_h + 6
    box_h = 72 + sum(trap_h) + 18
    H = box_top + box_h + 96

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "TUYA 8 IN 1 · 두는 자리와 조건", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "난로 옆에 두고,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "콘센트에 꽂아 둡니다", 50, INK, R + 40, bold=True)

    y = 248
    text(d, (M, y), "이렇게 씁니다", 30, INK, R, bold=True)
    y = y_cards
    for num, head, body in uses:
        d.rounded_rectangle([M, y, R, y + 118], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 24, y + 26), num, 26, ACCENT, M + 82, bold=True)
        text(d, (M + 84, y + 22), head, 27, INK, R - 20, bold=True)
        para(d, (M + 84, y + 64), body, 20, SUB, bodyw, 1.35)
        y += 130

    d.rounded_rectangle([M, box_top, R, box_top + box_h], radius=16, fill=WARN_BG)
    text(d, (M + 30, box_top + 22), "사기 전에 걸리는 지점", 28, ACCENT, R - 30, bold=True)
    yy = box_top + 74
    for i, (head, body) in enumerate(traps):
        text(d, (M + 30, yy), "· " + head, 23, WARN, R - 30, bold=True, tag=head)
        yy = para(d, (M + 44, yy + 30), body, 19, (120, 52, 30), bodyw, 1.34)
        yy += 6
        if i < len(traps) - 1:
            d.line([(M + 30, yy - 2), (R - 30, yy - 2)], fill=(226, 208, 196), width=1)
            yy += 6
    print("  box bottom", box_top + box_h, "content end", yy, "H", H)

    brand(d, H, "알리 상품 페이지·리뷰·주문확인 화면 기준 (2026-11-30)")

    out = os.path.join(IMG, "tuya-8in1-air-quality-usage.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/ali-cand-1.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "tuya-8in1-air-quality.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)
    return im


# ---------------------------------------------------------------- 썸네일
def thumb_card(photo):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=ACCENT)

    text(d, (72, 76), "알리 · 겨울 실내공기 · ₩44,706 · 후기 487건", 26, ACCENT, bold=True)
    text(d, (70, 146), "4만 4천 원 8종", 84, PAPER, bold=True)
    text(d, (70, 250), "공기질 측정기", 84, PAPER, 1010, bold=True)
    text(d, (72, 384), "CO2·PM1.0·PM2.5·PM10·HCHO·TVOC·온습도 · NDIR 센서 · Tuya 앱", 26, SUB, 1010)

    lines = [
        ("등유난로 켜면 CO2 2,000 초과", "환기하면 500 아래로 — 후기가 같은 장면을 말합니다"),
        ("10만 원이 4만 4천 원", "공용 코드 소진, 그래도 코드 없이 이 값 (12/3 종료)"),
        ("KC 표기 없음·2.4GHz·USB-C", "사기 전 확인할 네 가지는 본문에 정리했습니다"),
    ]
    cy = 470
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 34), note, 22, (168, 166, 160), 1010)
        cy += 88

    card = (1090, 150, 1526, 700)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((400, 400), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-tuya-8in1-air-quality.png")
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

    text(d, (64, 58), "알리 · 겨울 실내공기", 23, ACCENT, bold=True)
    text(d, (62, 104), "4만 4천 원 8종", 52, PAPER, 760, bold=True)
    text(d, (62, 168), "공기질 측정기", 52, PAPER, 760, bold=True)
    text(d, (62, 232), "CO2·미세먼지·포름알데히드", 30, (228, 224, 216), 760, bold=True)
    text(d, (64, 292), "Tuya WiFi 8 in 1 · NDIR CO2 · 앱 연동 · 무료배송", 22, SUB, 780)

    chips = ["₩44,706 (57%↓)", "3,000+ 판매 · 4.9", "1인 3개까지"]
    cx = 62
    for c in chips:
        wd = tw(d, c, 22)
        d.rounded_rectangle([cx, 356, cx + wd + 44, 406], radius=25, outline=(255, 255, 255, 55), width=2)
        d.text((cx + 22, 368), c, font=f(22), fill=(228, 224, 216))
        cx += wd + 44 + 18

    card = (872, 96, 1136, 360)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(64, h - 108), (116, h - 108)], fill=ACCENT, width=4)
    text(d, (130, h - 126), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 122), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 120), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-tuya-8in1-air-quality.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    photo = product_photo()
    figure_ppm()
    figure_usage()
    thumb_card(photo)
    og_card(photo)
