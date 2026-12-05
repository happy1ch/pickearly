#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-05 두 편의 도해·썸네일·OG 카드.

1) 나비엔 숙면 DC 카본매트 EME510 (쿠팡)
2) Baseus PicoGo AC22 45W 보조배터리 (알리)
"""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")
SRC = "/workspace/downloads/pickearly-3"

INK = (22, 24, 29)
PAPER = (251, 249, 245)
SUB = (120, 122, 129)
LINE = (207, 202, 191)
CARD = (255, 255, 255)
WARN = (154, 52, 28)
WARN_BG = (248, 233, 226)
TINT = (237, 241, 251)
GOOD = (30, 92, 66)
GOOD_BG = (231, 241, 235)

COBALT = (37, 71, 216)
COBALT_D = (24, 48, 152)
CORAL = (245, 61, 31)
CORAL_D = (176, 40, 20)
CORAL_TINT = (252, 236, 232)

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


def brand(d, h, note, accent=COBALT):
    d.line([(M, h - 66), (M + 52, h - 66)], fill=accent, width=4)
    wm = text(d, (M + 64, h - 84), "PickEarly", 28, INK, bold=True)
    text(d, (M + 64 + wm + 18, h - 80), "얼리어답터 연구소", 22, SUB)
    d.text((R, h - 80), note, font=f(20), fill=SUB, anchor="ra")


def canvas(h):
    img = Image.new("RGB", (W, h), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, h)
    return img, d


def stat_row(d, y, stats, accent=COBALT):
    bw = (R - M - (len(stats) - 1) * 16) // len(stats)
    for i, (big, small) in enumerate(stats):
        x = M + i * (bw + 16)
        d.rounded_rectangle([x, y, x + bw, y + 124], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (x + 18, y + 26), big, 27, INK, x + bw - 12, bold=True)
        text(d, (x + 18, y + 78), small, 20, SUB, x + bw - 12)


# ---------------------------------------------------------------- 1-A 나비엔 가격
def nabien_price():
    H = 1400
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · 경동나비엔 숙면 DC 카본매트 EME510", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "40만 원대가", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "21만 원대가 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 5일 오후, 쿠팡 검색 화면에서 직접 확인", 23, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "싱글 950×1,800mm · EME510-SP", 22, SUB)
    sw = text(d, (M + 30, y + 56), "393,000원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "44% 할인", 24, COBALT, bold=True)
    text(d, (M + 30, y + 150), "무료배송 · 무료반품 · 모레(월) 도착", 20, SUB)
    text(d, (M + 30, y + 184), "상품평 5.0 (358건, 싱글·퀸 합산)", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "216,740원", font=f(64, True), fill=GOOD)
    text(d, (M + 472, y + 140), "−176,260원 (44%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 180), "카드 조건 없이 붙은 값", 20, SUB)

    text(d, (M, y + 268), "사이즈를 바꿔도 값이 거의 그대로입니다", 25, INK, R, bold=True)
    by = y + 310
    d.rounded_rectangle([M, by, R, by + 232], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("싱글 950×1,800", "393,000 → 216,740원", "44%", GOOD),
        ("퀸 1,450×1,800", "402,000 → 223,200원", "44% · KB국민카드", INK),
        ("차이", "퀸이 6,460원 더", "커피 두 잔", COBALT),
    ]
    ry = by + 22
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 23, INK, bold=True)
        text(d, (M + 320, ry + 2), b, 21, SUB, 700)
        d.text((R - 24, ry), c, font=f(21, True), fill=col, anchor="ra")
        ry += 52
    text(d, (M + 6, by + 196), "두 사이즈 모두 44% — 보통 퀸이 5만~10만 원 비싼 것과 다릅니다", 19, COBALT_D, R - 24)

    cy = by + 264
    text(d, (M, cy), "같은 화면의 다른 선택", 24, INK, R, bold=True)
    d.rounded_rectangle([M, cy + 40, R, cy + 40 + 226], radius=14, fill=TINT)
    comp = [
        ("EME520-QP 퀸 (1,450×1,950)", "271,120원", "앱·수면모드 +47,920원"),
        ("패드형 싱글 EME500-SP", "174,800원", "더 얇은 패드 타입"),
        ("나비엔 온수매트 EMW520-QS 퀸", "304,850원", "물 관리·덜 건조"),
        ("EME521 퀸 (1,450×1,800)", "259,470원", "34% · 모레 도착"),
    ]
    ry = cy + 58
    for name, price, note in comp:
        text(d, (M + 24, ry), name, 21, INK, 640)
        d.text((R - 250, ry), price, font=f(22, True), fill=INK, anchor="ra")
        text(d, (R - 226, ry + 3), note, 18, SUB, R - 24)
        ry += 50

    fy = cy + 296
    d.rounded_rectangle([M, fy, R, fy + 118], radius=12, fill=WARN_BG)
    text(d, (M + 24, fy + 16), "확인하지 못한 것 — 다른 판매자", 21, WARN, bold=True)
    para(d, (M + 24, fy + 50), "같은 카드에 '새 상품, 반품 33건 · 최저 191,200원' 표시. 그 33건에 반품 상품이 섞여 있어 신품·동일 구성인지 확인하지 못했습니다.", 19, INK, R - 48, 1.35, tag="warn")

    brand(d, H, "쿠팡 검색 화면 · 쿠팡 파트너스 (2026-12-05)", COBALT)
    out = os.path.join(IMG, "nabien-carbon-mat-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-B 나비엔 사양
def nabien_spec():
    H = 1350
    img, d = canvas(H)
    text(d, (M, 56), "경동나비엔 숙면 DC 카본매트 EME510", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "0.5℃로 맞추는", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "값에 들어온 것", 50, INK, R + 40, bold=True)

    stat_row(d, 236, [("105·150W", "싱글·퀸 소비전력"), ("28~50℃", "0.5℃ 단위"), ("DC 24V", "EMF·KC 인증"), ("3년", "무상 보증")])

    cols = [
        ("이 값에 들어온 것", GOOD, GOOD_BG, [
            "DC 24V — 어댑터로 낮춘 전원, EMF 인증",
            "28~50℃를 0.5℃ 단위로 설정",
            "퀸은 좌우 온도를 따로 (분리난방)",
            "15시간 지나면 자동 정지",
            "KC JH07487-21001 · 3년 무상(부품 5년)",
            "세탁 5회까지 (30℃ 이하 울코스)",
        ]),
        ("확인할 것", WARN, WARN_BG, [
            "세로 1,800mm — 퀸 침대엔 20cm 남습니다",
            "머리 쪽 20cm는 열선 없음(설계)",
            "어댑터 500g · 30cm 이상 떨어뜨리기",
            "라텍스·메모리폼 위에는 깔지 않기",
            "앱·예약 없음 (EME520만 지원)",
            "건조기 금지 · 3세 이하 사용 금지",
        ]),
    ]
    cy = 384
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 420], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 28), head, 26, col, x + cw2 - 20, bold=True)
        iy = cy + 84
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 20, INK, cw2 - 74, 1.32, tag=it) + 14

    ty = cy + 446
    text(d, (M, ty), "한국소비자원 시험(2025-12, 싱글)이 말한 숫자", 24, INK, R, bold=True)
    d.rounded_rectangle([M, ty + 42, R, ty + 308], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("20℃ → 35℃", "25분", "중고가형 6종 평균 34분 · 전체 12~49분"),
        ("위치별 온도 편차", "2.2℃", "0.5℃ 눈금과 표면 균일도는 다른 이야기"),
        ("8시간 소비전력", "306Wh (33℃) / 662Wh", "최고 온도 기준 · 30일 환산 월 1,500 / 3,200원"),
        ("머리 쪽 20cm", "열선 없음", "10개 중 4개 제품이 같은 설계"),
    ]
    ry = ty + 62
    for a, b, c in rows:
        text(d, (M + 26, ry + 8), a, 21, SUB, bold=True)
        text(d, (M + 290, ry), b, 22, INK, 700, bold=True)
        text(d, (M + 290, ry + 28), c, 17, SUB, R - 30)
        ry += 60

    fy = ty + 336
    para(d, (M, fy), "값은 '면적'이 아니라 '온도 눈금과 보증'에 붙어 있습니다. 같은 값대 저가 카본매트가 AC 220V·보증 1년인 것과 견주어 보십시오.", 20, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "경동나비엔 사용설명서 · 한국소비자원 (2026-12-05)", COBALT)
    out = os.path.join(IMG, "nabien-carbon-mat-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-A Baseus 가격
def baseus_price():
    H = 1370
    img, d = canvas(H)
    text(d, (M, 56), "알리 · Baseus PicoGo AC22 45W", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "5만 9,120원,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "이틀 뒤엔 5만 6,136원", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 5일 오후, 알리익스프레스 상품 페이지(1005010724501614)에서 직접 확인", 22, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 232], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가", 22, SUB)
    sw = text(d, (M + 30, y + 56), "76,867원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "23% 할인", 24, CORAL, bold=True)
    text(d, (M + 30, y + 150), "무료배송 · 12월 14~20일 도착", 20, SUB)
    text(d, (M + 30, y + 184), "Shipped by AliExpress", 20, SUB)

    text(d, (M + 470, y + 14), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 48), "59,120원", font=f(64, True), fill=GOOD)
    text(d, (M + 472, y + 136), "12/7 00:00부터 56,136원", 24, CORAL, bold=True)
    text(d, (M + 472, y + 176), "2개 이상 5% → 개당 56,164원", 20, SUB)

    rows = [
        ("옵션", "45W 블랙 · 10,000mAh 단 2개", "미끼 옵션 없음 — 표시가가 본품 값", GOOD, GOOD_BG),
        ("쿠폰", "5만 원 이상 6,000원 할인", "결제 화면에서 적용 확인", COBALT_D, TINT),
        ("수량", "1인 10개까지 이 가격", "리셀 목적 아니면 무관", SUB, TINT),
        ("평점·판매", "4.9 (4,549건) · 4만 대 이상", "BASEUS Official Store · 긍정 98.6%", SUB, TINT),
        ("인증", "CE만 · KC 표기 없음", "국내 인증 미확인", SUB, TINT),
    ]
    ry = y + 254
    for label, value, note, col, bg in rows:
        d.rounded_rectangle([M, ry, R, ry + 96], radius=12, fill=bg)
        text(d, (M + 26, ry + 14), label, 20, col, bold=True)
        text(d, (M + 26, ry + 44), value, 24, INK, 620, bold=True)
        text(d, (M + 560, ry + 46), note, 19, SUB, R - 26)
        ry += 108

    d.rounded_rectangle([M, ry, R, ry + 130], radius=12, fill=WARN_BG)
    text(d, (M + 24, ry + 16), "다른 상품의 '최저가'는 구성이 다릅니다", 21, WARN, bold=True)
    para(d, (M + 24, ry + 52), "Vention 45W 20,000mAh는 49,959원, 같은 브랜드 케이블 내장 20,000mAh는 61,900원 — 49,959원은 케이블이 없는 모델입니다.", 19, INK, R - 48, 1.35, tag="warn2")

    brand(d, H, "알리익스프레스 상품 페이지 (2026-12-05)", CORAL)
    out = os.path.join(IMG, "baseus-45w-power-bank-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-B Baseus 사양
def baseus_spec():
    H = 1250
    img, d = canvas(H)
    text(d, (M, 56), "Baseus PicoGo AC22 · 10,000mAh 45W", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "45W는 20V에서", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "나오는 숫자입니다", 50, INK, R + 40, bold=True)

    stat_row(d, 236, [("45W", "20V×2.25A"), ("36Wh", "5,000mAh×2"), ("172g", "72×61×27mm"), ("20cm", "내장 케이블")], CORAL)

    ty = 384
    text(d, (M, ty), "출력 규격 (스펙표 그대로)", 24, INK, R, bold=True)
    d.rounded_rectangle([M, ty + 42, R, ty + 226], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("내장 케이블 출력", "5V=3A / 9V=3A / 12V=3A / 15V=3A / 20V=2.25A", "45W"),
        ("USB-C 입력", "5V=3A / 9V=2.22A / 12V=1.67A", "최대 20W"),
        ("합계 출력", "5V=3A (2대 동시)", "동시 충전 시"),
        ("PPS 규격", "스펙표에 표기 없음", "갤럭시 45W와 다름"),
        ("인증", "CE (KC 표기 없음)", "국내 인증 미확인"),
    ]
    ry = ty + 58
    for a, b, c in rows:
        text(d, (M + 26, ry), a, 21, SUB, bold=True)
        text(d, (M + 290, ry - 2), b, 20, INK, 800)
        d.text((R - 26, ry - 2), c, font=f(20, True), fill=CORAL_D, anchor="ra")
        ry += 34

    cy = ty + 250
    cols = [
        ("되는 것", GOOD, GOOD_BG, [
            "아이폰·아이패드·노트북을 45W로",
            "케이블 없이 꺼내 바로 꽂기",
            "172g·주머니 크기, 디지털 표시창",
            "36Wh — 기내 반입(100Wh 이하)",
            "패스스루 충전 · 2대 동시 충전",
        ]),
        ("확인할 것", WARN, WARN_BG, [
            "갤럭시 초고속 2.0(45W)은 PPS — 미표기",
            "입력이 20W대라 다시 채우는 데 시간",
            "불량·조기 고장 1점 후기 2건",
            "KC·국내 A/S 없음 (CE만)",
            "12/14~20 도착 — 급하면 부적합",
        ]),
    ]
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 386], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 26), head, 26, col, x + cw2 - 20, bold=True)
        iy = cy + 80
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 20, INK, cw2 - 74, 1.3, tag=it) + 16

    fy = cy + 412
    para(d, (M, fy), "45W는 20V를 받는 기기(노트북·태블릿)에서 나오는 값입니다. 갤럭시의 45W 초고속 충전은 PPS 규격이라, 이 제품에서 33~35W까지만 나온다는 1점 후기도 있습니다.", 20, SUB, R - M, 1.5, tag="foot2")

    brand(d, H, "알리 상품 스펙 · 상품평 (2026-12-05)", CORAL)
    out = os.path.join(IMG, "baseus-45w-power-bank-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-C 비교
def baseus_compare():
    H = 1080
    img, d = canvas(H)
    text(d, (M, 56), "알리 · 45W 보조배터리 비교", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "가장 싼 45W가 아니라", 48, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "가장 작은 45W", 48, INK, R + 40, bold=True)
    text(d, (M, 222), "2026년 12월 5일 검색 카드의 시작가 — 옵션에 따라 달라집니다", 21, SUB, R)

    ty = 268
    d.rounded_rectangle([M, ty, R, ty + 44], radius=10, fill=INK)
    text(d, (M + 20, ty + 10), "제품", 20, PAPER, bold=True)
    text(d, (M + 470, ty + 10), "시작가", 20, PAPER, bold=True)
    text(d, (M + 640, ty + 10), "평점(후기)", 20, PAPER, bold=True)

    rows = [
        ("Baseus AC22 10,000mAh 45W (이 글)", "59,120원", "4.9 (4,549)", True),
        ("Vention 45W 20,000mAh (케이블 없음)", "49,959원", "4.9 (2만+)", False),
        ("Vention 45W 20,000mAh 케이블 내장", "61,900원", "20대 판매", False),
        ("Vention 65W 20,000mAh 케이블 내장", "42,710원", "4.9 (9천+)", False),
        ("Baseus 45W 20,000mAh 케이블 내장", "99,000원", "4.9 (2천+)", False),
        ("Toocki 22.5W 케이블 내장", "26,300원", "4.8 (3천+)", False),
        ("AHARGE 35W 10,000mAh 미니", "34,300원", "4.9 (702)", False),
    ]
    ry = ty + 60
    for name, price, rev, hi in rows:
        if hi:
            d.rounded_rectangle([M, ry - 8, R, ry + 48], radius=10, fill=CORAL_TINT)
        text(d, (M + 20, ry + 4), name, 21, INK, 520, bold=hi)
        d.text((M + 560, ry + 2), price, font=f(22, True), fill=(CORAL_D if hi else INK), anchor="ra")
        text(d, (M + 600, ry + 6), rev, 19, SUB, R - 20)
        ry += 58

    fy = ry + 22
    d.rounded_rectangle([M, fy, R, fy + 136], radius=12, fill=TINT)
    text(d, (M + 24, fy + 16), "고르는 기준", 21, COBALT_D, bold=True)
    para(d, (M + 24, fy + 50), "주머니에 넣고 다닐 것인가 → 이 제품(172g). 차에 두고 여러 번 충전할 것인가 → 20,000mAh. 값만 보면 22.5W 제품이 절반입니다.", 19, INK, R - 48, 1.35, tag="pick")

    brand(d, H, "알리익스프레스 검색 결과 (2026-12-05)", CORAL)
    out = os.path.join(IMG, "baseus-45w-power-bank-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 썸네일·OG 공통
def card_bg(w, h, accent):
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=accent)
    return img, d


def paste_photo(img, photo, box):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle(box, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    inner_w = box[2] - box[0] - 24
    inner_h = box[3] - box[1] - 24
    pic.thumbnail((inner_w, inner_h), Image.LANCZOS)
    img.paste(pic, (box[0] + (box[2] - box[0] - pic.width) // 2,
                    box[1] + (box[3] - box[1] - pic.height) // 2))


def thumb(name, photo, kicker, lines, bullets, accent):
    w, h = 1600, 900
    img, d = card_bg(w, h, accent)
    text(d, (72, 74), kicker, 26, accent, bold=True)
    y = 128
    for ln in lines:
        text(d, (70, y), ln, 72, PAPER, 1010, bold=True)
        y += 82
    text(d, (72, y + 10), bullets[0], 26, (196, 192, 184), 1010)
    text(d, (72, y + 50), bullets[1], 22, SUB, 1010)

    cy = y + 108
    for head, note in bullets[2:]:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=accent)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 32), note, 21, (168, 166, 160), 1010)
        cy += 82

    paste_photo(img, photo, (1100, 150, 1536, 700))

    d.line([(72, h - 108), (128, h - 108)], fill=accent, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)
    out = os.path.join(IMG, name)
    img.save(out, optimize=True)
    print(out, img.size)


def og(name, photo, kicker, lines, meta, chips, accent):
    w, h = 1200, 630
    img, d = card_bg(w, h, accent)
    text(d, (64, 58), kicker, 23, accent, bold=True)
    y = 104
    for ln in lines:
        text(d, (62, y), ln, 46, PAPER, 780, bold=True)
        y += 58
    text(d, (64, y + 14), meta, 22, SUB, 740)

    paste_photo(img, photo, (876, 92, 1140, 356))

    cx = 64
    for c in chips:
        wd = tw(d, c, 22)
        d.rounded_rectangle([cx, 404, cx + wd + 44, 454], radius=25, outline=(255, 255, 255, 55), width=2)
        d.text((cx + 22, 416), c, font=f(22), fill=(228, 224, 216))
        cx += wd + 60

    d.line([(64, h - 128), (116, h - 128)], fill=accent, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")
    out = os.path.join(OG, name)
    img.save(out, optimize=True)
    print(out, img.size)


def photos():
    for src, dst in (
        ("nabien-q.jpg", "nabien-carbon-mat.jpg"),
        ("baseus-h.jpg", "baseus-45w-power-bank.jpg"),
    ):
        im = Image.open(os.path.join(SRC, src)).convert("RGB")
        out = os.path.join(IMG, dst)
        im.save(out, quality=92, optimize=True)
        print(out, im.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    photos()
    nabien_price()
    nabien_spec()
    baseus_price()
    baseus_spec()
    baseus_compare()

    nabien = Image.open(os.path.join(IMG, "nabien-carbon-mat.jpg")).convert("RGB")
    thumb(
        "thumb-nabien-carbon-mat.png", nabien,
        "쿠팡 · 경동나비엔 숙면 카본매트 · 21만 6,740원",
        ["0.5도로 맞추는", "21만 6,740원", "나비엔 카본매트"],
        ["퀸이 6,460원 차이 · DC 24V · 3년 무상", "105W · 28~50℃ · KC·EMF 인증",
         ("39만 3,000 → 21만 6,740원", "44% · 무료배송·무료반품"),
         ("EME520 퀸은 27만 1,120원", "앱·수면모드 +47,920원"),
         ("상품평 5.0 (358건)", "다만 세로 1,800mm·머리 무열선")],
        COBALT,
    )
    og(
        "og-nabien-carbon-mat.png", nabien,
        "쿠팡 · 경동나비엔 숙면 DC 카본매트 EME510",
        ["0.5도로 맞추는", "21만 6,740원 카본매트"],
        "393,000 → 216,740원 (44%) · 퀸 223,200원 · 무료배송",
        ["싱글 950×1,800", "105W", "28~50℃ 0.5℃", "3년 무상"],
        COBALT,
    )

    baseus = Image.open(os.path.join(IMG, "baseus-45w-power-bank.jpg")).convert("RGB")
    thumb(
        "thumb-baseus-45w-power-bank.png", baseus,
        "알리 · Baseus PicoGo AC22 · 5만 9,120원",
        ["172g 주머니에", "45W 케이블 내장", "보조배터리"],
        ["10,000mAh(36Wh) · 72×61×27mm · 무료배송", "4.9 (4,549건) · 4만 대 판매",
         ("76,867 → 59,120원", "12/7부터 56,136원"),
         ("케이블 내장 20,000mAh는 61,900원", "값이 아니라 부피를 사는 비교"),
         ("45W는 20V 기준 · PPS 미표기", "KC 없이 CE만 · 12/14~20 도착")],
        CORAL,
    )
    og(
        "og-baseus-45w-power-bank.png", baseus,
        "알리 · Baseus PicoGo AC22 45W",
        ["45W 보조배터리", "5만 9,120원, 케이블 내장"],
        "76,867 → 59,120원 · 12/7부터 56,136원 · 12/14~20 도착",
        ["10,000mAh 36Wh", "172g", "45W", "4.9 (4,549)"],
        CORAL,
    )
