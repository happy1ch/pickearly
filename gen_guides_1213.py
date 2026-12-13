#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-13)의 도해 6장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 히트펌프 건조기 전기요금·필터/콘덴서 관리
  ② 가습기 물때·곰팡이 세척과 물 선택

도해는 모바일에서도 읽히도록 캔버스를 840px로 좁게 잡고 글자를 크게 쓴다.
"""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (196, 52, 38)
SUB = (116, 118, 124)
LINE = (204, 198, 186)
CARD = (255, 255, 255)
GREEN = (31, 95, 85)
GREEN_BG = (232, 242, 239)
WARM_BG = (247, 233, 226)
BLUE = (40, 72, 112)
BLUE_BG = (232, 237, 244)
GREY_BG = (238, 236, 232)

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
        para(d, (M, y + 6), sub, 21, SUB, R - M, 1.36)
        y += 6 + int(21 * 1.36) * len(wrap(d, sub, 21, R - M))
    return img, d, y + 26


def num_badge(d, xy, n, col=ACCENT):
    x, y = xy
    d.ellipse([x, y, x + 38, y + 38], fill=col)
    d.text((x + 19, y + 18), str(n), font=f(21, True), fill=(255, 255, 255), anchor="mm")


# ============================================================ 가이드 1 · 그림 1
def dryer_cycle():
    H = 1150
    img, d, y = canvas(
        H, "히트펌프 건조기 · 관리 주기",
        "관리 네 가지만 지키면",
        "전기요금도 건조시간도 그대로",
        "히트펌프는 히터식보다 전기를 적게 쓰지만, 막히면 그 이점이 먼저 사라집니다",
    )

    rows = [
        ("매번", "내부 필터 · 물통", "건조 전후에 내부 필터를 털고, 물통을 비웁니다. 필터가 없으면 제품이 작동하지 않습니다.", ACCENT, WARM_BG),
        ("10회", "외부 필터 · 습도센서", "외부 필터를 꺼내 물로 씻어 완전히 말립니다. 습도센서에 이물이 묻으면 과건조·미건조가 생깁니다.", BLUE, BLUE_BG),
        ("30회", "콘덴서 자동세척", "30회마다 자동으로 콘덴서를 씻습니다. 표시등이 켜진 채 돌아가는 것은 정상입니다.", GREEN, GREEN_BG),
        ("월 1회", "콘덴서 케어(수동)", "물 1L를 넣고 콘덴서케어를 돌립니다. 약 1시간 걸리고, 끝나면 물통을 비웁니다.", INK, GREY_BG),
    ]
    for i, (when, head, body, col, bg) in enumerate(rows):
        bh = 150
        d.rounded_rectangle([M, y, R, y + bh], radius=13, fill=bg)
        d.rounded_rectangle([M + 20, y + 22, M + 132, y + 62], radius=8, fill=col)
        d.text((M + 76, y + 42), when, font=f(22, True), fill=(255, 255, 255), anchor="mm")
        text(d, (M + 148, y + 20), head, 25, INK, R - 24, bold=True, tag=head)
        para(d, (M + 24, y + 80), body, 20, (72, 74, 80), R - M - 48, 1.38, tag=head + "b")
        y += bh + 14

    by = y + 4
    d.rounded_rectangle([M, by, R, by + 150], radius=13, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, by + 18), "겨울에는 시간이 더 걸립니다", 22, ACCENT, R - 24, bold=True)
    para(d, (M + 24, by + 56),
         "설명서는 표준 코스 기준 최대 6시간까지 늘어날 수 있다고 적습니다. 히트펌프는 실외가 아니라 실내 온도의 영향을 받습니다.",
         19, (72, 74, 80), R - M - 48, 1.38, tag="winter")

    brand(d, H, "LG전자 사용설명서 RH10 시리즈")
    out = os.path.join(IMG, "dryer-fig-care.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 2
def dryer_cost():
    H = 1330
    img, d, y = canvas(
        H, "1회 건조 전기요금 · 누진 3단계",
        "같은 1.17kWh인데",
        "177원에서 425원까지 벌어집니다",
        "이미 2·3단계에 걸쳐 있는 집은 '마지막 1kWh'의 단가로 계산해야 맞습니다",
    )

    base_y = y + 360
    bars = [
        ("1단계", "200kWh 이하", 177, 132, (150, 152, 158)),
        ("2단계", "201~400kWh", 302, 226, ACCENT),
        ("3단계", "400kWh 초과", 425, 318, GREEN),
    ]
    bw, gap = 168, 44
    x0 = M + 34
    for i, (step, rng, won, bh, col) in enumerate(bars):
        bx = x0 + i * (bw + gap)
        d.rounded_rectangle([bx, base_y - bh, bx + bw, base_y], radius=7, fill=col)
        d.text((bx + bw / 2, base_y - bh - 104), "1회", font=f(18), fill=SUB, anchor="ma")
        d.text((bx + bw / 2, base_y - bh - 66), f"{won}원", font=f(30, True), fill=INK, anchor="ma")
    d.line([(x0 - 8, base_y), (x0 + 3 * (bw + gap) - gap + 8, base_y)], fill=SUB, width=2)
    for i, (step, rng, won, bh, col) in enumerate(bars):
        bx = x0 + i * (bw + gap)
        d.text((bx + bw / 2, base_y + 16), step, font=f(21, True), fill=col, anchor="ma")
        d.text((bx + bw / 2, base_y + 46), rng, font=f(17), fill=SUB, anchor="ma")

    ly = base_y + 88
    d.rounded_rectangle([M, ly, R, ly + 300], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, ly + 16), "계산 순서 — 1회 소비전력량 × 마지막 1kWh의 단가", 22, INK, R - 24, bold=True)
    lines = [
        ("1회 소비전력량", "1,170.7Wh = 1.17kWh (한국에너지공단 신고값)"),
        ("마지막 1kWh의 단가", "(전력량요금 + 기후환경 9 + 연료비 5) × 1.1297"),
        ("1단계라면", "(120.0+14.0) × 1.1297 = 151.4원 → 1회 177원"),
        ("3단계라면", "(307.3+14.0) × 1.1297 = 363.0원 → 1회 425원"),
    ]
    ry = ly + 62
    for k, v in lines:
        text(d, (M + 24, ry), k, 19, SUB, M + 250, tag=k)
        text(d, (M + 258, ry), v, 19, (58, 60, 66), R - 20, tag=k + "v")
        ry += 46

    ny = ly + 322
    d.rounded_rectangle([M, ny, R, ny + 150], radius=12, fill=WARM_BG)
    text(d, (M + 22, ny + 18), "한 달 20회면", 22, ACCENT, R - 22, bold=True)
    text(d, (M + 22, ny + 58), "3,540원 · 6,050원 · 8,500원", 30, (120, 56, 32), R - 22, bold=True)
    para(d, (M + 22, ny + 104),
         "1~3단계 차이가 5천 원입니다. 기본요금은 400kWh를 넘는 순간 1,600원에서 7,300원으로 바뀝니다.",
         18, (120, 56, 32), R - M - 44, 1.32, tag="month")

    brand(d, H, "한국에너지공단 · 한국전력")
    out = os.path.join(IMG, "dryer-fig-cost.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 3
def dryer_grade():
    H = 1060
    img, d, y = canvas(
        H, "에너지등급 · 2026년 10월 1일 기준 강화",
        "1등급이 3등급으로 보이는",
        "이유가 있습니다",
        "같은 제품인데 판매처마다 등급이 다르면, 라벨의 제조일자를 보십시오",
    )

    d.rounded_rectangle([M, y, R, y + 300], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, y + 16), "의류건조기 소비효율등급 기준 (Wh/kg)", 22, INK, R - 24, bold=True)
    rows = [
        ("1등급", "R ≤ 230", "2026년 10월 1일부터", GREEN, GREEN_BG),
        ("2등급", "230 < R ≤ 253", "종전 1등급 기준 267 이하", BLUE, BLUE_BG),
        ("3등급", "253 < R ≤ 413", "종전 1등급 제품이 여기로", ACCENT, WARM_BG),
    ]
    ry = y + 60
    for g, rng, note, col, bg in rows:
        d.rounded_rectangle([M + 20, ry, M + 108, ry + 48], radius=8, fill=bg)
        d.text((M + 64, ry + 24), g, font=f(21, True), fill=col, anchor="mm")
        text(d, (M + 124, ry + 8), rng, 23, (58, 60, 66), M + 300, bold=True, tag=g)
        text(d, (M + 310, ry + 10), note, 18, SUB, R - 22, tag=g + "n")
        ry += 66
    para(d, (M + 24, y + 258),
         "R = 1회 소비전력량 ÷ (표준건조용량의 0.8승), 시험 3회 평균. 등급만으로 제품을 줄 세우면 안 됩니다.",
         17, SUB, R - M - 48, 1.3, tag="R")

    ny = y + 322
    d.rounded_rectangle([M, ny, R, ny + 214], radius=14, fill=GREEN_BG)
    text(d, (M + 24, ny + 18), "RH10WTA로 보면", 23, GREEN, R - 24, bold=True)
    facts = [
        ("1회 소비전력량", "1,170.7Wh (10kg)"),
        ("공단 등록 등급", "3등급 · 2024-02-19 완료"),
        ("연간(160회)", "187.3kWh · 30,000원"),
    ]
    fy = ny + 60
    for k, v in facts:
        text(d, (M + 24, fy), k, 19, (58, 60, 66), M + 240, tag=k)
        text(d, (M + 248, fy), v, 19, (31, 95, 85), R - 22, bold=True, tag=k + "v")
        fy += 44
    para(d, (M + 24, ny + 186),
         "등급이 아니라 1회 소비전력량으로 비교하십시오. 등급은 제조일자에 따라 달라집니다.",
         16, (72, 74, 80), R - M - 48, 1.3, tag="concl")

    by = ny + 236
    d.rounded_rectangle([M, by, R, by + 104], radius=12, fill=GREY_BG)
    para(d, (M + 22, by + 20),
         "기후에너지환경부 고시 제2026-137호는 2026년 10월 1일 이후 제조된 제품부터 새 기준을 적용합니다. 그 전에 만든 제품은 종전 라벨이 그대로 붙습니다.",
         18, (72, 74, 80), R - M - 44, 1.34, tag="gosi")

    brand(d, H, "기후에너지환경부 고시 제2026-137호")
    out = os.path.join(IMG, "dryer-fig-grade.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 1
def hum_types():
    H = 1040
    img, d, y = canvas(
        H, "가습 방식 4가지 · 2025 소비자원 시험",
        "값이 아니라 방식이",
        "관리 난이도를 정합니다",
        "20℃·습도 30% 조건에서 잰 1시간 가습량은 182~606mL/h로 3.3배 차이였습니다",
    )

    cols = [
        ("초음파", "진동으로 물을 쪼갬", ["최대 267mL/h", "4,640~6,420원", "37~43dB", "세균 배출 가능"], ACCENT, WARM_BG),
        ("가열식", "100℃로 끓임", ["최대 499mL/h", "7.3만~9.1만원", "43~55dB", "세균 배출 낮음"], BLUE, BLUE_BG),
        ("복합식", "가열 + 초음파", ["182~606mL/h", "1.6만~18.9만원", "38~44dB", "세균 배출 가능"], INK, GREY_BG),
        ("자연기화", "팬으로 말림", ["최대 433mL/h", "5,330~108,330원", "46~62dB", "세균 배출 낮음"], GREEN, GREEN_BG),
    ]
    colw = (R - M - 24) // 4
    for i, (title, how, rows, col, bg) in enumerate(cols):
        x0 = M + i * (colw + 8)
        d.rounded_rectangle([x0, y, x0 + colw, y + 300], radius=13, fill=bg)
        text(d, (x0 + 14, y + 16), title, 22, col, x0 + colw - 12, bold=True, tag=title)
        text(d, (x0 + 14, y + 50), how, 15, SUB, x0 + colw - 12, tag=title + "how")
        yy = y + 88
        labels = ["가습량", "연 유지비", "소음", "위생"]
        for lab, r in zip(labels, rows):
            text(d, (x0 + 14, yy), lab, 14, SUB, x0 + colw - 12, tag=title + lab)
            text(d, (x0 + 14, yy + 20), r, 16, (48, 50, 56), x0 + colw - 12, bold=(lab == "가습량"), tag=title + r[:5])
            yy += 51

    ny = y + 322
    d.rounded_rectangle([M, ny, R, ny + 210], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, ny + 16), "연 유지비 = 전기요금 + 필터값 (6개월 · 하루 8시간 · 160원/kWh)", 19, INK, R - 24, bold=True)
    para(d, (M + 24, ny + 54),
         "초음파식이 가장 싸고, 가열식이 그다음입니다. 자연기화·복합식은 공기청정 필터가 붙으면 10만 원을 넘습니다.",
         19, (72, 74, 80), R - M - 48, 1.36, tag="cost")
    para(d, (M + 24, ny + 132),
         "소음은 자연기화식이 46~62dB로 가장 큽니다. 반대로 세균 배출 시험에서는 기화식만 '가능성 낮음'이었습니다.",
         19, (72, 74, 80), R - M - 48, 1.36, tag="noise")

    by = ny + 232
    d.rounded_rectangle([M, by, R, by + 140], radius=12, fill=WARM_BG)
    text(d, (M + 22, by + 18), "가습면적은 가습량으로 환산됩니다", 22, ACCENT, R - 22, bold=True)
    para(d, (M + 22, by + 56),
         "소비자원 시험에서 182mL/h는 12.9㎡, 606mL/h는 42.9㎡였습니다. 305mL/h짜리 자연기화식은 약 22㎡가 됩니다.",
         19, (120, 56, 32), R - M - 44, 1.34, tag="area")

    brand(d, H, "한국소비자원 비교공감 제2025-18호")
    out = os.path.join(IMG, "hum-fig-types.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 2
def hum_scale():
    H = 1190
    img, d, y = canvas(
        H, "물때가 붙는 곳 · 방식마다 다릅니다",
        "같은 물때라도",
        "씻는 부품이 다릅니다",
        "세제와 살균제 대신, 물과 구연산(또는 식초)만 쓰는 것이 안전합니다",
    )

    items = [
        ("초음파식 · 진동자", "진동판에 물때가 앉으면 분무량이 줄고, 물때가 미생물 자리가 됩니다.",
         "물 1L에 식초 2~3큰술 → 30분 → 헹굼", ACCENT, WARM_BG),
        ("가열식 · 히터와 수조", "끓이는 물의 석회가 히터에 단단하게 붙습니다. 소리가 커지고 가습량이 줄어듭니다.",
         "구연산 또는 식초물 → 헹굼 → 완전 건조", BLUE, BLUE_BG),
        ("자연기화식 · 수분디스크", "디스크에 미네랄이 남습니다. 공기로는 수분만 가고, 남은 성분은 수조에 농축됩니다.",
         "주 1회 수돗물 세척 · 월 1회 분해(구연산)", GREEN, GREEN_BG),
    ]
    for i, (head, body, how, col, bg) in enumerate(items):
        bh = 172
        d.rounded_rectangle([M, y, R, y + bh], radius=13, fill=bg)
        num_badge(d, (M + 22, y + 22), i + 1, col)
        text(d, (M + 74, y + 24), head, 24, INK, R - 22, bold=True, tag=head)
        para(d, (M + 24, y + 72), body, 19, (72, 74, 80), R - M - 48, 1.34, tag=head + "b")
        text(d, (M + 24, y + 132), "→ " + how, 18, col, R - 24, bold=True, tag=head + "how")
        y += bh + 14

    by = y + 6
    d.rounded_rectangle([M, by, R, by + 130], radius=13, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, by + 18), "헹굼이 절반입니다", 22, ACCENT, R - 24, bold=True)
    para(d, (M + 24, by + 56),
         "중성세제를 썼다면 3회 이상 헹구고, 락스·비누·산성·알칼리성·기름 성분 세제는 쓰지 않습니다. 냄새가 남으면 그 물은 버립니다.",
         19, (72, 74, 80), R - M - 48, 1.38, tag="rinse")

    cy = by + 154
    d.rounded_rectangle([M, cy, R, cy + 132], radius=12, fill=GREY_BG)
    para(d, (M + 22, cy + 20),
         "가습기 살균제는 2011년 11월 정부가 사용·판매 중단을 권고한 뒤 지금도 답이 아닙니다. 물에 타는 '살균' 제품은 넣지 마십시오.",
         19, (72, 74, 80), R - M - 44, 1.38, tag="sterilizer")

    brand(d, H, "질병관리본부 · LG전자 설명서")
    out = os.path.join(IMG, "hum-fig-scale.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 3
def hum_amount():
    H = 1050
    img, d, y = canvas(
        H, "적정 습도와 필요 가습량",
        "40~60% 사이에서 멈추고,",
        "방 크기로 가습량을 고릅니다",
        "겨울 실내 기준은 18~21℃·40%입니다. 습도계 없이 감으로 맞추면 대개 넘칩니다",
    )

    # 습도 게이지
    gy = y + 44
    d.line([(M, gy - 26), (M + 40, gy - 26)], fill=GREEN, width=4)
    text(d, (M + 52, gy - 38), "적정 40~60%", 21, GREEN, R, bold=True)
    d.rounded_rectangle([M, gy, R, gy + 44], radius=22, fill=GREY_BG)
    x30 = M + int((R - M) * 0.30)
    x60 = M + int((R - M) * 0.60)
    d.rounded_rectangle([x30, gy, x60, gy + 44], radius=22, fill=GREEN)
    d.text(((x30 + x60) / 2, gy + 22), "40~60%", font=f(18, True), fill=(255, 255, 255), anchor="mm")
    d.text((M, gy + 54), "건조", font=f(16), fill=SUB)
    d.text((x30, gy + 54), "30%", font=f(16), fill=SUB, anchor="ma")
    d.text((x60, gy + 54), "60%", font=f(16), fill=SUB, anchor="ma")
    d.text((R, gy + 54), "결로·곰팡이", font=f(16), fill=SUB, anchor="ra")

    # 계산 카드
    cy = gy + 104
    d.rounded_rectangle([M, cy, R, cy + 404], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, cy + 16), "33㎡(약 10평) 방, 22℃, 30% → 50%로 올리려면", 21, INK, R - 24, bold=True)
    rows = [
        ("방 공기 부피", "33㎡ × 2.4m = 79.2㎥"),
        ("30%와 50%의 차이", "9.68 − 5.81 = 3.87 g/㎥ (22℃ 기준)"),
        ("한 번 채우는 물", "3.87 × 79.2 = 307g (약 307mL)"),
        ("환기 0.5회/h 유지", "3.87 × 79.2 × 0.5 = 153g/h"),
        ("환기 1회/h 유지", "3.87 × 79.2 × 1.0 = 307g/h"),
    ]
    ry = cy + 58
    for k, v in rows:
        text(d, (M + 24, ry), k, 19, SUB, M + 280, tag=k)
        text(d, (M + 288, ry), v, 19, (58, 60, 66), R - 20, bold=(k.endswith("물")), tag=k + "v")
        ry += 44
    para(d, (M + 24, cy + 286),
         "22℃ 포화수증기량은 Magnus 식으로 계산했습니다. 집의 환기 횟수·기밀도에 따라 실제 필요량은 달라집니다.",
         16, SUB, R - M - 48, 1.3, tag="assume")
    para(d, (M + 24, cy + 340),
         "그래서 305mL/h짜리 자연기화 가습기는 '한 방'에 맞는 크기입니다. 거실까지 덮으려면 대수가 필요합니다.",
         17, ACCENT, R - M - 48, 1.32, tag="concl")

    by = cy + 426
    d.rounded_rectangle([M, by, R, by + 148], radius=12, fill=GREEN_BG)
    text(d, (M + 22, by + 18), "305mL/h = 약 22㎡", 22, GREEN, R - 22, bold=True)
    para(d, (M + 22, by + 56),
         "소비자원 시험의 두 기준점(182mL/h→12.9㎡, 606mL/h→42.9㎡)으로 환산하면 305mL/h는 약 21.6㎡입니다. LG가 표시한 22㎡와 거의 같습니다.",
         18, (31, 95, 85), R - M - 44, 1.34, tag="cross")

    brand(d, H, "환경부·국립환경과학원 · 소비자원")
    out = os.path.join(IMG, "hum-fig-amount.png")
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
    text(d, (70, 150), l1, 86, PAPER, w - 90, bold=True)
    text(d, (70, 258), l2, 86, PAPER, w - 90, bold=True)
    text(d, (72, 392), note, 30, SUB, w - 90)

    cy = 508
    for c in chips:
        wd = tw(d, c, 28)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 60], radius=30, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 14), c, font=f(28), fill=(228, 224, 216))
        cy += 78

    if kind == "dryer":
        bx0, base = 900, 720
        for i, (lab, won, col, bh) in enumerate([
            ("1단계", "177원", (120, 122, 128), 150),
            ("2단계", "302원", ACCENT, 250),
            ("3단계", "425원", GREEN, 320),
        ]):
            x = bx0 + i * 190
            d.rounded_rectangle([x, base - bh, x + 140, base], radius=8, fill=col)
            d.text((x + 70, base - bh - 100), lab, font=f(34, True), fill=PAPER, anchor="ma")
            d.text((x + 70, base - bh - 54), won, font=f(30, True), fill=(206, 200, 190), anchor="ma")
        d.line([(bx0 - 16, base), (bx0 + 3 * 190 - 50, base)], fill=(90, 92, 98), width=3)
        d.text((bx0, base + 24), "같은 1.17kWh · 다른 단가", font=f(24), fill=(206, 200, 190))
    elif kind == "hum":
        x0, x1 = 940, 1500
        gy0 = 400
        d.text((x0, gy0 - 66), "적정 40~60%", font=f(30, True), fill=(206, 200, 190))
        d.rounded_rectangle([x0, gy0, x1, gy0 + 64], radius=32, fill=(56, 58, 64))
        gx0 = x0 + int((x1 - x0) * 0.30)
        gx1 = x0 + int((x1 - x0) * 0.60)
        d.rounded_rectangle([gx0, gy0, gx1, gy0 + 64], radius=32, fill=GREEN)
        d.text(((gx0 + gx1) / 2, gy0 + 32), "40~60%", font=f(24, True), fill=(255, 255, 255), anchor="mm")
        d.text((x0, gy0 + 84), "건조", font=f(22), fill=(150, 152, 158))
        d.text((x1, gy0 + 84), "결로·곰팡이", font=f(22), fill=(150, 152, 158), anchor="ra")
        d.text((x0, gy0 + 148), "305mL/h ≈ 22㎡", font=f(28, True), fill=accent)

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
    text(d, (62, 110), l1, 56, PAPER, w - 100, bold=True)
    text(d, (62, 184), l2, 56, PAPER, w - 100, bold=True)
    text(d, (64, 286), note, 22, SUB, w - 100)

    cy = 232
    for c in chips:
        wd = tw(d, c, 22)
        x1 = w - 64
        x0 = x1 - wd - 46
        d.rounded_rectangle([x0, cy, x1, cy + 52], radius=26, outline=(255, 255, 255, 55), width=2)
        d.text((x0 + 23, cy + 12), c, font=f(22), fill=(228, 224, 216))
        cy += 66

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
    dryer_cycle()
    dryer_cost()
    dryer_grade()
    hum_types()
    hum_scale()
    hum_amount()

    thumb("thumb-dryer-care.png", "DRYER · POWER & CARE", "건조기 1회 177원,",
          "필터가 갈랐다", ["1,170.7Wh 계산", "필터·콘덴서 관리", "등급이 3등급인 이유"],
          "히트펌프 건조기 전기요금과 관리 순서", kind="dryer")
    thumb("thumb-humidifier-care.png", "HUMIDIFIER · CLEANING", "가습기 물때,",
          "방식마다 다른 곳", ["물때 3곳", "매일·3일·주 1회", "305mL/h = 22㎡"],
          "가습기 세척 주기와 물 선택", accent=GREEN, kind="hum")

    og_card("og-dryer-care.png", "구매 가이드 · 건조기", "건조기 전기요금과",
            "필터·콘덴서 관리", "제휴 링크 없는 정보성 가이드 · 2026-12-13 기준",
            ["1회 177~425원", "1,170.7Wh", "등급 기준 230Wh/kg"])
    og_card("og-humidifier-care.png", "구매 가이드 · 가습기", "가습기 물때·곰팡이",
            "세척 주기와 물 선택", "제휴 링크 없는 정보성 가이드 · 2026-12-13 기준",
            ["매일 물 교체", "3일 세척", "40~60% 습도"], accent=GREEN)
