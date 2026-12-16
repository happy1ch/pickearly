#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-16)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 전기히터·온풍기 전기요금 (2kW 8시간 480kWh · 400kWh 벽 · 라벨 함정)
  ② HDMI 케이블·포트 (4K120이 안 될 때 · 48Gbps · 96Gbps)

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
def ht_types():
    H = 1240
    img, d, y = canvas(
        H, "전기난방 · 네 가지 방식",
        "방식은 열을 보내는 길만",
        "다릅니다, 요금은 같습니다",
        "전기를 열로 바꾸는 저항식이라, 같은 W를 넣으면 같은 열이 나옵니다. "
        "고를 때 볼 숫자는 정격 소비전력(W)과 켜 두는 시간입니다.",
    )
    rows = [
        ("복사형 (카본·석영관)", "600~1,200W", "내 앞만, 바로",
         "몸에 열을 직접 쬡니다. 방 온도는 거의 안 올라갑니다.", ACCENT),
        ("컨벡터 (자연대류)", "2,000~2,500W", "방 전체, 느리게",
         "팬 없이 찬 공기를 데워 올립니다. 소리가 거의 없습니다.", BLUE),
        ("오일 라디에이터", "550~3,000W", "방 전체, 가장 느리게",
         "오일을 데워 핀으로 퍼뜨립니다. 끄고 나서도 온기가 남습니다.", GREEN),
        ("온풍기 (PTC)", "2,000~3,000W", "바람으로 앞쪽",
         "팬으로 뜨거운 공기를 밀어냅니다. 빠르지만 소리·건조함이 따릅니다.", DARK),
    ]
    for name, w, where, desc, col in rows:
        bh = 168
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=(255, 255, 255), outline=LINE)
        d.rectangle([M, y, M + 6, y + bh], fill=col)
        text(d, (M + 24, y + 18), name, 25, INK, R - 250, bold=True, tag=name)
        d.text((R - 24, y + 20), w, font=f(22, True), fill=col, anchor="ra")
        text(d, (M + 24, y + 54), where, 19, SUB, R - 40)
        para(d, (M + 24, y + 88), desc, 18, (70, 72, 78), R - M - 40, 1.34)
        y += bh + 12

    d.rounded_rectangle([M, y, R, y + 122], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "2,000W는 무슨 뜻인가", 20, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "1시간에 2kWh를 쓴다는 뜻입니다. 하루 8시간이면 16kWh, 한 달이면 480kWh. "
         "방식이 달라도 이 곱은 똑같습니다.", 18, (34, 78, 70), R - M - 40, 1.36)

    brand(d, H, "소비자24 온풍기 비교시험 · 제조사 사양")
    out = os.path.join(IMG, "ht-fig-types.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 2
def ht_calc():
    H = 1280
    img, d, y = canvas(
        H, "전기난방 · 요금 계산",
        "W에 시간을 곱하면",
        "kWh, 거기에 단가를",
        "순서대로 세 번 곱하면 한 달 요금이 나옵니다. 아래 요금은 이미 그 단계에 있는 집이 "
        "1kWh를 더 쓸 때의 값(마지막 1kWh 단가)입니다.",
    )
    steps = [
        ("① 사용량", "2,000W ÷ 1,000 × 8시간 × 30일", "= 480kWh/월"),
        ("② 단가", "누진 단계의 마지막 1kWh 단가", "151.4 · 258.2 · 363.0원"),
        ("③ 요금", "480kWh × 단가", "72,672 · 123,936 · 174,240원"),
    ]
    for i, (title, formula, result) in enumerate(steps):
        bh = 118
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=(255, 255, 255), outline=LINE)
        badge(d, (M + 20, y + 18), i + 1, BLUE)
        text(d, (M + 74, y + 16), title, 23, INK, R - 30, bold=True)
        text(d, (M + 74, y + 52), formula, 18, (70, 72, 78), R - 260, tag=title + "f")
        d.text((R - 22, y + 49), result, font=f(20, True), fill=BLUE, anchor="ra")
        y += bh + 12

    # 표
    ty = y + 8
    text(d, (M, ty), "소비전력별 한 달 사용량 (하루 8시간 × 30일)", 21, INK, R, bold=True)
    ty += 40
    # 열은 오른쪽 정렬 기준점으로 잡는다 — 긴 숫자가 잘리지 않게.
    xs = [M + 12, M + 268, M + 452, R - 12]
    heads = ["소비전력", "한 달 사용량", "1시간 요금", "한 달 요금(3단계)"]
    d.rectangle([M, ty, R, ty + 44], fill=DARK)
    for j, (c, hd) in enumerate(zip(xs, heads)):
        d.text((c, ty + 11), hd, font=f(18, True), fill=(240, 236, 228),
               anchor="la" if j == 0 else "ra")
    ty += 44
    rows = [
        ("600W", "144kWh", "91~218원", "21,802~52,272원"),
        ("1,000W", "240kWh", "151~363원", "36,336~87,120원"),
        ("2,000W", "480kWh", "303~726원", "72,672~174,240원"),
        ("3,000W", "720kWh", "454~1,089원", "109,008~261,360원"),
    ]
    for i, r_ in enumerate(rows):
        bg = (255, 255, 255) if i % 2 == 0 else (245, 242, 236)
        d.rectangle([M, ty, R, ty + 46], fill=bg)
        for j, (c, val) in enumerate(zip(xs, r_)):
            d.text((c, ty + 12), val, font=f(18, j == 0), fill=BLUE if j == 0 else INK,
                   anchor="la" if j == 0 else "ra")
        ty += 46
    d.rectangle([M, ty, R, ty + 2], fill=LINE)
    ty += 12
    para(d, (M, ty),
         "단가 범위는 1단계(151.4원)부터 3단계(363.0원)까지입니다. 기후환경요금 9.0원·연료비조정 "
         "+5.0원(2026년 4분기)에 부가세 10%와 전력산업기반기금 2.7%를 더한 값입니다.",
         17, SUB, R - M, 1.36)
    ty += 76

    d.rounded_rectangle([M, ty, R, ty + 96], radius=12, fill=WARM_BG)
    text(d, (M + 20, ty + 14), "기본요금은 따로 붙습니다", 19, ACCENT, R - 40, bold=True)
    para(d, (M + 20, ty + 48),
         "사용량이 속한 구간의 기본요금 하나(910·1,600·7,300원)가 여기에 더해집니다.",
         18, (110, 40, 30), R - M - 40, 1.34)

    brand(d, H, "한국전력 요금표 · 픽얼리 계산")
    out = os.path.join(IMG, "ht-fig-calc.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 3
def ht_label():
    H = 1120
    img, d, y = canvas(
        H, "전기난방 · 라벨 읽기",
        "라벨의 '월간 에너지비용'은",
        "우리 집 요금이 아닙니다",
        "효율관리기자재 운용규정이 정한 환산식으로 계산한 값입니다. 3kW 이상 제품은 "
        "일반용 단가로만 계산돼, 집 요금의 3분의 1 수준으로 찍힙니다.",
    )
    boxes = [
        ("가정용 (3kW 미만)", "월간소비전력량 × 160 × 2.4", "= 384원/kWh",
         "누진을 넉넉히 반영한 상수. 3kW 미만 제품은 가정용·일반용 두 줄을 함께 표시합니다.", GREEN, GREEN_BG),
        ("일반용 (3kW 이상)", "월간소비전력량 × 113", "= 113원/kWh",
         "3kW 이상 제품은 이 한 줄만 표시합니다. 우리 집 3단계 단가 363원의 3분의 1입니다.", ACCENT, WARM_BG),
    ]
    for title, formula, result, desc, col, bg in boxes:
        bh = 168
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=bg)
        text(d, (M + 22, y + 16), title, 24, col, R - 40, bold=True)
        text(d, (M + 22, y + 52), formula, 19, (70, 72, 78), R - 260, tag=title + "f")
        d.text((R - 22, y + 52), result, font=f(20, True), fill=col, anchor="ra")
        para(d, (M + 22, y + 86), desc, 17, (60, 62, 68), R - M - 44, 1.34)
        y += bh + 14

    text(d, (M, y + 6), "3,000W 온풍기 라벨과 실제 청구액", 22, INK, R, bold=True)
    y += 46
    rows = [
        ("라벨 (일반용 113원)", "720kWh × 113원", "81,360원", SUB),
        ("실제 3단계 (363원)", "720kWh × 363원", "261,360원", ACCENT),
    ]
    for label, formula, amount, col in rows:
        bh = 62
        d.rounded_rectangle([M, y, R, y + bh], radius=10, fill=(255, 255, 255), outline=LINE)
        text(d, (M + 20, y + 9), label, 19, INK, R - 320, bold=True)
        text(d, (M + 20, y + 36), formula, 16, (100, 102, 108), R - 320)
        d.text((R - 20, y + 18), amount, font=f(26, True), fill=col, anchor="ra")
        y += bh + 10

    d.rounded_rectangle([M, y + 6, R, y + 116], radius=12, fill=BLUE_BG)
    text(d, (M + 20, y + 20), "그래서 라벨에서 볼 숫자는 '소비전력(W)'입니다", 19, BLUE, R - 40, bold=True)
    para(d, (M + 20, y + 54),
         "소비자24 온풍기 비교시험도 같은 결론을 적었습니다 — \"라벨에 표시되어 있는 에너지 비용보다는 "
         "소비전력을 확인하여 선택해야 한다\".", 17, (36, 62, 96), R - M - 40, 1.34)

    brand(d, H, "효율관리기자재 운용규정 별표 1 · 27")
    out = os.path.join(IMG, "ht-fig-label.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 4
def ht_cliff():
    H = 1160
    img, d, y = canvas(
        H, "전기난방 · 두 개의 문턱",
        "400kWh에서 기본요금이",
        "7,300원으로 바뀝니다",
        "전력량요금은 넘은 양에만 비싼 단가가 붙지만, 기본요금은 그달 사용량이 속한 "
        "구간의 금액 하나로 통째로 바뀝니다.",
    )
    # 두 문턱 카드
    cards = [
        ("400kWh 벽", "400 → 401kWh", "+6,780원",
         "83,530원 → 90,310원. 기본요금 1,600원 → 7,300원이 한 번에 붙습니다.", ACCENT, WARM_BG),
        ("1,000kWh 슈퍼유저", "12월~2월", "847.5원/kWh",
         "넘은 사용분에 736.2원(저압)이 붙습니다. 부가세·기금을 더하면 847.5원입니다.", BLUE, BLUE_BG),
    ]
    for title, cond, amount, desc, col, bg in cards:
        bh = 156
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=bg)
        text(d, (M + 22, y + 16), title, 24, col, R - 300, bold=True)
        d.text((R - 22, y + 18), amount, font=f(26, True), fill=col, anchor="ra")
        text(d, (M + 22, y + 54), cond, 18, SUB, R - 40)
        para(d, (M + 22, y + 86), desc, 17, (60, 62, 68), R - M - 44, 1.34)
        y += bh + 14

    # 청구액 표
    text(d, (M, y + 4), "월 사용량별 청구액 (주택용 저압, 2026년 4분기)", 21, INK, R, bold=True)
    y += 42
    xs = [M + 12, M + 296, M + 512, R - 12]
    heads = ["월 사용량", "구간", "기본요금", "청구액"]
    d.rectangle([M, y, R, y + 44], fill=DARK)
    for j, (c, hd) in enumerate(zip(xs, heads)):
        d.text((c, y + 11), hd, font=f(18, True), fill=(240, 236, 228),
               anchor="la" if j == 0 else "ra")
    y += 44
    rows = [
        ("200kWh", "1단계", "910원", "31,220원"),
        ("300kWh", "2단계", "1,600원", "57,760원"),
        ("400kWh", "2단계", "1,600원", "83,530원"),
        ("401kWh", "3단계", "7,300원", "90,310원"),
        ("540kWh", "3단계", "7,300원", "140,640원"),
    ]
    for i, r_ in enumerate(rows):
        bg = (255, 255, 255) if i % 2 == 0 else (245, 242, 236)
        if r_[0] == "401kWh":
            bg = WARM_BG
        d.rectangle([M, y, R, y + 44], fill=bg)
        for j, (c, val) in enumerate(zip(xs, r_)):
            d.text((c, y + 11), val, font=f(18, j == 0), fill=INK,
                   anchor="la" if j == 0 else "ra")
        y += 44
    d.rectangle([M, y, R, y + 2], fill=LINE)
    y += 14

    d.rounded_rectangle([M, y, R, y + 132], radius=12, fill=GREEN_BG)
    text(d, (M + 20, y + 14), "평소 300kWh인 집이 2kW 온풍기를 하루 4시간 틀면", 19, GREEN, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "300kWh + 240kWh = 540kWh. 청구액은 57,760원에서 140,640원으로 82,880원 늘어납니다. "
         "히터 한 대가 3단계로 밀어 넣은 결과입니다.", 18, (34, 78, 70), R - M - 40, 1.36)

    brand(d, H, "한국전력 요금표 · 2026년 4분기 연료비조정 +5.0원")
    out = os.path.join(IMG, "ht-fig-cliff.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 1
def hd_versions():
    H = 1080
    img, d, y = canvas(
        H, "HDMI · 버전과 대역폭",
        "48Gbps와 96Gbps 사이에서",
        "무엇이 갈리나",
        "대역폭이 모자라면 기기는 신호를 줄입니다. 주사율을 낮추거나 색 정보를 줄여서요. "
        "4K 120Hz가 60Hz로 떨어지는 이유가 여기 있습니다.",
    )
    bars = [
        ("HDMI 1.4", 10.2, "High Speed", GREY_BG, SUB),
        ("HDMI 2.0", 18, "Premium High Speed", BLUE_BG, BLUE),
        ("HDMI 2.1", 48, "Ultra High Speed (Cat.3)", GREEN_BG, GREEN),
        ("HDMI 2.2", 96, "Ultra96 (Cat.4)", WARM_BG, ACCENT),
    ]
    maxb = 96
    x0 = M
    x1 = R - 120
    for name, gb, cable, bg, col in bars:
        d.rounded_rectangle([M, y, R, y + 116], radius=12, fill=bg)
        text(d, (M + 20, y + 14), name, 24, INK, R - 40, bold=True)
        d.text((R - 20, y + 14), f"{gb:g}Gbps", font=f(26, True), fill=col, anchor="ra")
        bw = int((x1 - (x0 + 20)) * gb / maxb)
        d.rounded_rectangle([x0 + 20, y + 56, x0 + 20 + bw, y + 80], radius=12, fill=col)
        text(d, (x0 + 30, y + 88), cable, 17, SUB, R - 30)
        y += 128

    d.rounded_rectangle([M, y, R, y + 166], radius=12, fill=(255, 255, 255), outline=LINE)
    text(d, (M + 20, y + 14), "케이블 이름은 버전이 아니라 대역폭입니다", 20, INK, R - 40, bold=True)
    para(d, (M + 20, y + 50),
         "HDMI 2.1 제품에는 Ultra High Speed(48Gbps) 케이블, 2.2 제품에는 Ultra96(96Gbps) 케이블이 "
         "필요합니다. 두 케이블은 모두 인증 프로그램에 들어 있고, 포장의 인증 라벨 QR로 "
         "정품·모델·길이를 확인할 수 있습니다.", 17, (70, 72, 78), R - M - 40, 1.36)

    brand(d, H, "HDMI Licensing Administrator 공식 자료")
    out = os.path.join(IMG, "hd-fig-versions.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 2
def hd_bits():
    H = 1240
    img, d, y = canvas(
        H, "HDMI · 포맷별 필요 대역폭",
        "18Gbps와 48Gbps, 어디서",
        "신호가 갈리나",
        "픽셀 클럭에 픽셀당 비트를 곱하면 필요한 양이 나옵니다. 여기에 전송 부호화 여유(18/16)를 "
        "더한 값이 케이블이 감당해야 하는 대역폭입니다.",
    )
    # 기준선 두 개: 18 / 48
    rows = [
        ("4K 60Hz · 8bit 4:4:4", 594, 24, 14.3, 16.0, "2.0 · Premium(18Gbps)"),
        ("4K 60Hz · 10bit 4:4:4", 594, 30, 17.8, 20.0, "2.0으로는 넘침 → 2.1"),
        ("4K 120Hz · 8bit 4:4:4", 1188, 24, 28.5, 32.1, "2.1 · Ultra High Speed"),
        ("4K 120Hz · 10bit 4:2:0", 1188, 15, 17.8, 20.0, "경계 — 색을 줄인 타협"),
        ("4K 120Hz · 10bit 4:4:4", 1188, 30, 35.6, 40.1, "2.1 · Ultra High Speed"),
    ]
    for label, clk, bits, raw, need, verdict in rows:
        bh = 132
        col = GREEN if need <= 18 else BLUE
        d.rounded_rectangle([M, y, R, y + bh], radius=12, fill=(255, 255, 255), outline=LINE)
        text(d, (M + 20, y + 12), label, 22, INK, R - 40, bold=True)
        text(d, (M + 20, y + 46), f"{clk:,}MHz × {bits}bit = {raw}Gbps", 17, (100, 102, 108), R - 200)
        d.text((R - 20, y + 42), f"{need}Gbps", font=f(24, True), fill=col, anchor="ra")
        text(d, (M + 20, y + 82), verdict, 17, col, R - 40)
        y += bh + 10

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 14), "왜 60Hz로 떨어지나", 20, ACCENT, R - 40, bold=True)
    para(d, (M + 20, y + 48),
         "4K 120Hz 10bit 4:4:4는 40Gbps가 필요해 18Gbps 케이블·포트로는 보낼 수 없습니다. "
         "이때 기기는 프레임을 버리지 않고 주사율(120→60)이나 색 정보(4:4:4→4:2:0)를 낮춰 "
         "맞춥니다. 화면은 나오지만 '4K 120Hz'가 아닙니다.", 17, (110, 40, 30), R - M - 40, 1.36)

    brand(d, H, "CTA-861 타이밍 기준 계산 · 픽얼리")
    out = os.path.join(IMG, "hd-fig-bits.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 3
def hd_cable():
    H = 1120
    img, d, y = canvas(
        H, "HDMI · 케이블 고르기",
        "이름과 인증 라벨로",
        "고르면 됩니다",
        "같은 'HDMI 2.1 케이블'이라도 등급이 다릅니다. 포장의 인증 라벨을 QR로 찍으면 "
        "브랜드·모델·길이가 뜹니다. 그 화면이 없으면 인증 제품이 아닙니다.",
    )
    items = [
        ("Ultra96 HDMI Cable", "96Gbps", "Category 4",
         "HDMI 2.2의 모든 응용. 8K60 4:4:4, 4K240 4:4:4, 12K120, 16K60.", ACCENT, WARM_BG),
        ("Ultra High Speed HDMI Cable", "48Gbps", "Category 3",
         "HDMI 2.1 응용. 4K50/60/100/120, 8K50/60까지. 2020년부터 판매.", GREEN, GREEN_BG),
        ("Premium High Speed", "18Gbps", "2.0 세대",
         "4K 60Hz 8bit 4:4:4까지. 4K 120Hz는 불가.", BLUE, BLUE_BG),
    ]
    for name, bw_, cat, desc, col, bg in items:
        bh = 150
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=bg)
        text(d, (M + 20, y + 14), name, 21, INK, R - 200, bold=True, tag=name)
        d.text((R - 20, y + 16), bw_, font=f(24, True), fill=col, anchor="ra")
        chip(d, (M + 20, y + 50), cat, col, (255, 255, 255))
        para(d, (M + 20, y + 94), desc, 17, (60, 62, 68), R - M - 40, 1.32)
        y += bh + 12

    d.rounded_rectangle([M, y + 4, R, y + 172], radius=12, fill=(255, 255, 255), outline=LINE)
    text(d, (M + 20, y + 18), "인증 라벨 확인 세 가지", 20, INK, R - 40, bold=True)
    checks = [
        "포장에 Ultra96 또는 Ultra High Speed 인증 라벨이 있는가",
        "라벨의 QR을 찍었을 때 브랜드·모델·길이가 뜨는가",
        "케이블 외피에도 같은 이름이 인쇄돼 있는가",
    ]
    yy = y + 54
    for c in checks:
        d.ellipse([M + 22, yy + 6, M + 32, yy + 16], fill=GREEN)
        text(d, (M + 44, yy), c, 17, (60, 62, 68), R - 30)
        yy += 36

    brand(d, H, "Ultra HDMI Cable Certification Program")
    out = os.path.join(IMG, "hd-fig-cable.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 4
def hd_check():
    H = 1240
    img, d, y = canvas(
        H, "HDMI · 4K 120Hz 점검",
        "안 될 때는 이 순서로",
        "하나씩 지웁니다",
        "한 번에 여러 개를 바꾸면 무엇이 원인이었는지 알 수 없습니다. 위에서부터 하나씩 "
        "바꾸고, 바꾼 뒤에는 '현재 영상 출력 신호'를 다시 확인합니다.",
    )
    steps = [
        ("지금 신호를 적는다", "해상도·주사율·색 형식. 4K 60Hz인지 4K 120Hz인지부터."),
        ("포트 번호를 본다", "TV 설명서에서 4K 120Hz를 지원하는 HDMI 단자를 찾습니다. 보통 한두 개뿐입니다."),
        ("TV 입력 설정을 켠다", "입력 신호 확장·HDMI Enhanced·UHD Color 같은 메뉴. 이름은 제조사마다 다릅니다."),
        ("케이블을 본다", "Ultra High Speed 인증인지, 인증 라벨 QR이 뜨는지."),
        ("중간 기기를 뺀다", "사운드바·리시버를 거쳤다면 기기와 화면을 직접 연결해 봅니다."),
        ("펌웨어를 올린다", "TV가 120Hz 신호를 받지 못하는 경우가 있습니다."),
        ("게임·기기 설정", "120Hz 출력, 해상도 자동, 영상 전송 속도 자동으로 되돌립니다."),
    ]
    for i, (title, desc) in enumerate(steps):
        bh = 96
        d.rounded_rectangle([M, y, R, y + bh], radius=12, fill=(255, 255, 255), outline=LINE)
        badge(d, (M + 18, y + 28), i + 1, GREEN if i < 4 else BLUE)
        text(d, (M + 70, y + 16), title, 21, INK, R - 30, bold=True)
        text(d, (M + 70, y + 50), desc, 16, (90, 92, 98), R - 20, tag=title)
        y += bh + 8

    d.rounded_rectangle([M, y + 6, R, y + 120], radius=12, fill=WARM_BG)
    text(d, (M + 20, y + 20), "그래도 안 되면 알려 줄 것", 19, ACCENT, R - 40, bold=True)
    para(d, (M + 20, y + 54),
         "화면 모델, 케이블 이름, 연결한 단자 번호, 중간 기기 유무, 게임 이름. 이 다섯 개가 있으면 "
         "문의가 훨씬 빨리 끝납니다.", 17, (110, 40, 30), R - M - 40, 1.34)

    brand(d, H, "플레이스테이션 지원 안내 · 픽얼리 정리")
    out = os.path.join(IMG, "hd-fig-check.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 썸네일 / OG
def thumb(name, kicker, l1, l2, chips, note, accent=ACCENT, kind="none"):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=accent)

    text(d, (72, 78), kicker, 28, accent, bold=True)
    text(d, (70, 150), l1, 78, PAPER, w - 90, bold=True)
    text(d, (70, 246), l2, 78, PAPER, w - 90, bold=True)
    text(d, (72, 372), note, 27, SUB, w - 90)

    cy = 462
    for c in chips:
        wd = tw(d, c, 26)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 58], radius=29, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(26), fill=(228, 224, 216))
        cy += 74

    if kind == "heater":
        bx, by = 1050, 250
        # 히터 몸체
        d.rounded_rectangle([bx, by, bx + 250, by + 360], radius=24, fill=(48, 50, 56), outline=(120, 122, 128), width=3)
        for i in range(5):
            d.rounded_rectangle([bx + 34, by + 40 + i * 46, bx + 216, by + 62 + i * 46],
                                radius=10, fill=(150, 66, 46) if i % 2 == 0 else (96, 62, 52))
        d.text((bx + 34, by + 268), "2,000W", font=f(36, True), fill=(236, 228, 214))
        d.text((bx + 34, by + 318), "8시간 × 30일", font=f(21), fill=(206, 200, 190))
        d.text((bx - 6, by + 396), "= 480kWh", font=f(40, True), fill=accent)
        d.line([(bx - 10, by + 470), (bx + 440, by + 470)], fill=(96, 132, 176), width=4)
        d.text((bx - 10, by + 486), "400kWh · 1,000kWh 문턱", font=f(23), fill=(206, 200, 190))
    elif kind == "hdmi":
        bx, by = 1030, 260
        for i, (label, gb, col) in enumerate([("2.0", "18", (120, 122, 128)),
                                              ("2.1", "48", (96, 168, 148)),
                                              ("2.2", "96", accent)]):
            ww = int(int(gb) * 4.2)
            lbl = f"{gb}Gbps"
            lw = tw(d, lbl, 23, True)
            d.text((bx - 6, by + i * 96 - 6), label, font=f(24, True), fill=(232, 226, 214))
            d.rounded_rectangle([bx + 50, by + i * 96, bx + 50 + ww, by + i * 96 + 54],
                                radius=12, fill=col)
            if ww > lw + 26:
                d.text((bx + 58, by + i * 96 + 11), lbl, font=f(23, True), fill=(24, 24, 28))
            else:
                d.text((bx + 50 + ww + 14, by + i * 96 + 11), lbl, font=f(23, True), fill=(228, 224, 216))
        d.text((bx - 6, by + 300), "4K120 10bit 4:4:4 = 40Gbps", font=f(24), fill=(206, 200, 190))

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
    text(d, (62, 110), l1, 50, PAPER, w - 100, bold=True)
    text(d, (62, 174), l2, 50, PAPER, w - 100, bold=True)
    text(d, (64, 272), note, 21, SUB, w - 100)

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

    ht_types()
    ht_calc()
    ht_label()
    ht_cliff()
    hd_versions()
    hd_bits()
    hd_cable()
    hd_check()

    thumb("thumb-heater-power.png", "WINTER HEATING · POWER BILL", "2kW를 8시간 틀면", "한 달 480kWh",
          ["400kWh 벽", "3단계 363원", "전용 콘센트 16A"],
          "전기히터·온풍기 전기요금 — 2kW 8시간이면 480kWh", kind="heater")
    thumb("thumb-hdmi-4k120.png", "HDMI · 4K 120Hz", "60Hz로 떨어지는", "네 가지 이유",
          ["Ultra High Speed 48Gbps", "인증 라벨 QR", "2.2 96Gbps는 아직"],
          "4K 120Hz가 안 될 때 — HDMI 케이블과 포트 확인 순서", accent=GREEN, kind="hdmi")

    og_card("og-heater-power.png", "구매 가이드 · 전기난방", "2kW 8시간이면", "한 달 480kWh",
            "제휴 링크 없는 정보성 가이드 · 2026-12-16 기준",
            ["400kWh 벽", "라벨은 일반용 단가", "16A 콘센트 3,520W"])
    og_card("og-hdmi-4k120.png", "구매 가이드 · HDMI", "4K 120Hz가", "안 될 때 보는 순서",
            "제휴 링크 없는 정보성 가이드 · 2026-12-16 기준",
            ["48Gbps 케이블", "포트 번호", "2.2 Ultra96"], accent=GREEN)
