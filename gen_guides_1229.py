#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-28)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 전기장판·카본매트 전기요금 — 정격 200W와 실측 458~893Wh, 누진 3단계·저온화상
       — 소비자원 2025-12-11 탄소매트 10종: 최고 8h 458~893Wh, 취침 154~318Wh,
         한전 2026년 4분기 151.4·258.2·363.0원/kWh로 월 2,080~9,725원,
         표면 39~64℃·편차 0.4~10.5℃·발열 12~49분, 37℃ 이하·화재 2,354건
  ② 전자레인지 출력과 용기 — 700W·1000W 시간 환산, 금속·PS·PET
       — 출력 700/1000W vs 소비전력 1,050~1,570W, t×W1÷W2 환산, 1,570W 3분
         11.9·20.3·28.5원, 식약처 PP·HDPE·C-PET·내열PS / PET·PS·멜라민·금속 불가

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
WHITE = (255, 255, 255)
PURPLE = (88, 60, 122)
PURPLE_BG = (238, 233, 245)
GOLD = (154, 112, 38)
GOLD_BG = (248, 240, 222)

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
        print(f"  ! OVERFLOW {tag or s[:24]!r}: {xy[0] + w:.0f} > {limit}")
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
    d.text((R, h - 70), note, font=f(15), fill=SUB, anchor="ra")


def canvas(h, kicker, line1, line2, sub=None):
    img = Image.new("RGB", (W, h), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, h)
    text(d, (M, 44), kicker, 23, ACCENT, R, bold=True)
    y = 76
    text(d, (M - 2, y), line1, 38, INK, R + 20, bold=True)
    y += 49
    if line2:
        text(d, (M - 2, y), line2, 38, INK, R + 20, bold=True)
        y += 49
    if sub:
        n = len(wrap(d, sub, 20, R - M))
        para(d, (M, y + 6), sub, 20, SUB, R - M, 1.36)
        y += 6 + int(20 * 1.36) * n
    return img, d, y + 24


def box(d, y, h, fill, title, body, tcol, bcol, tsz=16, bsz=14):
    d.rounded_rectangle([M, y, R, y + h], radius=12, fill=fill)
    text(d, (M + 18, y + 10), title, tsz, tcol, R - 18, bold=True)
    para(d, (M + 18, y + 38), body, bsz, bcol, R - M - 36, 1.34)
    return y + h


def card3(d, y, h, items):
    """세 칸 지표 카드: items = [(big, small, color), ...]"""
    gap = 12
    cw = (R - M - gap * 2) // 3
    for i, (big, small, col) in enumerate(items):
        x0 = M + i * (cw + gap)
        d.rounded_rectangle([x0, y, x0 + cw, y + h], radius=12, fill=WHITE, outline=LINE, width=1)
        d.rectangle([x0, y, x0 + 6, y + h], fill=col)
        text(d, (x0 + 18, y + 14), big, 27, col, x0 + cw - 8, bold=True)
        para(d, (x0 + 18, y + 54), small, 13, SUB, cw - 28, 1.32)
    return y + h


def grouped_bars(d, y, groups, colors, vmax, bh=210, fmt=lambda v: f"{v:,}"):
    """groups = [(head, sub, [v1, v2, v3]), ...] — 4그룹 × 3막대."""
    x0 = M + 6
    gw = (R - M - 4) // len(groups)
    bw, bgap = 30, 5
    for i, (head, sub, vals) in enumerate(groups):
        gx = x0 + i * gw
        text(d, (gx, y), head, 15, INK, gx + gw, bold=True)
        text(d, (gx, y + 20), sub, 11, SUB, gx + gw)
        bx = gx + (gw - (bw * 3 + bgap * 2)) // 2
        base = y + 46 + bh
        for j, v in enumerate(vals):
            hgt = max(2, int(bh * v / vmax))
            xx = bx + j * (bw + bgap)
            d.rounded_rectangle([xx, base - hgt, xx + bw, base], radius=6, fill=colors[j])
            lab = fmt(v)
            lw = tw(d, lab, 11, True)
            d.text((xx + bw / 2 - lw / 2, base - hgt - 16), lab, font=f(11, True), fill=colors[j])
    return y + 46 + bh + 26




def hbars(d, y, rows, vmax, x0=None, x1=None, bh=30, gap=72):
    """rows = [(name, sub, lo, hi, color, label), ...]; lo==hi for single bar."""
    x0 = x0 or M + 240
    x1 = x1 or R - 108
    for name, sub, lo, hi, col, lab in rows:
        text(d, (M, y), name, 16, INK, x0 - 8, bold=True)
        if sub:
            text(d, (M, y + 21), sub, 11, SUB, x0 - 8)
        d.rounded_rectangle([x0, y + 2, x1, y + 2 + bh], radius=10, fill=GREY_BG)
        if lo == hi:
            bw = max(6, int((x1 - x0) * lo / vmax))
            d.rounded_rectangle([x0, y + 2, x0 + bw, y + 2 + bh], radius=10, fill=col)
        else:
            bx1 = x0 + max(4, int((x1 - x0) * lo / vmax))
            bx2 = x0 + max(8, int((x1 - x0) * hi / vmax))
            d.rounded_rectangle([bx1, y + 2, bx2, y + 2 + bh], radius=10, fill=col)
        text(d, (x1 + 8, y + 4), lab, 17, col if col != GOLD else (126, 88, 22), R + 30, bold=True)
        y += gap
    return y


# ============================================================ ① 에어프라이어
def af_power():
    H = 1040
    img, d, y = canvas(
        H, "에어프라이어 소비전력 · 표시 W와 실측 Wh",
        "1,700W 20분은 567Wh,",
        "실측 30분은 186~416Wh",
        "한국소비자원 비교공감 제2019-16호(2019-11-26): 5~5.6L 9종, 음식물 없이 200℃·30분 무부하 186~416Wh. 표시 소비전력은 필립스 HD9257 1,700W·닌자 AF181KR 2,000W·쿠쿠 CAF-L04 1,200W(제조사 사양·설명서).",
    )
    mx = 700.0
    rows = [
        ("쿠쿠 CAF-L04 1,200W", "20분 계산 · 0.40kWh", 400, 400, BLUE, "400Wh"),
        ("필립스 HD9257 1,700W", "20분 계산 · 0.567kWh", 567, 567, BLUE, "567Wh"),
        ("닌자 AF181KR 2,000W", "20분 계산 · 0.667kWh", 667, 667, BLUE, "667Wh"),
        ("실측 30분 · 보토 CA-5L", "200℃ 무부하 · 20분 비례 124Wh", 186, 186, GREEN, "186Wh"),
        ("실측 30분 · 리빙웰 YD-AF18", "200℃ 무부하 · 20분 비례 277Wh", 416, 416, ACCENT, "416Wh"),
    ]
    y = hbars(d, y, rows, mx, bh=34, gap=78)
    y += 6
    y = box(d, y, 134, WARM_BG,
            "왜 표시 W와 실측이 다를까",
            "표시 소비전력은 히터가 최대로 켜졌을 때의 값입니다. 설정 온도에 닿으면 히터를 껐다 켜며 온도를 유지하므로, 실측 30분 186~416Wh를 시간으로 나눈 평균 전력은 372~832W입니다. 1,700W 표시의 22~49% 수준입니다(픽얼리 계산).",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 112, BLUE_BG,
            "W가 낮아도 오래 돌리면 더 씁니다",
            "1,200W × 30분 = 0.60kWh, 1,500W × 20분 = 0.50kWh, 1,700W × 20분 = 0.567kWh, 2,000W × 20분 = 0.667kWh. 예열하지 않아도 된다고 안내하는 제품(필립스 HD9640 설명서)이 있고, 시간을 줄이는 쪽이 W를 낮추는 것보다 직접적입니다.",
            BLUE, (52, 74, 104), bsz=13)
    brand(d, H, "소비자원 2019-16 · 제조사 사양")
    out = os.path.join(IMG, "af-fig-power.png")
    img.save(out, optimize=True)
    print(out, img.size)


def af_cost():
    H = 1130
    img, d, y = canvas(
        H, "에어프라이어 전기요금 — 2026년 12월 한전 요금",
        "1,700W 20분은 86·146·206원,",
        "하루 1회 한 달 2,574~6,171원",
        "한전 주택용 전력(저압) 2026년 4분기, 마지막 1kWh 단가 151.4·258.2·363.0원(부가세·기금 포함). 제조사 표시 소비전력을 20분 내내 쓴다는 상한 계산(픽얼리).",
    )
    colors = [GREEN, GOLD, ACCENT]
    lx = M
    for lab, col in [("1단계 151.4원", GREEN), ("2단계 258.2원", GOLD), ("3단계 363.0원", ACCENT)]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 30
    text(d, (M, y), "① 1회 요금 (20분)", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("1,200W", "0.40kWh", [61, 103, 145]),
        ("1,500W", "0.50kWh", [76, 129, 182]),
        ("1,700W", "0.567kWh", [86, 146, 206]),
        ("2,000W", "0.667kWh", [101, 172, 242]),
    ], colors, 280, bh=105, fmt=lambda v: f"{v:g}")
    text(d, (M, y), "② 하루 1회 × 30일", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("1,200W", "12kWh", [1817, 3098, 4356]),
        ("1,500W", "15kWh", [2271, 3873, 5445]),
        ("1,700W", "17kWh", [2574, 4389, 6171]),
        ("2,000W", "20kWh", [3028, 5164, 7260]),
    ], colors, 8000, bh=140, fmt=lambda v: f"{v:,}")
    y += 4
    y = box(d, y, 112, GREEN_BG,
            "소비자원 실측 186~416Wh로 바꾸면 더 적습니다",
            "200℃ 무부하 30분 186~416Wh → 1회 28·48·68원 ~ 63·107·151원. 월 20회면 3.72~8.32kWh로 563·961·1,350원 ~ 1,260·2,148·3,020원. 20분으로 비례하면 124~277Wh로 19~101원입니다(픽얼리 계산).",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 132, WARM_BG,
            "400kWh 벽을 조심하십시오",
            "300kWh 쓰는 집이 1,700W 매일 20분(월 17kWh)을 더해 317kWh가 되면 청구액은 57,760원에서 62,140원으로 +4,380원입니다. 390kWh 집이면 407kWh로 넘어가 기본요금 1,600→7,300원까지 붙어 +11,540원입니다. 16A 멀티탭(3,520W)에 2,000W 에어프라이어와 1,570W 전자레인지(합 3,570W)를 함께 꽂지 마십시오.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "한전 요금표 · 소비자원 2019-16")
    out = os.path.join(IMG, "af-fig-cost.png")
    img.save(out, optimize=True)
    print(out, img.size)


def af_safety():
    H = 1130
    img, d, y = canvas(
        H, "에어프라이어 안전 · 화재·과열 170건",
        "5년 490건 중 34.7%가",
        "화재·발연·과열입니다",
        "국가기술표준원·국립소방연구원·한국소비자원 안전사용 캠페인(2026-07-01), 소비자위해감시시스템(CISS) 2021.1~2026.4 가정용 에어프라이어 490건. 외부 표면 최고온도는 소비자원 2019-16(73~141℃).",
    )
    y = card3(d, y, 100, [
        ("490건", "5년 안전사고 (CISS)", ACCENT),
        ("170건", "화재·발연·과열 34.7%", GOLD),
        ("73~141℃", "작동 중 외부 표면", BLUE),
    ])
    y += 18
    text(d, (M, y), "안전수칙 4가지 (2026-07-01 3개 기관 공동)", 17, INK, bold=True)
    y += 30
    rules = [
        ("1", "종이호일만 넣고 예열하지 않기", "가벼운 종이호일이 열풍에 날려 열선에 닿으면 발연·화재."),
        ("2", "작동 중·직후 바스켓·본체 만지지 않기", "표면 73~141℃. 손잡이와 주방용 장갑을 씁니다."),
        ("3", "열풍 배출구 공간 확보, 가연물 멀리", "수건·종이·비닐을 가까이 두지 않습니다."),
        ("4", "설명서의 온도·시간 지키기", "고온 장시간 조리는 과열·발연 위험을 키웁니다."),
    ]
    for num, head, body in rules:
        d.rounded_rectangle([M, y, R, y + 58], radius=10, fill=WHITE, outline=LINE, width=1)
        d.rounded_rectangle([M, y, M + 44, y + 58], radius=10, fill=ACCENT)
        d.text((M + 22, y + 26), num, font=f(22, True), fill=WHITE, anchor="mm")
        text(d, (M + 58, y + 7), head, 15, INK, R - 12, bold=True)
        text(d, (M + 58, y + 30), body, 12, (84, 86, 92), R - 12)
        y += 64
    y += 6
    y = box(d, y, 108, BLUE_BG,
            "배출구 간격은 설명서마다 다릅니다",
            "필립스 HD9257: 양옆·뒤·위 10cm 이상 · 쿠쿠 CAF-E0810TW: 배기구와 벽 10cm 이상 · 닌자 AF181KR: 사방과 위 15cm. 밀폐된 수납장 안에서 쓰지 않습니다. 소비자원 2019: 측면·후면에 충분한 여유 공간.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 120, WARM_BG,
            "전원 — 1,700W는 7.7A, 2,000W는 9.1A",
            "쿠쿠 CAF-L04 설명서는 '접지가 된 정격 15A 이상 220V 전용 콘센트'에 꽂고 한 콘센트에 여러 제품을 동시에 꽂지 말라고 합니다. 16A 멀티탭(3,520W)의 80% 안전선은 2,816W입니다. 2,000W + 전자레인지 1,570W = 3,570W로 정격도 넘습니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "국표원·소방연구원·소비자원 2026-07")
    out = os.path.join(IMG, "af-fig-safety.png")
    img.save(out, optimize=True)
    print(out, img.size)


def af_clean():
    H = 1130
    img, d, y = canvas(
        H, "에어프라이어 세척·코팅 · 순서와 금지",
        "코팅은 1,000회 미만에",
        "내부 금속 면이 드러납니다",
        "한국소비자원 2019-16: 5~5.6L 9종 모두 부직포 수세미(2kg) 반복 마찰 1,000회 미만에서 금속 노출. 주 2회 세척(1회 20회 문지름)이면 약 6개월. 품질 상담 56건 중 코팅 관련 20건(36%).",
    )
    steps = [
        ("1", "전원을 끄고 식힙니다", "물기 없는 손으로 플러그를 뽑고 완전히 식힙니다. 필립스 HD9640은 약 30분."),
        ("2", "분리 부품을 불립니다", "세제 푼 뜨거운 물에 10~15분(쿠쿠·필립스). 음식물이 불으면 더 쉽게 떨어집니다."),
        ("3", "부드러운 스펀지로 닦습니다", "중성세제. 철 수세미·금속 주걱·연마제는 코팅을 벗깁니다."),
        ("4", "본체와 발열부는 가볍게", "본체는 물에 담그지 않기. 발열부는 식은 뒤 표면만 가볍게 닦기."),
        ("5", "완전히 말려 조립합니다", "물기 남김 없이. 장시간 물에 담가 두면 부속품에 녹(쿠쿠 CAF-L04)."),
    ]
    for num, head, body in steps:
        d.rounded_rectangle([M, y, R, y + 68], radius=12, fill=WHITE, outline=LINE, width=1)
        d.rounded_rectangle([M, y, M + 50, y + 68], radius=12, fill=GREEN)
        d.text((M + 25, y + 33), num, font=f(24, True), fill=WHITE, anchor="mm")
        text(d, (M + 66, y + 10), head, 16, INK, R - 16, bold=True)
        para(d, (M + 66, y + 34), body, 12, (84, 86, 92), R - M - 84, 1.3)
        y += 74
    y += 6
    y = box(d, y, 120, WARM_BG,
            "하지 말 것 — 화재·손상으로 이어집니다",
            "바스켓에 기름을 채우지 않기(화재) · 남은 요리를 오래 방치하지 않기(코팅 손상) · 본체에 물을 직접 뿌리거나 담그지 않기 · 열선에 긴 막대·집게를 넣지 않기 · 거친 솔·철 수세미·연마성 세제 금지(쿠쿠·필립스 설명서, 소비자원).",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 110, GREEN_BG,
            "식기세척기 — 내 모델·부품 표시를 먼저 확인",
            "쿠쿠 CAF-L04·CAF-D07 시리즈는 바스켓과 바스켓 그릴팬, 필립스 HD9640은 팬·바구니·액세서리, 닌자 AF181KR은 바스켓·크리스피 플레이트가 식기세척기 사용 가능입니다. 설명서에 허용 표시가 없으면 손세척이 안전합니다.",
            GREEN, (34, 78, 70), bsz=13)
    brand(d, H, "소비자원 2019-16 · 제조사 설명서")
    out = os.path.join(IMG, "af-fig-clean.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 냉장고
def rf_temp():
    H = 980
    img, d, y = canvas(
        H, "냉장고 적정 온도 · 식약처 기준과 위치별 온도",
        "냉장 5℃ 이하, 냉동 -18℃ 이하,",
        "용량의 70% 이하로 채웁니다",
        "식약처(2025-08-01 보도자료·식품안전나라): 냉장식품 5℃ 이하, 냉동식품 -18℃ 이하, 전체 용량의 70% 이하. 소비자원 2022 시험 동일 설정은 냉장 3℃·냉동 -18℃, LG 제품 출하 설정도 3℃/-18℃.",
    )
    y = card3(d, y, 100, [
        ("5℃ 이하", "냉장 보관 기준 (식약처)", GREEN),
        ("-18℃ 이하", "냉동 보관 기준 (식약처)", BLUE),
        ("70% 이하", "적재 상한 (식약처·소비자원)", ACCENT),
    ])
    y += 20
    text(d, (M, y), "냉장고 위치별 온도 — 낮은 순서 (식약처)", 16, INK, bold=True)
    y += 32
    zones = [
        ("냉동실 안쪽", "가장 낮음 · 장기 보관·밀봉 식품", BLUE),
        ("냉동실 문 쪽", "온도 변화 큼", (74, 116, 160)),
        ("냉장실 안쪽", "3~5℃ · 기본 보관", GREEN),
        ("냉장 채소칸", "야채·과일", (86, 140, 116)),
        ("냉장실 문 쪽", "온도 변화 가장 큼 · 금방 먹을 것", GOLD),
    ]
    boxw = (R - M - 4 * 8) // 5
    for i, (name, sub, col) in enumerate(zones):
        x0 = M + i * (boxw + 8)
        d.rounded_rectangle([x0, y, x0 + boxw, y + 96], radius=10, fill=WHITE, outline=LINE, width=1)
        d.rectangle([x0, y, x0 + boxw, y + 8], fill=col)
        text(d, (x0 + 8, y + 18), name, 13, col, x0 + boxw - 4, bold=True)
        para(d, (x0 + 8, y + 44), sub, 11, SUB, boxw - 14, 1.3)
    y += 112
    y = box(d, y, 122, GREEN_BG,
            "70%만 채우는 이유 — 찬 공기가 돌 자리를 남깁니다",
            "식약처는 냉장고를 적정 온도로 유지하려면 전체 용량의 70% 이하로 쓰라고 안내합니다. 소비자원 구매 가이드도 '원활한 냉기 순환을 위해 용량의 70% 이하'를 권합니다. 800L 냉장고라면 560L까지가 기준입니다.",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 140, WARM_BG,
            "보관 — 교차오염과 온도 이탈을 막습니다",
            "식약처: 육류·어류는 핏물이 새지 않게 밀폐용기에 담아 가장 아래 칸에 · 오래 둘 식품은 밀봉해 냉동실 안쪽에 · 문 쪽에는 금방 먹을 것 · 남은 음식은 식혀서 넣고 먹을 때 70℃에서 3분 이상 재가열 · 냉장고는 최소 한 달에 한 번 청소. 냉장 식품의 보존·유통 기준은 0~10℃입니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "식약처 2025-08-01 · 소비자원 2022-17")
    out = os.path.join(IMG, "rf-fig-temp.png")
    img.save(out, optimize=True)
    print(out, img.size)


def rf_month():
    H = 1250
    img, d, y = canvas(
        H, "냉장고 월간 전력량과 전기요금 · 800L 6종",
        "월 26.3~41.4kWh,",
        "누진 1~3단계 3,982~15,028원",
        "한국소비자원 비교공감 제2022-17호(2022-10-18): 800L급 6종, 주위 16·25·32℃ 평균, 초기 설정 26.3~41.4kWh·동일 설정(3℃/-18℃) 26.3~38.3kWh. 한전 주택용 저압 2026년 4분기 151.4·258.2·363.0원(픽얼리 계산).",
    )
    text(d, (M, y), "① 월간 소비전력량 (초기 설정 · 괄호는 동일 설정)", 16, INK, bold=True)
    y += 30
    rows = [
        ("LG M872GBB041", "4도어 870L · 26.3 (26.3)", 26.3, 26.3, GREEN, "26.3kWh"),
        ("삼성 RS84T508115", "양문 846L · 30.3 (28.1)", 30.3, 30.3, BLUE, "30.3kWh"),
        ("LG S834BW35", "양문 832L · 31.7 (31.7)", 31.7, 31.7, BLUE, "31.7kWh"),
        ("삼성 RF85B91F1AP", "4도어 856L · 33.5 (29.4)", 33.5, 33.5, BLUE, "33.5kWh"),
        ("위니아 BWRG818EPJAA1", "양문 802L · 34.6 (32.1)", 34.6, 34.6, GOLD, "34.6kWh"),
        ("위니아 WWRW928ESGAC1", "4도어 870L · 41.4 (38.3)", 41.4, 41.4, ACCENT, "41.4kWh"),
    ]
    y = hbars(d, y, rows, 45.0, bh=26, gap=56)
    y += 2
    colors = [GREEN, GOLD, ACCENT]
    lx = M
    for lab, col in [("1단계 151.4원", GREEN), ("2단계 258.2원", GOLD), ("3단계 363.0원", ACCENT)]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 30
    text(d, (M, y), "② 월 전기요금 (초기 설정 kWh 기준)", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("26.3kWh", "최소", [3982, 6791, 9547]),
        ("31.7kWh", "", [4799, 8185, 11507]),
        ("38.3kWh", "동일 최대", [5799, 9889, 13903]),
        ("41.4kWh", "최대", [6268, 10689, 15028]),
    ], colors, 16000, bh=120, fmt=lambda v: f"{v:,}")
    y += 4
    y = box(d, y, 108, BLUE_BG,
            "LG 디오스 S834MEE111(832L·1등급)은 월 40.2kWh",
            "LG 공식 사양 표시값입니다(2024-04). 40.2kWh면 월 6,086·10,380·14,593원입니다. 같은 832L라도 소비자원 시험의 S834BW35는 31.7kWh였습니다. 등급이 같아도 용량·연식·설정에 따라 월간 kWh를 따로 봐야 합니다.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 128, WARM_BG,
            "41.4kWh → 26.3kWh 교체 시 — 한 달 15.1kWh 절감",
            "15.1kWh 절감은 1·2·3단계에서 월 2,286·3,899·5,481원, 연 27,434·46,786·65,776원입니다(픽얼리 계산). 소비자원이 1kWh당 160원으로 환산한 '연 최대 29,000원 절감'과 같은 방향입니다. 390kWh 집에 26.3kWh가 더해져 416.3kWh가 되면 청구액은 80,940→95,850원(+14,910원)으로, 기본요금 1,600→7,300원이 크게 작용합니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "소비자원 2022-17 · LG 사양 · 한전 요금표")
    out = os.path.join(IMG, "rf-fig-month.png")
    img.save(out, optimize=True)
    print(out, img.size)


def rf_ambient():
    H = 1130
    img, d, y = canvas(
        H, "주위 온도 16℃ → 32℃ · 최대 2.7배",
        "같은 냉장고도 여름엔",
        "전력량이 2~2.7배로 늘어납니다",
        "한국소비자원 2022-17: 800L 6종, 초기 설정, 주위 온도 16·25·32℃ 월간소비전력량(kWh). 16→32℃에서 4도어형 1.9~2.4배, 양문형 2.4~2.7배. 2018-16 시험(800L 6종)도 2.1~2.7배였습니다.",
    )
    colors = [GREEN, GOLD, ACCENT]
    lx = M
    for lab, col in [("16℃", GREEN), ("25℃", GOLD), ("32℃", ACCENT)]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 32
    y = grouped_bars(d, y, [
        ("삼성 RF85", "4도어 · 2.0배", [22.7, 31.7, 46.2]),
        ("위니아 WWR", "4도어 · 2.4배", [26.1, 35.6, 62.5]),
        ("LG M872", "4도어 · 2.3배", [16.1, 25.4, 37.4]),
        ("삼성 RS84", "양문 · 2.5배", [18.4, 27.4, 45.2]),
        ("위니아 BWR", "양문 · 2.7배", [20.5, 27.1, 56.3]),
        ("LG S834", "양문 · 2.6배", [18.1, 30.2, 46.7]),
    ], colors, 70, bh=250, fmt=lambda v: f"{v:g}")
    y += 4
    y = box(d, y, 138, WARM_BG,
            "32℃와 16℃의 차이를 요금으로 보면",
            "위니아 BWRG818EPJAA1: 20.5→56.3kWh, 월 35.8kWh 증가 → 3단계 단가로 월 12,995원. LG S834BW35는 28.6kWh 증가로 10,382원, LG M872GBB041은 21.3kWh 증가로 7,732원입니다(픽얼리 계산, 363.0원 기준). 소비자원은 '주위 온도가 높은 여름철에는 문을 여는 횟수를 줄이거나 통풍이 잘되는 공간에 설치'하라고 안내합니다.",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 118, BLUE_BG,
            "여름(7~8월)은 단가가 아니라 구간 경계가 다릅니다",
            "주택용 저압 누진은 7~8월에 200·400kWh가 아니라 300·450kWh에서 단계가 바뀝니다. 단가(120.0·214.6·307.3원)는 같지만, 같은 250kWh도 여름에는 1단계에 머물 수 있어 냉장고의 여름 추가분을 계산할 때 구간 경계를 함께 봐야 합니다. 12~2월은 1,000kWh 초과분에 슈퍼유저 736.2원(부가세·기금 포함 847.5원).",
            BLUE, (52, 74, 104), bsz=13)
    brand(d, H, "소비자원 2022-17 · 2018-16")
    out = os.path.join(IMG, "rf-fig-ambient.png")
    img.save(out, optimize=True)
    print(out, img.size)


def rf_install():
    H = 1180
    img, d, y = canvas(
        H, "냉장고 설치·관리 — 간격·온도·적재·청소",
        "옆·뒤 5~10cm, 주위 5~43℃,",
        "뒷면 먼지는 1년에 한 번 청소",
        "삼성전자서비스(2026-10-01 설치·10-02 청소), LG전자 설명서 MFL71817238·MFL68823704, LG 고객지원 설치 안내, 식약처·소비자원 기준을 정리했습니다.",
    )
    y = card3(d, y, 100, [
        ("5cm", "삼성 권장 옆·뒤 간격", GREEN),
        ("10cm", "LG 설명서 벽·천장 간격", BLUE),
        ("5~43℃", "설치 장소 주위 온도", GOLD),
    ])
    y += 18
    text(d, (M, y), "설치 체크리스트", 16, INK, bold=True)
    y += 30
    items = [
        ("간격", "삼성 옆·뒤 각 약 5cm, LG 설명서는 벽면·천장에서 최소 10cm. 모델 설명서가 우선입니다."),
        ("장소", "바닥이 단단하고 평평한 곳 · 습기 적고 통풍 잘되는 곳 · 직사광선·가스레인지 옆 피하기."),
        ("전원", "벽면 단독 콘센트. 멀티탭은 접지·250V/15A 이상에 냉장고 단독으로(LG 고객지원)."),
        ("먼지", "뒷면 기계실은 1년에 한 번 진공청소기로 먼지 제거(삼성). 덮개는 임의 분해 금지."),
    ]
    for head, body in items:
        d.rounded_rectangle([M, y, R, y + 56], radius=10, fill=WHITE, outline=LINE, width=1)
        text(d, (M + 14, y + 16), head, 15, ACCENT, M + 90, bold=True)
        text(d, (M + 86, y + 8), body, 12, (50, 52, 58), R - 10)
        y += 62
    y += 4
    y = box(d, y, 112, WARM_BG,
            "문 여는 값과 성에",
            "한전 지원 콘텐츠(2026-07)의 단순 환산: 냉장실 문 1회 약 1원, 냉동실 1회 약 2원. 하루 50+10회면 월 약 2,100원입니다. 성에는 1cm쯤 쌓이면 성에제거 모드(삼성) 또는 전원 분리 자연 해동(여름 약 2시간·겨울 약 6시간). 칼·송곳·드라이기 금지(냉매 배관 손상).",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 108, GREEN_BG,
            "청소 — 한 달에 한 번, 물기 없이",
            "플러그를 뽑고 중성세제와 부드러운 행주로 안쪽·부속품. 고무패킹은 중성세제 행주, 홈은 면봉, 곰팡이는 주방세제를 칫솔에 묻혀 닦습니다. 락스·아세톤·시너·알코올·벤젠·거친 수세미 금지(삼성).",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 96, BLUE_BG,
            "정격 W × 24시간은 쓰지 마십시오",
            "800~900L 양문형 정격은 100~150W 정도로 알려져 있습니다. 100W × 24시간 × 30일 = 72kWh지만, 2022년 시험 실측은 26.3~41.4kWh로 37~58%입니다. 내 냉장고는 라벨의 월간소비전력량(kWh/월)으로 확인합니다.",
            BLUE, (52, 74, 104), bsz=13)
    brand(d, H, "삼성·LG·식약처·소비자원")
    out = os.path.join(IMG, "rf-fig-install.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 썸네일·OG
def thumb(name, kicker, l1, l2, chips, note, accent=ACCENT, kind="none"):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=accent)

    text(d, (72, 78), kicker, 28, accent, bold=True)
    text(d, (70, 148), l1, 68, PAPER, 960, bold=True)
    text(d, (70, 236), l2, 68, PAPER, 960, bold=True)
    text(d, (72, 344), note, 25, SUB, 960)

    cy = 446
    for c in chips:
        wd = tw(d, c, 25)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 56], radius=28, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(25), fill=(228, 224, 216))
        cy += 72

    if kind == "af":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "표시 W와 실측 30분", 20, (226, 222, 214), bx + 496, bold=True)
        rows = [
            ("닌자 2,000W · 20분", 667, ACCENT, "667Wh"),
            ("필립스 1,700W · 20분", 567, GOLD, "567Wh"),
            ("쿠쿠 1,200W · 20분", 400, BLUE, "400Wh"),
            ("실측 30분 186~416Wh", 416, GREEN, "186~416Wh"),
        ]
        yy = by + 70
        for lab, v, col, val in rows:
            text(d, (bx + 26, yy), lab, 17, (226, 222, 214), bx + 360, bold=True)
            text(d, (bx + 392, yy), val, 17, col, bx + 504, bold=True)
            bw = int(430 * v / 700)
            d.rounded_rectangle([bx + 26, yy + 28, bx + 456, yy + 50], radius=8, fill=(62, 66, 74))
            d.rounded_rectangle([bx + 26, yy + 28, bx + 26 + max(8, bw), yy + 50], radius=8, fill=col)
            yy += 62
        d.line([(bx + 26, by + 328), (bx + 494, by + 328)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 342), "1,700W 20분 = 86·146·206원", 20, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 374), "하루 1회 한 달 2,574~6,171원", 17, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 406), "종이호일만 넣고 예열 금지", 17, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 434), "표면 73~141℃ · 코팅 1,000회 미만", 16, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 474), "에어프라이어 전기·세척·안전 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")
    elif kind == "rf":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "800L 냉장고 월간 전력량", 20, (226, 222, 214), bx + 496, bold=True)
        rows = [
            ("LG M872", 26.3, GREEN, "26.3kWh"),
            ("LG S834", 31.7, BLUE, "31.7kWh"),
            ("위니아 WWR", 41.4, ACCENT, "41.4kWh"),
        ]
        yy = by + 74
        for lab, v, col, val in rows:
            text(d, (bx + 26, yy), lab, 18, (226, 222, 214), bx + 180, bold=True)
            text(d, (bx + 366, yy), val, 18, col, bx + 504, bold=True)
            bw = int(290 * v / 45)
            d.rounded_rectangle([bx + 26, yy + 28, bx + 316, yy + 50], radius=8, fill=(62, 66, 74))
            d.rounded_rectangle([bx + 26, yy + 28, bx + 26 + max(8, bw), yy + 50], radius=8, fill=col)
            yy += 62
        d.line([(bx + 26, by + 270), (bx + 494, by + 270)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 284), "냉장 3℃ · 냉동 -18℃ · 70% 적재", 20, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 318), "월 3,982~15,028원 (누진 1~3단계)", 18, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 350), "주위 16→32℃ 최대 2.7배", 18, GOLD, bx + 500, bold=True)
        text(d, (bx + 26, by + 388), "옆·뒤 5~10cm · 주위 5~43℃", 17, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 416), "뒷면 먼지 1년 1회 · 월 1회 청소", 17, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 474), "냉장고 온도·전기요금·관리 가이드 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")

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
    text(d, (62, 108), l1, 46, PAPER, w - 100, bold=True)
    text(d, (62, 168), l2, 46, PAPER, w - 100, bold=True)
    text(d, (64, 266), note, 21, SUB, w - 100)

    cy = 218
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
    af_power()
    af_cost()
    af_safety()
    af_clean()
    rf_temp()
    rf_month()
    rf_ambient()
    rf_install()

    thumb("thumb-af.png", "KITCHEN · AIR FRYER GUIDE", "1,700W 20분은 86~206원,",
          "실측은 표시 W의 절반",
          ["정격 1,700W 20분 = 567Wh, 실측 30분 186~416Wh", "화재·발연·과열 5년 170건 (34.7%)", "코팅 1,000회 미만에 금속 노출"],
          "에어프라이어 전기요금·세척·안전 — 1,700W 20분 86~206원", accent=ACCENT, kind="af")
    thumb("thumb-rf.png", "KITCHEN · REFRIGERATOR GUIDE", "냉장 3℃·냉동 -18℃,",
          "800L 월 26~41kWh",
          ["누진 1~3단계 월 3,982~15,028원", "주위 16→32℃ 최대 2.7배", "70% 적재 · 5~10cm 간격 · 월 1회 청소"],
          "냉장고 적정 온도·전기요금·관리 — 800L 26~41kWh와 70% 적재", accent=BLUE, kind="rf")

    og_card("og-af.png", "구매 가이드 · 주방 가전", "에어프라이어 1,700W 20분은 86~206원,",
            "실측은 표시 W의 절반, 화재·과열 170건",
            "제휴 링크 없는 정보성 가이드 · 2026-12-29 기준",
            ["실측 30분 186~416Wh", "화재·발연·과열 5년 170건", "코팅 1,000회 미만에 금속 노출"], accent=ACCENT)
    og_card("og-rf.png", "구매 가이드 · 주방 가전", "냉장 3℃·냉동 -18℃, 800L 월 26~41kWh,",
            "누진 1~3단계 월 3,982~15,028원",
            "제휴 링크 없는 정보성 가이드 · 2026-12-29 기준",
            ["주위 16→32℃ 최대 2.7배", "70% 적재 · 5~10cm 간격", "뒷면 먼지 1년 1회 · 월 1회 청소"], accent=BLUE)
