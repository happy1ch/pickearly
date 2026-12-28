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
    d.text((R, h - 70), note, font=f(17), fill=SUB, anchor="ra")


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


# ============================================================ ① 전기장판·카본매트
def eb_power():
    H = 930
    img, d, y = canvas(
        H, "전기장판 소비전력 · 정격 W와 실측 Wh",
        "정격 200W로 8시간 = 1,600Wh,",
        "실측은 458~893Wh입니다",
        "한국소비자원 탄소매트 10종 시험(2025-12-11): 주위 20℃, 최고 설정 8시간 458~893Wh, 취침 설정 8시간 154~318Wh. 정격 200W는 1인용 매트의 표시 소비전력 예시(픽얼리 계산).",
    )
    x0 = M + 252
    x1 = R - 128
    mx = 1600.0
    rows = [
        ("정격 200W × 8시간", "표시 소비전력 × 시간 (계산)", 1600, None, SUB, "1,600Wh"),
        ("실측 · 최고 온도 8h", "탄소매트 10종 (20℃)", 458, 893, ACCENT, "458~893Wh"),
        ("실측 · 취침 설정 8h", "제품별 취침 모드·권장 설정", 154, 318, GREEN, "154~318Wh"),
    ]
    for name, sub, a, b, col, val in rows:
        text(d, (M, y), name, 17, INK, x0 - 8, bold=True)
        text(d, (M, y + 22), sub, 12, SUB, x0 - 8)
        d.rounded_rectangle([x0, y + 2, x1, y + 34], radius=10, fill=GREY_BG)
        if b is None:
            bw1 = int((x1 - x0) * a / mx)
            d.rounded_rectangle([x0, y + 2, x0 + bw1, y + 34], radius=10, fill=(150, 148, 142))
            text(d, (x0 + bw1 + 8, y + 4), val, 19, SUB, R + 10, bold=True)
        else:
            bx1 = x0 + int((x1 - x0) * a / mx)
            bx2 = x0 + int((x1 - x0) * b / mx)
            d.rounded_rectangle([bx1, y + 2, bx2, y + 34], radius=10, fill=col)
            if bx2 - bx1 > 130:
                text(d, (x0 + 10, y + 8), val, 14, INK if b < 600 else WHITE, bx1 - 4, bold=True)
            text(d, (bx2 + 8, y + 4), val, 19, col, R + 10, bold=True)
        y += 78

    y = box(d, y + 4, 128, WARM_BG,
            "정격 계산이 실측보다 1.8~3.5배 큰 이유",
            "전기장판은 설정 온도에 닿으면 전원을 끊고, 식으면 다시 켜는 방식입니다. 8시간 실측값을 시간으로 나눈 평균 전력은 최고 설정 57~112W, 취침 19~40W로 정격 200W의 29~56%입니다. 200W × 8시간 × 30일 = 48kWh(월 7,267·12,394·17,424원)지만, 실측 13.7~26.8kWh는 월 2,080~9,725원입니다.",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 100, BLUE_BG,
            "2020년 일반 전기장판 8종 시험 — 930~1,503Wh, 48~66℃",
            "최고 온도 8시간 소비전력량이 930~1,503Wh로 1.6배 차이, 평균 표면온도는 48~66℃(18℃ 차)였습니다. 대성전자 DS-303은 발열체 최고온도가 허용기준(95℃)을 넘어 전기용품안전기준에 부적합했습니다.",
            BLUE, (52, 74, 104), bsz=13)

    brand(d, H, "한국소비자원 비교공감 2025-22호 · 2020-12-29")
    out = os.path.join(IMG, "eb-fig-power.png")
    img.save(out, optimize=True)
    print(out, img.size)


def eb_month():
    H = 1010
    img, d, y = canvas(
        H, "한 달 요금 · 하루 8시간 × 30일",
        "누진 1~3단계면 월 2,080~9,725원,",
        "취침 설정은 699~3,463원",
        "한전 주택용 전력(저압) 2026년 4분기 마지막 1kWh 단가 151.4·258.2·363.0원(부가세·기금 포함). 소비자원 8시간 실측 Wh × 30일(픽얼리 계산). 이미 그 단계까지 쓴 집의 1kWh 추가 기준이며 기본요금은 별도.",
    )
    colors = [GREEN, GOLD, ACCENT]
    # legend
    lx = M
    for (lab, col) in [("1단계 151.4원", GREEN), ("2단계 258.2원", GOLD), ("3단계 363.0원", ACCENT)]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 30

    groups = [
        ("최고 893Wh", "듀플렉스 · 26.8kWh", [4056, 6917, 9725]),
        ("최고 458Wh", "셀리온 · 13.7kWh", [2080, 3548, 4988]),
        ("취침 318Wh", "곰표한일 · 9.5kWh", [1444, 2463, 3463]),
        ("취침 154Wh", "보국전자 · 4.6kWh", [699, 1193, 1677]),
    ]
    y = grouped_bars(d, y, groups, colors, 9800, bh=190)

    y = box(d, y + 4, 106, BLUE_BG,
            "소비자원의 2,200~4,300원은 1kWh 160원 비교값입니다",
            "소비자원은 최고 설정 하루 8시간·30일을 1kWh당 160원(효율관리기자재 운용규정 준용)으로 환산해 월 2,200~4,300원이라 했습니다. 같은 13.7~26.8kWh도 한전 3단계(363.0원)면 4,988~9,725원, 1단계(151.4원)면 2,080~4,056원입니다.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 122, WARM_BG,
            "정격 W로 곱하면 실측보다 1.8~3.5배 큽니다",
            "200W × 8시간 × 30일 = 48kWh → 1·2·3단계 7,267·12,394·17,424원. 105W인 경동나비엔 EME510도 정격 계산은 25.2kWh(3,815~9,148원)지만 실측은 최고 662Wh(19.86kWh → 3,007~7,209원), 취침 306Wh(9.18kWh → 1,390~3,332원)입니다.",
            ACCENT, (110, 40, 30), bsz=13)

    brand(d, H, "한전 요금표 · 한국소비자원 비교공감 제2025-22호")
    out = os.path.join(IMG, "eb-fig-month.png")
    img.save(out, optimize=True)
    print(out, img.size)


def eb_test():
    H = 1140
    img, d, y = canvas(
        H, "소비자원 탄소매트 10종 시험 (2025-12-11)",
        "최고 표면온도 39~64℃,",
        "편차 0.4~10.5℃, 발열 12~49분",
        "주위온도 20℃·습도 50%(±5%). 표면온도는 위치별 평균(머리부 열선 없는 4종은 제외). 발열속도는 표면이 20→35℃에 도달하는 시간. 가격은 2025년 9월 온라인 구입가.",
    )
    y = card3(d, y, 104, [
        ("39~64℃", "최고 설정 표면온도 (25℃ 차)", ACCENT),
        ("0.4~10.5℃", "위치별 온도편차 (균일성)", GOLD),
        ("12~49분", "20→35℃ 발열속도", GREEN),
    ])
    y += 18

    rows = [
        ("셀리온 SPC-DCEM", "43℃", "5.8℃", "43분", "458Wh", True),
        ("귀뚜라미 KDM-921", "39℃", "0.4℃", "49분", "475Wh", True),
        ("일월 IW-KM59S", "48℃", "10.5℃", "29분", "478Wh", False),
        ("보국 BKB-DC-221S", "49℃", "3.9℃", "35분", "570Wh", True),
        ("경동나비엔 EME510-SP", "51℃", "2.2℃", "25분", "662Wh", True),
        ("장수돌침대 JSKH-1000SS", "51℃", "6.7℃", "22분", "730Wh", False),
        ("곰표한일 MSP-C100GY", "56℃", "7.3℃", "22분", "753Wh", False),
        ("신일 SEB-ECOP110SW", "53℃", "1.9℃", "34분", "788Wh", False),
        ("한일의료기 HL-S205", "55℃", "5.4℃", "12분", "788Wh", False),
        ("듀플렉스 전기요SS", "64℃", "3.0℃", "16분", "893Wh", False),
    ]
    # header
    cols = [M + 4, 286, 404, 516, 634]
    heads = ["브랜드 · 모델", "최고 표면", "편차", "발열", "8시간 Wh"]
    d.rounded_rectangle([M, y, R, y + 34], radius=8, fill=DARK)
    for cx, hd in zip(cols, heads):
        text(d, (cx, y + 7), hd, 13, WHITE, bold=True)
    y += 38
    for i, (name, t, dev, heat, wh, head) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y, R, y + 34], radius=6, fill=GREY_BG)
        nm = (name + " ◆") if head else name
        text(d, (cols[0], y + 8), nm, 14, INK, 280, bold=False)
        text(d, (cols[1], y + 8), t, 14, INK, bold=True)
        text(d, (cols[2], y + 8), dev, 14, INK)
        text(d, (cols[3], y + 8), heat, 14, INK)
        text(d, (cols[4], y + 8), wh, 14, GREEN, bold=True)
        y += 37
    y += 6

    y = box(d, y, 112, GREEN_BG,
            "◆ 머리부 열선 없는 4종 · 전자파·감전은 전 제품 이상 없음",
            "경동나비엔 EME510-SP · 귀뚜라미 KDM-921 · 보국 BKB-DC-221S · 셀리온 SPC-DCEM-C23-S는 상단 20cm 이상에 열선이 없어요. 라텍스·메모리폼 베개 축열을 막으려는 설계니 머리·발 방향을 맞춰 깝니다. 저가형(10만원 미만) 4종은 발열 평균 19분, 중·고가형 6종은 34분(1.8배).",
            GREEN, (34, 78, 70), bsz=13)
    y = box(d, y + 12, 92, GOLD_BG,
            "세탁은 전 제품 가능 표시, 그러나 제한이 많습니다",
            "세탁 횟수 5회 미만, 손세탁 또는 드럼세탁기 울코스·약탈수만, 뜨거운 물·건조기·통돌이 세탁기 금지가 일반적입니다. 세탁 후 자연건조하고 열선이 뭉친 곳이 없는지 확인합니다.",
            GOLD, (92, 68, 24), bsz=13)

    brand(d, H, "한국소비자원 비교공감 제2025-22호 붙임1~3")
    out = os.path.join(IMG, "eb-fig-test.png")
    img.save(out, optimize=True)
    print(out, img.size)


def eb_safety():
    H = 1100
    img, d, y = canvas(
        H, "저온화상 · 화재 — 숫자로 보는 위험",
        "수면 중 표면 37℃ 이하,",
        "화재 5년 2,354건 · 사망 37명",
        "한국소비자원 안전주의보(2020-12-14, 2017~2019년 902건), 공정위·소비자원 난방용품 주의보(2025-12-04, 2020~2024년), 행정안전부(2026-11-18, 2021~2025년 전기장판·전기난로 화재).",
    )
    y = box(d, y, 108, WARM_BG,
            "저온화상 902건 — 2도 화상이 63.1%",
            "2017~2019년 전기장판 화상 위해정보 902건. 2~3주 치료가 필요한 2도 화상 63.1%(391건), 둔부·다리·발 68.4%(503건), 겨울 48.5%. 40~50℃에 1시간 이상 노출돼도 화상이 납니다. 소비자원은 수면 중 표면온도를 37℃ 이하로 설정하라고 합니다.",
            ACCENT, (110, 40, 30), bsz=13)
    y = box(d, y + 12, 108, GOLD_BG,
            "전기장판·전기요 안전사고 2,666건 (2020~2024)",
            "난방용품 8개 품목 4,154건 중 64.2%가 전기장판·전기요였습니다. 이 중 화재·과열이 58.0%(1,545건). 라텍스 매트리스나 두꺼운 이불을 올려놓고 써서 과열된 사례가 많았고, 신체 위해가 확인된 579건 중 화상은 85.3%였습니다.",
            GOLD, (92, 68, 24), bsz=13)
    y = box(d, y + 12, 108, BLUE_BG,
            "화재 2,354건 · 사망 37명 · 부상 219명 (2021~2025)",
            "행정안전부 집계(전기장판·전기담요·전기방석 + 전기난로). 전기장판 부주의 화재 532건 중 461건(87%)이 사용·설치 부주의였습니다. 12~1월에 가장 많고 11월부터 평균을 웃돕니다.",
            BLUE, (52, 74, 104), bsz=13)
    y += 26

    good = [
        "취침 시 표면 37℃ 이하 · 타이머(자동 정지) 사용",
        "KC 인증번호 확인(safetykorea.kr) · 열선·플러그·조절기 점검",
        "조절기·어댑터는 매트 바깥에, 이불로 덮지 않기",
    ]
    bad = [
        "라텍스·메모리폼 침구 위에서 사용",
        "접거나 구겨진 채 사용 (모션베드·온도조절 침대 포함)",
        "영유아·노인, 당뇨·피부질환 등 감각이 둔한 사람의 장시간 사용",
    ]
    cw = (R - M - 14) // 2
    d.rounded_rectangle([M, y, M + cw, y + 190], radius=12, fill=GREEN_BG)
    text(d, (M + 14, y + 10), "이렇게 씁니다", 15, GREEN, bold=True)
    yy = y + 40
    for s in good:
        text(d, (M + 14, yy), "○ " + s, 12, (34, 78, 70), M + cw - 6)
        yy += 46
    x2 = M + cw + 14
    d.rounded_rectangle([x2, y, R, y + 190], radius=12, fill=WARM_BG)
    text(d, (x2 + 14, y + 10), "이렇게 쓰지 않습니다", 15, ACCENT, bold=True)
    yy = y + 40
    for s in bad:
        text(d, (x2 + 14, yy), "× " + s, 12, (110, 40, 30), R - 6)
        yy += 46

    brand(d, H, "소비자원 · 공정위 · 행정안전부 · KC 60335-2-17")
    out = os.path.join(IMG, "eb-fig-safety.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 전자레인지 출력·용기
def mw_io():
    H = 1040
    img, d, y = canvas(
        H, "전자레인지 W 두 가지 — 출력과 소비전력",
        "700W 출력 제품의 소비전력은",
        "1,050~1,150W입니다",
        "제품 명판·설명서의 정격 소비전력(입력)과 정격 고주파 출력. 전기요금은 소비전력으로, 조리시간은 고주파 출력으로 계산합니다. 막대는 소비전력 기준.",
    )
    rows = [
        ("LG MW23·25 시리즈", 1570, 1000, "64%"),
        ("삼성 MJ25R4000AT", 1550, 1000, "65%"),
        ("삼성 MS23M4023AG", 1450, 1000, "69%"),
        ("Bosch HF24G561K", 1450, 900, "62%"),
        ("쿠쿠 CMW-DF2010", 1150, 700, "61%"),
        ("삼성 MS23K3513AK", 1100, 700, "64%"),
        ("LG MW231EK", 1050, 700, "67%"),
    ]
    x0 = M + 196
    x1 = R - 150
    mx = 1600.0
    for name, win, wout, eff in rows:
        text(d, (M, y + 8), name, 14, INK, x0 - 6, bold=True)
        # input bar
        b1 = int((x1 - x0) * win / mx)
        d.rounded_rectangle([x0, y + 4, x1, y + 20], radius=6, fill=GREY_BG)
        d.rounded_rectangle([x0, y + 4, x0 + b1, y + 20], radius=6, fill=DARK)
        text(d, (x0 + b1 + 6, y - 1), f"{win:,}W", 12, DARK, R + 6, bold=True)
        # output bar
        b2 = int((x1 - x0) * wout / mx)
        d.rounded_rectangle([x0, y + 24, x1, y + 40], radius=6, fill=GREY_BG)
        d.rounded_rectangle([x0, y + 24, x0 + b2, y + 40], radius=6, fill=ACCENT)
        text(d, (x0 + b2 + 6, y + 21), f"{wout:,}W · {eff}", 12, ACCENT, R + 10, bold=True)
        y += 58
    y += 4

    y = box(d, y, 128, BLUE_BG,
            "출력이 높으면 시간은 짧아지지만 전기는 거의 같습니다",
            "LG MW23(1,570W 입력·1,000W 출력) 3분 = 0.0785kWh. 같은 일을 700W 모델(1,050W 입력)로 하면 3분 × 1,000/700 = 4분 17초, 75.0Wh로 4.7% 적습니다. 입력 W도 출력과 함께 커지기 때문에(입력÷출력 1.45~1.64) 전기요금 차이는 작고, 1회 요금은 어느 쪽이든 10~30원 수준입니다.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 84, GREEN_BG,
            "출력(W)은 어디서 보나",
            "문 안쪽·뒷면 명판이나 설명서의 '정격 고주파 출력'을 봅니다. '정격 소비전력'이 아닙니다. 같은 23L라도 소비전력은 1,100W에서 1,570W까지 차이가 납니다.",
            GREEN, (34, 78, 70), bsz=13)

    brand(d, H, "LG전자·쿠쿠·Bosch 설명서 · 삼성 제품 사양")
    out = os.path.join(IMG, "mw-fig-io.png")
    img.save(out, optimize=True)
    print(out, img.size)


def mw_convert():
    H = 1000
    img, d, y = canvas(
        H, "700W ↔ 1000W 시간 환산",
        "700W 1분은 1000W 42초,",
        "1000W 3분은 700W 4분 17초",
        "t2 = t1 × W1 ÷ W2 (같은 양의 에너지가 식품에 들어간다고 본 이론값). 기기 효율·출력 단계 차이로 10~20% 달라질 수 있습니다. 처음에는 환산 시간의 80%로 돌리고 10초씩 더하는 편이 안전합니다.",
    )
    cols = [M + 10, 254, 398, 548, 690]
    heads = ["700W 표기", "800W", "1000W", "1000W → 700W"]
    d.rounded_rectangle([M, y, R, y + 36], radius=8, fill=DARK)
    for cx, hd in zip(cols, heads):
        text(d, (cx, y + 8), hd, 14, WHITE, bold=True)
    y += 40
    rows = [
        ("30초", "26초", "21초", "43초"),
        ("1분", "52초", "42초", "1분 26초"),
        ("1분 30초", "1분 19초", "1분 3초", "2분 9초"),
        ("2분", "1분 45초", "1분 24초", "2분 51초"),
        ("3분", "2분 38초", "2분 6초", "4분 17초"),
        ("5분", "4분 22초", "3분 30초", "7분 9초"),
    ]
    for i, row in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y, R, y + 44], radius=6, fill=GREY_BG)
        for j, (cx, val) in enumerate(zip(cols, row)):
            col = INK if j == 0 else (GREEN if j == 2 else (ACCENT if j == 3 else SUB))
            text(d, (cx, y + 10), val, 19 if j in (0, 2, 3) else 17, col, bold=(j in (0, 2, 3)))
        y += 48
    y += 8

    y = box(d, y, 122, BLUE_BG,
            "LG 설명서 조리표를 1,000W로 바꾸면",
            "LG MW23·25 설명서 수동 데우기 표: 즉석밥 210g 50초~1분, 310g 1분 20초~1분 30초, 물 150mL 50초~1분 15초, 냉장 불고기 300g 1분 40초~2분 30초, 피자 2조각 50초~1분 15초. 이 표를 700W 기준으로 보고 1,000W로 바꾸면 각각 ×0.70 — 즉석밥 210g은 35~42초, 310g은 56초~1분 3초입니다. 설명서도 '1,000W는 고출력이므로 700W·800W 대비 시간을 짧게 설정'하라고 안내합니다.",
            BLUE, (52, 74, 104), bsz=12)
    y = box(d, y + 12, 96, WARM_BG,
            "표에 적힌 W와 내 기기의 W가 다르면",
            "포장·레시피의 W(전자레인지 출력)를 먼저 확인하고, 내 기기 명판의 '정격 고주파 출력'과 맞춥니다. 소비전력(1,100~1,570W)을 넣으면 시간이 짧게 나와 덜 데워집니다. 양이 2배면 시간도 2배, 절반이면 절반(설명서).",
            ACCENT, (110, 40, 30), bsz=13)

    brand(d, H, "LG전자 MW23·25 설명서 · 픽얼리 계산")
    out = os.path.join(IMG, "mw-fig-convert.png")
    img.save(out, optimize=True)
    print(out, img.size)


def mw_containers():
    H = 1180
    img, d, y = canvas(
        H, "전자레인지 용기 — 재질별 가능·불가",
        "PP·유리·도자기는 되고,",
        "PET·PS·멜라민·금속은 안 됩니다",
        "식품의약품안전처 식품안전나라·보도자료(2019·2020·2025)와 LG전자 설명서의 용기 표. 같은 재질도 '전자레인지용' 표시와 제조사 사용 조건 확인이 먼저입니다.",
    )
    rows = [
        ("폴리프로필렌(PP)", "가능", "전자레인지용 표시 확인", "ok"),
        ("고밀도폴리에틸렌(HDPE)", "가능", "전자레인지용 표시 확인", "ok"),
        ("결정화 PET(C-PET)", "가능", "전자레인지용 표시 확인", "ok"),
        ("내열 폴리스티렌(내열 PS)", "가능", "전자레인지용 표시 확인", "ok"),
        ("내열유리 · 도자기", "가능", "금속 장식(금선·은선) 없는 것", "ok"),
        ("종이 용기", "가능", "전자레인지 조리용 표시(PP 코팅 등)", "ok"),
        ("랩 · 비닐팩", "조건부", "느슨하게·구멍, 기름진 음식 접촉 금지", "mid"),
        ("일반 유리 · 일반 플라스틱", "조건부", "LG 설명서 '주의', 급격한 온도 변화 금지", "mid"),
        ("나무 · 종이 용기", "조건부", "LG 설명서 '주의해서 사용'", "mid"),
        ("일반 PET", "불가", "내열성 낮아 변형", "no"),
        ("폴리스티렌(PS)·스티로폼", "불가", "컵라면 PS 용기 조리 금지", "no"),
        ("멜라민·페놀·요소수지", "불가", "포름알데히드 등 용출 우려", "no"),
        ("금속 · 알루미늄호일", "불가", "불꽃·화재 (컵라면 은박 뚜껑 제거)", "no"),
        ("금선·은선 무늬 용기", "불가", "불꽃 위험", "no"),
        ("종이 포일", "불가", "LG 설명서 사용 불가(X)", "no"),
    ]
    colr = {"ok": GREEN, "mid": GOLD, "no": ACCENT}
    cbg = {"ok": GREEN_BG, "mid": GOLD_BG, "no": WARM_BG}
    for i, (name, judge, memo, kind) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y, R, y + 42], radius=6, fill=GREY_BG)
        text(d, (M + 10, y + 11), name, 14, INK, 290, bold=True)
        d.rounded_rectangle([302, y + 6, 372, y + 36], radius=8, fill=colr[kind])
        jw = tw(d, judge, 13, True)
        d.text((302 + 35 - jw / 2, y + 12), judge, font=f(13, True), fill=WHITE)
        text(d, (386, y + 11), memo, 13, (60, 62, 68), R - 8)
        y += 45
    y += 8

    y = box(d, y, 112, GREEN_BG,
            "'전자레인지용' 표시를 먼저 봅니다",
            "표시는 문구·삼색 물결·전자레인지 그림 등입니다. PP 등 전자레인지용 플라스틱은 프탈레이트류·비스페놀A를 원료로 쓰지 않고, 고온 조건(100℃) 용출시험으로 관리합니다. 단, 데우는 용도로 짧게 쓰고 장시간 조리는 피합니다(식약처).",
            GREEN, (34, 78, 70), bsz=13)

    brand(d, H, "식품의약품안전처 식품안전나라 · LG전자 설명서")
    out = os.path.join(IMG, "mw-fig-containers.png")
    img.save(out, optimize=True)
    print(out, img.size)


def mw_cost():
    H = 1100
    img, d, y = canvas(
        H, "전자레인지 전기요금 — 소비전력으로 계산",
        "1,570W 3분이면 11.9·20.3·28.5원,",
        "하루 1회 한 달 357~855원",
        "한전 주택용 전력(저압) 2026년 4분기 마지막 1kWh 단가 151.4·258.2·363.0원(부가세·기금 포함). LG MW23·25 시리즈 정격 소비전력 1,570W 기준(픽얼리 계산).",
    )
    colors = [GREEN, GOLD, ACCENT]
    lx = M
    for (lab, col) in [("1단계 151.4원", GREEN), ("2단계 258.2원", GOLD), ("3단계 363.0원", ACCENT)]:
        d.rounded_rectangle([lx, y + 3, lx + 16, y + 19], radius=4, fill=col)
        w_ = text(d, (lx + 22, y), lab, 14, INK, bold=True)
        lx += 22 + w_ + 26
    y += 30

    text(d, (M, y), "① 1회 요금 (1,570W · 3분/5분)", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("3분", "0.0785kWh", [11.9, 20.3, 28.5]),
        ("5분", "0.1308kWh", [19.8, 33.8, 47.5]),
    ], colors, 50, bh=110, fmt=lambda v: f"{v:g}")
    y += 8

    text(d, (M, y), "② 하루 1회 × 30일", 16, INK, bold=True)
    y += 26
    y = grouped_bars(d, y, [
        ("하루 3분 × 30일", "2.355kWh", [357, 608, 855]),
        ("하루 5분 × 30일", "3.925kWh", [594, 1013, 1425]),
    ], colors, 1500, bh=170, fmt=lambda v: f"{v:,}")
    y += 8

    y = box(d, y, 100, BLUE_BG,
            "700W 출력 모델(소비전력 1,050W)이면",
            "1회 3분 7.9·13.6·19.1원(0.0525kWh) · 하루 3분 30일 238·407·572원 · 하루 5분 30일 397·678·953원. 3분 기준 1,570W 모델보다 입력 W가 33% 작아 요금도 33% 적습니다.",
            BLUE, (52, 74, 104), bsz=13)
    y = box(d, y + 12, 100, WARM_BG,
            "같은 일을 한다면 요금 차이는 5%도 안 됩니다",
            "1,000W × 3분 = 78.5Wh. 700W 모델(1,050W 입력)로 같은 일을 하면 4분 17초 = 75.0Wh로 4.7% 적습니다. 출력이 낮은 기기는 시간이 길어져서, 결국 전기요금은 '무엇이든 같은 일'이면 비슷합니다. 1,570W ÷ 220V = 7.1A.",
            ACCENT, (110, 40, 30), bsz=13)

    brand(d, H, "한전 요금표 · LG전자 사용설명서 · 픽얼리 계산")
    out = os.path.join(IMG, "mw-fig-cost.png")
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

    if kind == "eb":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "하루 8시간 · 30일 · 누진 1~3단계", 19, (226, 222, 214), bx + 496, bold=True)
        rows = [
            ("최고 458~893Wh", 893, ACCENT, "월 2,080~9,725원"),
            ("취침 154~318Wh", 318, GREEN, "월 699~3,463원"),
        ]
        yy = by + 84
        for lab, v, col, val in rows:
            text(d, (bx + 26, yy), lab, 20, col, bx + 300, bold=True)
            bw = int(300 * v / 1000)
            d.rounded_rectangle([bx + 26, yy + 34, bx + 326, yy + 60], radius=8, fill=(66, 70, 78))
            d.rounded_rectangle([bx + 26, yy + 34, bx + 26 + bw, yy + 60], radius=8, fill=col)
            text(d, (bx + 330, yy + 33), val, 17, PAPER, bx + 510, bold=True)
            yy += 104
        d.line([(bx + 26, by + 300), (bx + 494, by + 300)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 318), "37℃ 이하 · 라텍스 금지", 23, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 356), "누진 1~3단계 월 2,080~9,725원", 17, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 398), "화재 5년 2,354건 · 사망 37명", 18, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 432), "KC 인증 · 타이머 · 어댑터 매트 밖", 18, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 478), "전기장판·카본매트 가이드 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")
    elif kind == "mw":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "명판의 두 W", 21, (226, 222, 214), bx + 496, bold=True)
        rows = [("LG MW23", 1570, 1000, ACCENT), ("쿠쿠 CMW", 1150, 700, GOLD), ("LG MW231", 1050, 700, GREEN)]
        yy = by + 68
        for lab, win, wout, col in rows:
            text(d, (bx + 26, yy), lab, 18, (226, 222, 214), bx + 150, bold=True)
            text(d, (bx + 150, yy), f"{win:,}W → {wout:,}W", 19, col, bx + 500, bold=True)
            yy += 40
        d.line([(bx + 26, by + 196), (bx + 494, by + 196)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 210), "700W 3분 → 1000W 2분 6초", 21, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 244), "1000W 3분 → 700W 4분 17초", 21, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 290), "용기: PP·유리·도자기 OK", 19, GREEN, bx + 500, bold=True)
        text(d, (bx + 26, by + 322), "PET·PS·멜라민·금속·은박 X", 19, ACCENT, bx + 500, bold=True)
        text(d, (bx + 26, by + 368), "1,570W 3분 = 11.9·20.3·28.5원", 18, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 400), "하루 3분 한 달 357~855원", 18, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 468), "전자레인지 출력·용기 가이드 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")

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
    eb_power()
    eb_month()
    eb_test()
    eb_safety()
    mw_io()
    mw_convert()
    mw_containers()
    mw_cost()

    thumb("thumb-eb.png", "HOME HEATING · ELECTRIC MAT GUIDE", "정격 200W인데 8시간",
          "실측은 458~893Wh",
          ["정격 계산 48kWh는 실측의 1.8~3.5배", "누진 1~3단계 월 2,080~9,725원", "취침 설정은 월 699~3,463원"],
          "전기장판·카본매트 전기요금 — 8시간 458~893Wh와 37℃ 저온화상", accent=ACCENT, kind="eb")
    thumb("thumb-mw.png", "KITCHEN · MICROWAVE GUIDE", "700W 출력의 소비전력,",
          "1,050~1,570W입니다",
          ["700W 3분 → 1000W 2분 6초", "PP·유리 OK / PET·PS·멜라민·금속 X", "1,570W 3분 = 11.9·20.3·28.5원"],
          "전자레인지 출력과 용기 — 700W·1000W 시간 환산, 금속·PS·PET", accent=BLUE, kind="mw")

    og_card("og-eb.png", "구매 가이드 · 겨울 난방 가전", "정격 200W인데 8시간 1,600Wh가 아니다,",
            "실측 458~893Wh, 취침은 절반 이하",
            "제휴 링크 없는 정보성 가이드 · 2026-12-28 기준",
            ["누진 1~3단계 월 2,080~9,725원", "수면 중 37℃ 이하 · 라텍스 금지", "화재 5년 2,354건 · 사망 37명"], accent=ACCENT)
    og_card("og-mw.png", "구매 가이드 · 주방 가전", "700W 출력의 소비전력은 1,050~1,570W,",
            "시간 환산과 금지 용기",
            "제휴 링크 없는 정보성 가이드 · 2026-12-28 기준",
            ["700W 3분 → 1000W 2분 6초", "PP·유리 OK / PET·PS·멜라민·금속 X", "1,570W 3분 = 11.9~28.5원"], accent=BLUE)
