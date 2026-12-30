#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-30)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 드럼세탁기 통세척·전기요금 — 40℃ 401Wh vs 냉수 91Wh, 월 1회 통세척
       — 소비자원 2020-20: 5종 40℃ 표준 224~626Wh, 냉수 66~120Wh, 이불 100~488Wh,
         평균 401Wh vs 91Wh(4.4배), 물 73~105L. 삼성·LG 설명서 청소 주기.
  ② 빔프로젝터 거리·밝기 — 투사비(throw ratio)와 ANSI 루멘·fL
       — 소비자원 2023-09-20 휴대용 7종 표시 vs 실측(152~388 ANSI, 3.2~6.5배 차),
         LG HU710PB·PF510Q·삼성 더 프리스타일 2세대 투사비 1.2, SMPTE 196M 16 fL.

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
    gap = 12
    cw = (R - M - gap * 2) // 3
    for i, (big, small, col) in enumerate(items):
        x0 = M + i * (cw + gap)
        d.rounded_rectangle([x0, y, x0 + cw, y + h], radius=12, fill=WHITE, outline=LINE, width=1)
        d.rectangle([x0, y, x0 + 6, y + h], fill=col)
        text(d, (x0 + 18, y + 14), big, 27, col, x0 + cw - 8, bold=True)
        para(d, (x0 + 18, y + 54), small, 13, SUB, cw - 28, 1.32)
    return y + h


def grouped_bars(d, y, groups, colors, vmax, bh=210, fmt=lambda v: f"{v:,}", nb=3):
    """groups = [(head, sub, [v1, v2, ...]), ...]"""
    x0 = M + 6
    gw = (R - M - 4) // len(groups)
    bw, bgap = 30 if nb == 3 else 44, 5
    for i, (head, sub, vals) in enumerate(groups):
        gx = x0 + i * gw
        text(d, (gx, y), head, 15, INK, gx + gw, bold=True)
        text(d, (gx, y + 20), sub, 11, SUB, gx + gw)
        bx = gx + (gw - (bw * nb + bgap * (nb - 1))) // 2
        base = y + 46 + bh
        for j, v in enumerate(vals):
            hgt = max(2, int(bh * v / vmax))
            xx = bx + j * (bw + bgap)
            d.rounded_rectangle([xx, base - hgt, xx + bw, base], radius=6, fill=colors[j])
            lab = fmt(v)
            lw = tw(d, lab, 11, True)
            d.text((xx + bw / 2 - lw / 2, base - hgt - 16), lab, font=f(11, True), fill=colors[j])
    return y + 46 + bh + 26


def hbars(d, y, rows, vmax, x0=None, x1=None, bh=30, gap=72, show_mid=False):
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


def table(d, y, cols, rows, widths, hh=44, rh=46, head_bg=DARK, zebra=GREY_BG, fsz=16):
    """간단한 표. cols = [제목...], rows = [[셀...]...] (첫 셀은 굵게)."""
    x = M
    tot = sum(widths)
    scale = (R - M) / tot
    ws = [int(w * scale) for w in widths]
    d.rounded_rectangle([M, y, R, y + hh], radius=10, fill=head_bg)
    xx = M
    for c, w in zip(cols, ws):
        text(d, (xx + 12, y + 12), c, fsz - 2, WHITE, xx + w - 4, bold=True)
        xx += w
    y += hh
    for i, row in enumerate(rows):
        if i % 2 == 1:
            d.rectangle([M, y, R, y + rh], fill=zebra)
        xx = M
        for j, (cell, w) in enumerate(zip(row, ws)):
            text(d, (xx + 12, y + 12), str(cell), fsz, INK if j == 0 else DARK, xx + w - 4, bold=(j == 0))
            xx += w
        y += rh
    d.rectangle([M, y, R, y + 2], fill=LINE)
    return y + 12


# ============================================================ ① 드럼세탁기
def wm_power():
    H = 1090
    img, d, y = canvas(
        H, "드럼세탁기 소비전력 · 40℃ 표준과 냉수",
        "40℃ 표준 401Wh, 냉수 91Wh —",
        "4.4배 차이입니다",
        "한국소비자원 비교공감 제2020-20호(2020-12-07): 드럼세탁기 5종, 표준 면 시험포 3.6kg, 액체세제, 공급수 20℃. 40℃ 표준 224~626Wh(최대 2.8배), 냉수 66~120Wh(최대 1.8배), 이불코스 100~488Wh(최대 4.9배).",
    )
    y = card3(d, y, 100, [
        ("401Wh", "40℃ 표준 평균 (5종)", ACCENT),
        ("91Wh", "냉수 표준 평균 (5종)", GREEN),
        ("4.4배", "40℃ ÷ 냉수 소비전력량", BLUE),
    ])
    y += 20
    text(d, (M, y), "제품별 1회 소비전력량 — 40℃ 표준코스", 16, INK, bold=True)
    y += 30
    mx = 650.0
    rows = [
        ("LG F21VDZ 21kg", "냉수 72Wh", 224, 224, GREEN, "224Wh"),
        ("삼성 WF21T6300 21kg", "냉수 84Wh", 262, 262, BLUE, "262Wh"),
        ("삼성 WF14F5K3 14kg", "냉수 66Wh", 389, 389, BLUE, "389Wh"),
        ("LG F14WQT 14kg", "냉수 115Wh", 504, 504, GOLD, "504Wh"),
        ("위니아 DWD-15 15kg", "냉수 120Wh", 626, 626, ACCENT, "626Wh"),
    ]
    y = hbars(d, y, rows, mx, bh=30, gap=68)
    y += 2
    y = box(d, y, 122, GREEN_BG,
            "수온만 낮춰도 4분의 1로 줄어듭니다",
            "소비자원 시험에서 냉수 표준코스는 40℃ 표준코스보다 세탁성능에 큰 차이가 없었고, 세탁시간은 대체로 늘었지만 에너지는 4.4배 적게 썼습니다. '오염이 적다면 냉수 세탁'을 권합니다. 40℃ 표준 평균 401Wh ÷ 냉수 평균 91Wh = 4.4배, 310Wh 차이입니다(픽얼리 계산).",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 118, WARM_BG,
            "이불코스는 100~488Wh — 제품 간 4.9배",
            "퀸(Q)사이즈 이불(약 3.0kg)을 기본 설정(삼성 30℃, LG·위니아 냉수)으로 세탁한 결과입니다. 물 사용량은 40℃ 표준 73~105L(1.4배), 냉수 73~88L, 이불 101~213L(2.1배). 세탁시간은 40℃ 31분~1시간 59분, 냉수 40분~1시간 22분이었습니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "소비자원 비교공감 제2020-20호")
    out = os.path.join(IMG, "wm-fig-power.png")
    img.save(out, optimize=True)
    print(out, img.size)


def wm_cost():
    H = 1050
    img, d, y = canvas(
        H, "드럼세탁기 전기요금 — 2026년 12월 한전 요금",
        "40℃ 1회 61~146원, 냉수 14~33원",
        "매일 돌리면 월 1,821~4,367원",
        "한전 주택용 전력(저압) 2026년 4분기, 마지막 1kWh 단가 151.4·258.2·363.0원(부가세·기금 포함). 소비자원 2020-20 평균 401Wh(40℃)·91Wh(냉수)로 픽얼리 계산.",
    )
    colors = [GREEN, GOLD, ACCENT]
    lx = M
    for lab, col in [("1단계 151.4원", GREEN), ("2단계 258.2원", GOLD), ("3단계 363.0원", ACCENT)]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 30
    text(d, (M, y), "① 1회 요금 (표준코스 1회 전력량)", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("40℃ 평균", "401Wh", [61, 104, 146]),
        ("냉수 평균", "91Wh", [14, 23, 33]),
        ("40℃ 최대", "626Wh", [95, 162, 227]),
        ("냉수 최소", "66Wh", [10, 17, 24]),
    ], colors, 280, bh=100, fmt=lambda v: f"{v:g}")
    text(d, (M, y), "② 월 30회 (매일 1회)", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("40℃ 평균", "12.03kWh", [1821, 3106, 4367]),
        ("냉수 평균", "2.73kWh", [413, 705, 991]),
        ("40℃ 최대", "18.78kWh", [2843, 4849, 6817]),
        ("냉수 최소", "1.98kWh", [300, 511, 719]),
    ], colors, 9000, bh=130, fmt=lambda v: f"{v:,}")
    y += 4
    y = box(d, y, 104, GREEN_BG,
            "라벨의 '연간 에너지비용'은 160원/kWh로 계산됩니다",
            "효율관리기자재 운용규정은 드럼세탁기 연간 에너지비용을 210회 × 160원/kWh로 환산합니다. 40℃ 평균 401Wh면 연 84.2kWh로 13,474원, 냉수 91Wh면 연 19.1kWh로 3,058원입니다(소비자원 계산식).",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 132, WARM_BG,
            "390kWh 집이 40℃ 매일 1회를 더하면 — 402kWh, +9,758원",
            "390kWh로 80,940원이던 집에 40℃ 평균 12.03kWh가 더해져 400kWh를 넘으면, 10kWh까지는 258.2원, 나머지 2.03kWh는 363.0원이 붙고 기본요금이 1,600→7,300원으로 오릅니다. 80,940→90,698원(월 +9,758원, 픽얼리 계산). 물은 40℃ 1회 73~105L로 30회면 2.19~3.15톤입니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "한전 요금표 · 소비자원 2020-20")
    out = os.path.join(IMG, "wm-fig-cost.png")
    img.save(out, optimize=True)
    print(out, img.size)


def wm_clean():
    H = 1030
    img, d, y = canvas(
        H, "드럼세탁기 청소 — 통세척·고무패킹·세제함·배수필터",
        "통세척 월 1회, 고무패킹 월 1회,",
        "세제함·배수필터 주 1회",
        "삼성전자서비스(2026-06·11·12), LG전자 설명서 MFL71964311·LG 고객지원(2026-12 수정), 소비자원 2020-20을 정리했습니다.",
    )
    steps = [
        ("1", "통세척(통살균) 월 1회 — 빈 통으로", "세탁물 없이 산소계 세탁조 클리너만. LG는 약 30회 사용 후 tcL 표시(6개월 이상 쉬었으면 3회 연속). 삼성은 1~3개월에 2번 이상."),
        ("2", "고무패킹 월 1회 — 치약이나 산소계", "LG: 산소계 표백제 5g + 따뜻한 물 5L(1,000배)에 적신 천, 고무장갑. 삼성: 패킹 아랫부분을 펼쳐 이물 제거, 치약 묻힌 마른 천."),
        ("3", "세제함 주 1회 — 분리해서 칫솔로", "PUSH 버튼을 눌러 빼고 굳은 세제·찌꺼기를 칫솔로 닦습니다. 본체에 물을 뿌리지 않습니다(감전·화재)."),
        ("4", "배수필터 주 1회 이상 — 잔수 먼저", "전원 끄고 잔수 제거 호스의 마개를 열어 물을 뺀 뒤 왼쪽으로 돌려 분리, 흐르는 물에 세척. 12시 방향으로 잠급니다(누수 주의)."),
        ("5", "급수구 거름망·물순환 노즐 — 표시가 뜰 때", "물이 약하거나 1E 표시 → 수도 잠그고 급수 호스 분리, 거름망을 칫솔로. 물순환 노즐은 고무패킹 위쪽 중앙."),
        ("6", "세탁 후 문과 세제함을 열어 건조", "습기가 남으면 냄새·곰팡이. 문을 열어 완전히 마를 때까지 둡니다(삼성·LG)."),
    ]
    for num, head, body in steps:
        d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=WHITE, outline=LINE, width=1)
        d.rounded_rectangle([M, y, M + 50, y + 76], radius=12, fill=GREEN)
        d.text((M + 25, y + 37), num, font=f(24, True), fill=WHITE, anchor="mm")
        text(d, (M + 66, y + 8), head, 15, INK, R - 14, bold=True)
        para(d, (M + 66, y + 32), body, 12, (84, 86, 92), R - M - 84, 1.3)
        y += 82
    y += 2
    y = box(d, y, 126, WARM_BG,
            "세탁조 클리너 — 설명서 판본에 따라 다릅니다",
            "LG 구형 설명서(MFL68723101)는 액체 염소계 표백제 54mL를 적었지만, 최신 설명서(MFL71964311)와 고객지원은 산소계 세탁조 클리너를 권하고 염소계·산성 클리너는 변색·부식 위험으로 안내합니다. 클리너는 제조사 권장량만, 과다 투입 시 거품·누수. 통살균 코스에 세탁물을 넣으면 옷이 손상됩니다.",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 112, BLUE_BG,
            "삼성 통세척제 사용량 (설명서 표)",
            "10~13kg·물 90L → 분말 표백제 90g 또는 액체 표백제 300mL · 8.5kg·75L → 75g / 250mL · 6.0kg·55L → 55g / 180mL. 액체 표백제는 1/300로 희석합니다. 통세척 코스가 없는 모델은 표준코스 60℃에 권장 세척제를 넣어 돌립니다(삼성).",
            BLUE, (52, 74, 104), bsz=13)
    brand(d, H, "삼성전자서비스 · LG전자 설명서")
    out = os.path.join(IMG, "wm-fig-clean.png")
    img.save(out, optimize=True)
    print(out, img.size)


def wm_detergent():
    H = 1010
    img, d, y = canvas(
        H, "세제·섬유유연제 — 표준사용량과 냄새",
        "한 컵이 아니라 세탁물 무게로",
        "계량합니다 — 1컵은 7kg",
        "국가기술표준원(2010)은 세제 계량컵 1컵을 옷감 7kg, 눈금 3을 3kg으로 통일했습니다. 한국소비자원 비교공감 제2015-16호: 합성세제 7종의 표준사용량은 제품 간 최대 33% 차이.",
    )
    y = card3(d, y, 100, [
        ("7kg", "계량컵 1컵 기준 (표준화)", GREEN),
        ("33%", "세제 간 표준사용량 차이", GOLD),
        ("4개 중 3개", "살균 99.9% 표시가 40℃·2배 조건", ACCENT),
    ])
    y += 18
    text(d, (M, y), "세제를 많이 넣을 때 생기는 일", 17, INK, bold=True)
    y += 30
    items = [
        ("잔여물", "녹지 않은 세제·유연제 찌꺼기가 세탁조와 옷에 남아 냄새·곰팡이의 원인이 됩니다(LG)."),
        ("거품", "일반세탁기용 세제를 드럼에 쓰면 거품이 늘어 세척력이 떨어지고 이염 가능성이 높아집니다(소비자원)."),
        ("천연세제", "비누 같은 천연 세제는 잘 녹지 않아 분리된 때와 찌꺼기가 통에 더 쉽게 쌓여 권장하지 않습니다(LG)."),
        ("효과", "표준사용량보다 많이 써도 세탁효과는 크게 오르지 않습니다(소비자원 2015-16)."),
    ]
    for head, body in items:
        d.rounded_rectangle([M, y, R, y + 60], radius=10, fill=WHITE, outline=LINE, width=1)
        text(d, (M + 14, y + 18), head, 15, ACCENT, M + 96, bold=True)
        para(d, (M + 92, y + 9), body, 12, (50, 52, 58), R - M - 106, 1.3)
        y += 66
    y += 4
    y = box(d, y, 108, GREEN_BG,
            "표준사용량은 '세탁기 용량'이 아니라 '실제 넣은 빨래 무게'",
            "세탁기 용량이 10kg이어도 매번 10kg 기준으로 넣지 않고, 제품 뒷면의 사용량 표와 계량컵 눈금으로 실제 빨래 양에 맞춥니다. 고농축 유연제는 물에 희석해 쓰고, 유연제 투입구의 MAX 기준선은 넘기지 않습니다(LG).",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 102, WARM_BG,
            "살균 99.9% 문구의 조건을 보십시오",
            "소비자원 2015-16 시험에서 살균력 99.9%를 표시한 4개 제품 중 3개는 표준사용량의 2.0~2.2배를 40℃에서 쓴 조건이었습니다. 25℃ 상온수·표준사용량 조건은 1개뿐이었습니다. 살균 표시보다 세척력·표준사용량을 기준으로 고릅니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "소비자원 2015-16 · 표준원 · LG·삼성")
    out = os.path.join(IMG, "wm-fig-detergent.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 빔프로젝터
def pj_throw():
    H = 960
    img, d, y = canvas(
        H, "빔프로젝터 투사 거리 · 투사비(throw ratio)",
        "투사비 1.2:1이면 100인치에 2.66m,",
        "기준은 화면 '가로 폭'입니다",
        "투사 거리 = 투사비 × 화면 가로 폭. 16:9 가로 = 대각선 × 0.8716(인치 → cm는 ×2.54). LG HU710PB 표(100인치 2,657mm)·PF510Q 표(100인치 2,654mm)와 계산이 일치합니다.",
    )
    rows = [
        ("80인치", "1.77m", "1.42m", "2.13m", "2.66m", "3.54m"),
        ("100인치", "2.21m", "1.77m", "2.66m", "3.32m", "4.43m"),
        ("120인치", "2.66m", "2.13m", "3.19m", "3.98m", "5.31m"),
        ("150인치", "3.32m", "2.66m", "3.98m", "4.98m", "6.64m"),
    ]
    y = table(d, y, ["16:9 화면", "가로 폭", "0.8:1 (단초점)", "1.2:1 (휴대용)", "1.5:1 (홈시어터)", "2.0:1"], rows,
              [11, 9, 14, 14, 14, 9], hh=46, rh=50, fsz=16)
    y += 6
    y = box(d, y, 130, BLUE_BG,
            "제조사 표에서 확인한 투사비 1.2 제품들",
            "LG 시네빔 큐브 HU710PB(500 ANSI·50~120인치): 50인치 1.328m, 80인치 2.125m, 100인치 2.657m, 120인치 3.188m. LG CineBeam PF510Q: 30인치 0.795m~120인치 3.185m. 삼성 더 프리스타일 2세대(230 ANSI·30~100인치): 30인치 0.8m, 55인치 1.5m, 100인치 2.7m. 매그큐빅 L018도 1.2:1.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 132, GREEN_BG,
            "거리는 본체 뒤가 아니라 '렌즈'부터 잽니다",
            "스크린이나 벽에서 렌즈 앞까지의 거리입니다. 희망 화면의 가로 폭에 투사비를 곱해 거리를 정하고(거리 = 비 × 가로), 반대로 방 거리에서 화면을 알고 싶으면 거리 ÷ 투사비 = 가로 폭입니다. 줌이 있는 기기는 투사비가 1.32~2.15:1처럼 범위로 적히며, 그 범위 안에서 설치 거리가 정해집니다.",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 96, WARM_BG,
            "투사비 구분(업계 통용)",
            "울트라숏(<0.4) · 단초점(0.4~1.0) · 표준(1.0~2.0) · 장초점(>2.0). '4:3'이 아니라 16:9 영상 기준 가로 폭으로 계산합니다. 4:3 화면이면 가로 = 대각선 × 0.8입니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "LG·삼성 제조사 사양 · RTINGS")
    out = os.path.join(IMG, "pj-fig-throw.png")
    img.save(out, optimize=True)
    print(out, img.size)


def pj_bright():
    H = 1400
    img, d, y = canvas(
        H, "밝기(ANSI 루멘) → 화면 휘도(fL)",
        "100인치 16:9에서 16 fL를 내려면",
        "475루멘이 필요합니다",
        "휘도(fL) = 루멘 ÷ 화면 면적(ft²) × 스크린 이득. 1 fL = 3.426 cd/m²(니트). 100인치 16:9 = 2.21×1.25m = 2.76㎡ = 29.7ft². SMPTE 196M 기준 16 fL(55 cd/m²).",
    )
    y = card3(d, y, 100, [
        ("16 fL", "SMPTE 196M 기준 (55 nits)", GREEN),
        ("475 lm", "100인치 16 fL 필요량 (이득 1.0)", BLUE),
        ("30 fL", "어두운 홈시어터 SDR 상한 (업계)", GOLD),
    ])
    y += 18
    text(d, (M, y), "100인치 화면의 실제 휘도 — 표시·실측 루멘별 (fL, 이득 1.0)", 15, INK, bold=True)
    y += 28
    rows = [
        ("소비자원 실측 최저 152", "프로젝터매니아 PJM-MINI9", 5.1, 5.1, ACCENT, "5.1 fL"),
        ("삼성 더 프리스타일 2세대 230", "LED·FHD·1.2:1", 7.8, 7.8, ACCENT, "7.8 fL"),
        ("벤큐 GS50 333", "소비자원 실측(기본모드)", 11.2, 11.2, GOLD, "11.2 fL"),
        ("샤오미 M055MGN 388", "소비자원 실측(기본모드)", 13.1, 13.1, GOLD, "13.1 fL"),
        ("LG 시네빔 큐브 500", "ANSI 500·1.2:1", 16.8, 16.8, GREEN, "16.8 fL"),
        ("매그큐빅 L018 650", "제조사 표시 ANSI", 21.9, 21.9, GREEN, "21.9 fL"),
        ("1,000 ANSI", "거실용 밝기 목표", 33.7, 33.7, BLUE, "33.7 fL"),
    ]
    y = hbars(d, y, rows, 36.0, bh=28, gap=58)
    y += 2
    text(d, (M, y), "목표 휘도별 필요 루멘 (이득 1.0, 픽얼리 계산)", 15, INK, bold=True)
    y += 26
    y = table(d, y, ["16:9 화면", "면적", "16 fL", "30 fL", "50 fL"], [
        ("80인치", "1.77㎡", "304 lm", "570 lm", "950 lm"),
        ("100인치", "2.76㎡", "475 lm", "890 lm", "1,484 lm"),
        ("120인치", "3.97㎡", "684 lm", "1,282 lm", "2,137 lm"),
        ("150인치", "6.20㎡", "1,068 lm", "2,003 lm", "3,339 lm"),
    ], [14, 12, 12, 12, 12], hh=40, rh=42, fsz=15)
    y += 4
    y = box(d, y, 104, BLUE_BG,
            "화면을 키우면 밝기는 면적에 반비례합니다",
            "500 ANSI: 80인치 26.3 fL → 100인치 16.8 fL → 120인치 11.7 fL. 230 ANSI: 50인치 31.0 fL → 80인치 12.1 fL → 100인치 7.8 fL. 같은 프로젝터라도 100인치를 120인치로 키우면 휘도가 30% 줄어듭니다(면적 2.76→3.97㎡).",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 104, WARM_BG,
            "밝은 방은 40~60 fL가 필요합니다",
            "암실 홈시어터 16~26 fL, 저조도 27~39 fL, 중간 밝기 거실 40~59 fL, 밝은 방 60 fL 이상(프로젝터 판매·설치 업계표). 소비자원은 '휴대용 빔프로젝터는 밝기가 낮아 주간·실내조명 아래 사용하기 어렵다'고 안내합니다. 암막 커튼이 거실 밝기를 좌우합니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "SMPTE 196M · 소비자원 2023 · 제조사 사양")
    out = os.path.join(IMG, "pj-fig-bright.png")
    img.save(out, optimize=True)
    print(out, img.size)


def pj_spec():
    H = 1000
    img, d, y = canvas(
        H, "소비자원 2023 휴대용 빔프로젝터 7종",
        "표시 600~1,000루멘, 실측 152~388",
        "3.2~6.5배 낮은 제품이 있었습니다",
        "한국소비자원 2023-09-20: Full HD·배터리 휴대용 7종. 밝기는 기본모드 실측 152~388 ANSI(최대밝기모드 504~517 ANSI). 표시값과 실측값의 차이는 표시값÷실측값.",
    )
    colors = [(120, 122, 128), ACCENT]
    lx = M
    for lab, col in [("표시값 (ANSI 또는 LED루멘)", colors[0]), ("실측 (기본모드, ANSI)", colors[1])]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 30
    y = grouped_bars(d, y, [
        ("벤큐 GS50", "표시 500 ANSI", [500, 333]),
        ("뷰소닉 M2e", "표시 1000 LED", [1000, 349]),
        ("삼성 SP-LSBP", "표시 550 LED", [550, 237]),
        ("샤오미 M055", "표시 500 ANSI", [500, 388]),
        ("LG PF50KA", "표시 600 ANSI", [600, 190]),
        ("제우스", "A1000N·1024 ANSI", [1000, 155]),
        ("PJM", "MINI9·700 ANSI", [700, 152]),
    ], colors, 1050, bh=190, fmt=lambda v: f"{v:,}", nb=2)
    y += 4
    y = box(d, y, 112, BLUE_BG,
            "ANSI 루멘 = 9개 점의 평균 조도(lx) × 투사면적(㎡)",
            "화면을 3×3으로 나눠 9개 점의 조도를 재 평균한 뒤 면적을 곱합니다. ISO/IEC 21118(2020)도 같은 9점 방식을 쓰면서, 표시값을 생산 평균으로 하고 출고 제품이 표시값의 80% 이상이어야 한다고 정합니다. ANSI IT7.228은 이미 철회된 옛 기준입니다.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 108, WARM_BG,
            "'LED루멘'은 국제표준 단위가 아닙니다",
            "일본 JBMIA는 LED루멘·레이저루멘·광원루멘·ISO루멘처럼 국제표준(ISO/IEC 21118)과 다른 자체 표기는 서로 비교할 수 없다고 경고합니다. 소비자원 시험에서 뷰소닉 1000 LED루멘은 실측 349 ANSI, 삼성 550 LED루멘은 237 ANSI였습니다. LED루멘과 ANSI루멘을 일정 배수로 환산할 수 없습니다.",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 108, GREEN_BG,
            "밝기 말고도 — 배터리·소음·부팅",
            "배터리(내장·전용) 사용시간은 기본모드 1시간 31분~3시간 3분, 저전력 2시간 15분~3시간 1분. 소비자원은 '영화 한 편을 제대로 보려면 충분한 밝기로 최소 2시간 이상'을 권합니다. 작동 소음 36~43dB, 부팅(홈 화면까지) 11~55초.",
            GREEN, (34, 78, 70), bsz=13)
    brand(d, H, "소비자원 2023-09-20 · JBMIA · ISO 21118")
    out = os.path.join(IMG, "pj-fig-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


def pj_setup():
    H = 1010
    img, d, y = canvas(
        H, "프로젝터 설치 — 재는 순서와 손실",
        "렌즈부터 재고, 키스톤은",
        "마지막 수단으로 씁니다",
        "LG전자 고객지원(키스톤), BenQ·소비자원 안내, 삼성·LG 제조사 사양, 한전 2026년 4분기 요금을 정리했습니다.",
    )
    steps = [
        ("1", "거리 재기 — 벽에서 렌즈 앞까지", "원하는 화면 가로 폭 × 투사비 = 거리. 100인치·1.2:1이면 2.66m. 본체 뒤가 아니라 렌즈 기준입니다."),
        ("2", "높이·수평 — 렌즈를 화면 정면으로", "기울이면 사다리꼴이 됩니다. LG는 '키스톤 보정 수치가 커질수록 화질이 떨어지므로 먼저 위치를 물리적으로 조정'하라고 안내합니다."),
        ("3", "디지털 줌은 최소화 — 픽셀을 버립니다", "키스톤·디지털 줌은 픽셀을 압축하고 빛 일부만 씁니다(BenQ). 매그큐빅 L018은 줌 사용 시 자동초점·키스톤을 다시 잡아야 합니다."),
        ("4", "주변광과 벽 색 — 암막이 밝기보다 중요", "밝은 방은 40~60 fL가 필요합니다. 벽·천장이 밝으면 반사광이 검은색을 덮습니다. 흰 벽 대신 회색 스크린·암막 커튼을 씁니다."),
        ("5", "전원·발열·눈 보호", "통풍구에서 벽·물체를 띄웁니다. 렌즈를 눈으로 직접 보지 말고, 동작 중·전원 직후에는 렌즈를 닦지 않습니다(소비자원)."),
        ("6", "소음·전기요금 — 50W면 한 달 681~1,634원", "삼성 더 프리스타일 2세대 50W, LG PF510Q 65W(정격). 50W 3시간×30일=4.5kWh, 65W면 5.85kWh입니다(아래)."),
    ]
    for num, head, body in steps:
        d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=WHITE, outline=LINE, width=1)
        d.rounded_rectangle([M, y, M + 50, y + 76], radius=12, fill=BLUE)
        d.text((M + 25, y + 37), num, font=f(24, True), fill=WHITE, anchor="mm")
        text(d, (M + 66, y + 8), head, 15, INK, R - 14, bold=True)
        para(d, (M + 66, y + 32), body, 12, (84, 86, 92), R - M - 84, 1.3)
        y += 82
    y += 2
    y = box(d, y, 104, GREEN_BG,
            "전기요금 — 50W 3시간 × 30일 = 4.5kWh",
            "한전 주택용 저압 2026년 4분기(151.4·258.2·363.0원/kWh)로 4.5kWh는 681·1,162·1,634원. 65W면 5.85kWh로 886·1,510·2,124원, 하루 2시간이면 50W 3.0kWh 454·775·1,089원입니다(픽얼리 계산). 대기전력은 삼성 0.5W.",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 100, WARM_BG,
            "연결 — HDMI 케이블·무선",
            "4K 120Hz를 보내려면 HDMI 2.1 48Gbps와 케이블·포트 확인이 필요합니다(별도 가이드). 상업용 프로젝터의 소비전력은 모델마다 다르니 이름판의 정격을 보십시오. 스마트 기능이 없는 기기는 셋톱·노트북·캐스팅 동글로 보완합니다.",
            ACCENT, (110, 40, 30), bsz=13)
    brand(d, H, "LG·BenQ·소비자원 · 한전 요금표")
    out = os.path.join(IMG, "pj-fig-setup.png")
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

    if kind == "wm":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "1회 소비전력량 (소비자원)", 20, (226, 222, 214), bx + 496, bold=True)
        rows = [
            ("40℃ 표준 최대 626Wh", 626, ACCENT, "626Wh"),
            ("이불코스 최대 488Wh", 488, GOLD, "488Wh"),
            ("40℃ 표준 평균 401Wh", 401, ACCENT, "401Wh"),
            ("냉수 표준 평균 91Wh", 91, GREEN, "91Wh"),
        ]
        yy = by + 70
        for lab, v, col, val in rows:
            text(d, (bx + 26, yy), lab, 17, (226, 222, 214), bx + 380, bold=True)
            text(d, (bx + 404, yy), val, 17, col, bx + 504, bold=True)
            bw = int(430 * v / 650)
            d.rounded_rectangle([bx + 26, yy + 28, bx + 456, yy + 50], radius=8, fill=(62, 66, 74))
            d.rounded_rectangle([bx + 26, yy + 28, bx + 26 + max(8, bw), yy + 50], radius=8, fill=col)
            yy += 62
        d.line([(bx + 26, by + 328), (bx + 494, by + 328)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 342), "40℃ 1회 61~146원, 냉수 14~33원", 19, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 374), "매일 1회 월 1,821~6,817원", 17, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 406), "통세척 월 1회 · 고무패킹 월 1회", 17, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 434), "세제함·배수필터 주 1회", 17, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 474), "드럼세탁기 통세척·전기요금 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")
    elif kind == "pj":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "100인치 16:9 화면 휘도 (fL)", 20, (226, 222, 214), bx + 496, bold=True)
        rows = [
            ("230 ANSI (프리스타일)", 7.8, ACCENT, "7.8"),
            ("333 ANSI (GS50 실측)", 11.2, GOLD, "11.2"),
            ("388 ANSI (샤오미 실측)", 13.1, GOLD, "13.1"),
            ("500 ANSI (시네빔 큐브)", 16.8, GREEN, "16.8"),
            ("650 ANSI (매그큐빅)", 21.9, GREEN, "21.9"),
        ]
        yy = by + 70
        for lab, v, col, val in rows:
            text(d, (bx + 26, yy), lab, 16, (226, 222, 214), bx + 380, bold=True)
            text(d, (bx + 430, yy), val, 17, col, bx + 504, bold=True)
            bw = int(390 * v / 36)
            d.rounded_rectangle([bx + 26, yy + 26, bx + 416, yy + 46], radius=8, fill=(62, 66, 74))
            d.rounded_rectangle([bx + 26, yy + 26, bx + 26 + max(8, bw), yy + 46], radius=8, fill=col)
            yy += 54
        # 16 fL 기준선
        x16 = bx + 26 + int(390 * 16 / 36)
        d.line([(x16, by + 64), (x16, by + 340)], fill=(255, 255, 255, 150), width=2)
        d.line([(bx + 26, by + 352), (bx + 494, by + 352)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 366), "100인치 16 fL = 475루멘", 19, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 398), "투사비 1.2:1 → 100인치 2.66m", 17, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 430), "표시 600 vs 실측 190루멘", 17, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 458), "LED루멘은 비교할 수 없는 단위", 17, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 484), "빔프로젝터 거리·밝기 가이드 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")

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
    wm_power()
    wm_cost()
    wm_clean()
    wm_detergent()
    pj_throw()
    pj_bright()
    pj_spec()
    pj_setup()

    thumb("thumb-wm.png", "LAUNDRY · WASHING MACHINE GUIDE", "40℃ 401Wh vs 냉수 91Wh,",
          "통세척 월 1회·고무패킹",
          ["40℃ 1회 61~146원 · 냉수 14~33원", "배수필터·세제함 주 1회", "이불코스 최대 488Wh (4.9배)"],
          "드럼세탁기 통세척·전기요금 — 40℃ 401Wh vs 냉수 91Wh", accent=GREEN, kind="wm")
    thumb("thumb-pj.png", "HOME THEATER · PROJECTOR GUIDE", "100인치 1.2:1은 2.66m,",
          "16 fL는 475루멘",
          ["표시 600 vs 실측 190루멘 (소비자원)", "ANSI 루멘 = 9점 평균 조도 × 면적", "키스톤 보정은 화질을 깎습니다"],
          "빔프로젝터 거리·밝기 — 투사비와 ANSI 루멘", accent=BLUE, kind="pj")

    og_card("og-wm.png", "구매 가이드 · 세탁기", "40℃ 401Wh vs 냉수 91Wh, 1회 61~146원",
            "통세척 월 1회 · 고무패킹 월 1회 · 배수필터 주 1회",
            "제휴 링크 없는 정보성 가이드 · 2026-12-30 기준",
            ["40℃ 401Wh vs 냉수 91Wh (4.4배)", "이불코스 최대 488Wh", "390kWh 집 +9,758원 문턱"], accent=GREEN)
    og_card("og-pj.png", "구매 가이드 · 프로젝터", "100인치 1.2:1은 2.66m, 16 fL는 475루멘",
            "소비자원 7종 표시 600 vs 실측 190루멘",
            "제휴 링크 없는 정보성 가이드 · 2026-12-30 기준",
            ["ANSI 루멘 = 9점 평균 조도 × 면적", "LED루멘은 비교할 수 없는 단위", "50W 3시간×30일 = 1,634원"], accent=BLUE)
