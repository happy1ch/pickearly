#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편의 도해 6장 + 썸네일 2장 + OG 카드 2장.

도해는 모바일에서도 읽히도록 캔버스를 840px로 좁게 잡고 글자를 크게 쓴다.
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
    text(d, (M - 2, y), line1, 40, INK, R + 20, bold=True)
    y += 50
    if line2:
        text(d, (M - 2, y), line2, 40, INK, R + 20, bold=True)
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
def kc_flow():
    H = 1270
    img, d, y = canvas(
        H, "해외직구 전자제품 · 확인 순서",
        "값보다 먼저 볼 것은", "인증 · 옵션 · 통관 셋입니다",
        "이 순서를 건너뛰면 싸게 산 것이 아니라 다른 물건을 산 것이 됩니다",
    )

    steps = [
        ("01", "인증번호를 찾는다", "상품 스펙 표·인증서 이미지에서 R-R-… / KC 번호를 찾습니다. 없으면 '없음'도 정보입니다.", ACCENT, WARM_BG),
        ("02", "국립전파연구원에서 조회", "rra.go.kr/conform/번호 로 바로 열립니다. 모델명이 내 옵션과 같은지 봅니다.", GREEN, GREEN_BG),
        ("03", "옵션의 실체를 확인", "최저가가 65W인지, 베어본인지, 케이블 단품인지. 옵션 목록 끝까지 읽습니다.", BLUE, BLUE_BG),
        ("04", "150달러와 세금을 계산", "물품가격, 국제운송비, 관세율, 부가세 순서로 계산합니다. 넘으면 전체에 과세됩니다.", INK, GREY_BG),
    ]
    for i, (num, head, body, col, bg) in enumerate(steps):
        bh = 168
        d.rounded_rectangle([M, y, R, y + bh], radius=13, fill=bg)
        num_badge(d, (M + 24, y + 24), int(num), col)
        text(d, (M + 78, y + 26), head, 25, INK, R - 24, bold=True, tag=head)
        para(d, (M + 24, y + 78), body, 20, (72, 74, 80), R - M - 48, 1.40, tag=head + "b")
        y += bh + 14

    box_y = y + 6
    d.rounded_rectangle([M, box_y, R, box_y + 128], radius=13, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, box_y + 18), "번호가 없다고 불법이라 단정할 수는 없습니다", 22, ACCENT, R - 24, bold=True)
    para(d, (M + 24, box_y + 54),
         "보조배터리·승강압 케이블은 전파 적합성평가 대상에서 제외됩니다. 대신 전기용품 안전(배터리·보호회로) 쪽을 봅니다.",
         19, (72, 74, 80), R - M - 48, 1.38, tag="battery")

    brand(d, H, "국립전파연구원 · 관세청")
    out = os.path.join(IMG, "kc-fig-flow.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 2
def kc_two_tracks():
    H = 940
    img, d, y = canvas(
        H, "KC 인증은 한 가지가 아닙니다",
        "전파법과 전기용품,", "번호가 두 개일 수 있습니다",
        "충전기는 양쪽에 다 걸리고, 보조배터리는 전파번호가 없는 것이 정상입니다",
    )

    colw = (R - M - 18) // 2
    blocks = [
        ("전파 적합성평가", "전파법 제58조의2", [
            "국립전파연구원",
            "번호 R-C-… / R-R-…",
            "rra.go.kr 적합성평가 현황",
            "기기명칭 예: 직류전원장치",
        ], GREEN, GREEN_BG),
        ("전기용품 안전관리", "전기용품 및 생활용품 안전관리법", [
            "제품안전정보센터",
            "번호 안전인증·안전확인",
            "safetykorea.kr 인증정보 검색",
            "대상: 콘센트에 꽂는 어댑터",
        ], BLUE, BLUE_BG),
    ]
    for i, (title, law, rows, col, bg) in enumerate(blocks):
        x0 = M + i * (colw + 18)
        d.rounded_rectangle([x0, y, x0 + colw, y + 296], radius=14, fill=bg)
        text(d, (x0 + 22, y + 20), title, 25, col, x0 + colw - 22, bold=True)
        text(d, (x0 + 22, y + 56), law, 17, SUB, x0 + colw - 22, tag=title + "law")
        yy = y + 90
        for r in rows:
            d.ellipse([x0 + 24, yy + 8, x0 + 32, yy + 16], fill=col)
            yy = para(d, (x0 + 42, yy), r, 19, (62, 64, 70), colw - 68, 1.34, tag=title + r[:8])
            yy += 12

    ny = y + 316
    d.rounded_rectangle([M, ny, R, ny + 126], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, ny + 18), "충전기 = 번호 두 개", 23, ACCENT, R - 24, bold=True)
    para(d, (M + 24, ny + 56),
         "전파 적합등록(R-R-)과 전기용품 안전인증을 각각 받습니다. 박스에 두 번호가 찍히는 이유입니다.",
         19, (72, 74, 80), R - M - 48, 1.38, tag="charger")

    by = ny + 148
    d.rounded_rectangle([M, by, R, by + 144], radius=14, fill=GREY_BG)
    text(d, (M + 24, by + 18), "보조배터리 = 전파번호 없음", 23, INK, R - 24, bold=True)
    para(d, (M + 24, by + 56),
         "직류만 입출력하는 배터리류·승강압 케이블은 적합성평가 대상에서 제외됩니다(국립전파연구원 민원사례, 2025-03-18).",
         19, (72, 74, 80), R - M - 48, 1.38, tag="pb")

    brand(d, H, "국립전파연구원 · 제품안전정보센터")
    out = os.path.join(IMG, "kc-fig-two-tracks.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 1 · 그림 3
def kc_bait():
    H = 1438
    img, d, y = canvas(
        H, "알리 미끼 옵션 · 실제 사례",
        "검색 화면의 최저가는", "본체가 아닌 경우가 많습니다",
        "옵션 목록 끝까지 열고, 가장 싼 것과 가장 비싼 것의 구성을 비교하십시오",
    )

    items = [
        ("출력·플러그가 다름", "같은 제목에 65W/100W, US/EU/KR가 섞임", "유그린 100W 페이지 최저가 36,700원 = 65W·EU", ACCENT, WARM_BG),
        ("베어본(본체 아님)", "RAM·SSD 없는 'Barebone' 옵션", "GMKtec G3 Plus 217,200원 vs 8/128 321,600원", BLUE, BLUE_BG),
        ("케이블·부품 단품", "제목은 충전기, 옵션은 'Cable only'", "유그린 100W·벨킨 200W 모두 케이블 미포함", GREEN, GREEN_BG),
        ("변형 6종", "TYPE1~6, Z2M/Tuya, PIR 겸용", "투야 센서는 옵션마다 앱·허브가 다름", INK, GREY_BG),
        ("추가금 옵션", "'+317,210원' 같은 옵션 가산", "LG A9S 세트 661,790원은 기본 구성 값", ACCENT, WARM_BG),
        ("모델 코드 없음", "'2026년형'만 적힌 제목", "삼성 M7 M70D·M70F 표기 없음", BLUE, BLUE_BG),
    ]
    for i, (head, body, real, col, bg) in enumerate(items):
        d.rounded_rectangle([M, y, R, y + 168], radius=12, fill=bg)
        num_badge(d, (M + 22, y + 22), i + 1, col)
        text(d, (M + 74, y + 24), head, 24, INK, R - 22, bold=True, tag=head)
        para(d, (M + 24, y + 74), body, 19, (72, 74, 80), R - M - 48, 1.34, tag=head + "b1")
        para(d, (M + 24, y + 122), "실제: " + real, 18, col, R - M - 48, 1.30, tag=head + "b2")
        y += 182

    brand(d, H, "알리 상품 페이지 · 2026-12-11 확인")
    out = os.path.join(IMG, "kc-fig-bait.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 1
def pd_rails():
    H = 1230
    img, d, y = canvas(
        H, "USB PD · 전압과 전류",
        "같은 5A가 아니라", "전압이 다른 이야기입니다",
        "60W와 100W는 전류가, 100W와 140W는 전압이 갈립니다",
    )

    base_y = y + 300
    bars = [
        ("60W", "20V", "3A", 86, (150, 152, 158)),
        ("65W", "20V", "3.25A", 93, (110, 112, 118)),
        ("100W", "20V", "5A", 143, ACCENT),
        ("140W", "28V", "5A", 200, GREEN),
    ]
    bw, gap = 136, 30
    x0 = M + 26
    for i, (wat, volt, amp, bh, col) in enumerate(bars):
        bx = x0 + i * (bw + gap)
        d.rounded_rectangle([bx, base_y - bh, bx + bw, base_y], radius=7, fill=col)
        d.text((bx + bw / 2, base_y - bh - 66), wat, font=f(28, True), fill=INK, anchor="ma")
        d.text((bx + bw / 2, base_y - bh - 36), f"{volt} × {amp}", font=f(18), fill=SUB, anchor="ma")
    d.line([(x0 - 8, base_y), (x0 + 4 * (bw + gap) - gap + 8, base_y)], fill=SUB, width=2)
    text(d, (x0, base_y + 16), "20V까지가 PD 3.0(SPR) · 28V부터 PD 3.1(EPR)", 18, SUB, R - M)

    ly = base_y + 62
    d.rounded_rectangle([M, ly, R, ly + 296], radius=12, fill=CARD, outline=LINE, width=2)
    rows = [
        ("60W", "20V × 3A", "3A 케이블", "13~15인치 노트북", (150, 152, 158)),
        ("65W", "20V × 3.25A", "3A 케이블", "노트북·태블릿", (110, 112, 118)),
        ("100W", "20V × 5A", "5A E-Marker", "14인치 맥북프로", ACCENT),
        ("140W", "28V × 5A", "EPR 50V·5A", "16인치 맥북프로", GREEN),
    ]
    ry = ly + 18
    for wat, rail, cable, dev, col in rows:
        d.rounded_rectangle([M + 20, ry + 6, M + 100, ry + 40], radius=6, fill=col)
        d.text((M + 60, ry + 22), wat, font=f(19, True), fill=(255, 255, 255), anchor="mm")
        text(d, (M + 118, ry + 10), rail, 19, (58, 60, 66), M + 300, tag=wat + "rail")
        text(d, (M + 306, ry + 10), cable, 19, (58, 60, 66), M + 470, tag=wat + "cable")
        text(d, (M + 476, ry + 10), dev, 19, (58, 60, 66), R - 20, tag=wat + "dev")
        ry += 56
    d.line([(M + 16, ly + 240), (R - 16, ly + 240)], fill=LINE, width=1)
    text(d, (M + 20, ly + 256), "왼쪽부터 출력 · 전압×전류 · 필요한 케이블 · 대표 기기", 16, SUB, R - 20)

    ny = ly + 318
    d.rounded_rectangle([M, ny, R, ny + 150], radius=12, fill=WARM_BG)
    text(d, (M + 22, ny + 18), "케이블이 상한을 만듭니다", 22, ACCENT, R - 22, bold=True)
    para(d, (M + 22, ny + 56),
         "100W 충전기 + 60W 케이블 = 60W. 140W 어댑터 + 100W 케이블 = 100W. 경고 없이 낮은 값으로 협상됩니다.",
         19, (120, 56, 32), R - M - 44, 1.38, tag="cap")

    brand(d, H, "USB-IF · 제조사 공개 사양")
    out = os.path.join(IMG, "pd-fig-rails.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 2
def pd_cables():
    H = 990
    img, d, y = canvas(
        H, "케이블 세 갈래",
        "3A · 5A · EPR,", "어디까지 통하는지",
        "3A를 넘는 전류는 E-Marker가 있는 케이블만 흘립니다",
    )

    cols = [
        ("3A 케이블", "E-Marker 없음", ["60W까지", "20V × 3A", "폰·태블릿·65W 노트북"], (68, 70, 76), GREY_BG),
        ("5A 케이블", "E-Marker 있음", ["100W까지", "20V × 5A", "14인치 맥북프로·윈도우 노트북"], ACCENT, WARM_BG),
        ("EPR 케이블", "E-Marker 50V·5A", ["240W까지", "28V · 36V · 48V", "16인치 맥북프로 140W"], GREEN, GREEN_BG),
    ]
    colw = (R - M - 24) // 3
    for i, (title, emark, rows, col, bg) in enumerate(cols):
        x0 = M + i * (colw + 12)
        d.rounded_rectangle([x0, y, x0 + colw, y + 262], radius=14, fill=bg)
        text(d, (x0 + 18, y + 18), title, 23, col, x0 + colw - 18, bold=True, tag=title)
        text(d, (x0 + 18, y + 52), emark, 17, SUB, x0 + colw - 18, tag=title + "em")
        yy = y + 88
        for j, r in enumerate(rows):
            yy = para(d, (x0 + 18, yy), r, 19 if j else 21, INK if j == 0 else (72, 74, 80),
                      colw - 36, 1.34, j == 0, tag=title + str(j))
            yy += 10

    ny = y + 284
    d.rounded_rectangle([M, ny, R, ny + 244], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, ny + 18), "충전기와 케이블의 조합", 23, INK, R - 24, bold=True)
    rows = [
        ("140W 어댑터 + 5A 100W 케이블", "100W에서 멈춤", ACCENT),
        ("100W 충전기 + 3A 60W 케이블", "60W에서 멈춤", ACCENT),
        ("100W 충전기 + 5A 케이블", "100W", GREEN),
        ("140W 어댑터 + EPR 240W 케이블", "140W", GREEN),
    ]
    ry = ny + 62
    for k, v, col in rows:
        text(d, (M + 24, ry), k, 19, (58, 60, 66), R - 190, tag=k)
        d.text((R - 24, ry - 2), v, font=f(19, True), fill=col, anchor="ra")
        ry += 44

    by = ny + 266
    d.rounded_rectangle([M, by, R, by + 104], radius=12, fill=GREY_BG)
    para(d, (M + 22, by + 20),
         "USB-IF는 2021-12-22부로 100W(20V·5A) 케이블 인증을 중단했습니다. 그래서 요즘 케이블은 60W와 240W 두 등급으로 표기합니다.",
         19, (72, 74, 80), R - M - 44, 1.38, tag="usbif")

    brand(d, H, "USB-IF · UL Solutions")
    out = os.path.join(IMG, "pd-fig-cables.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ 가이드 2 · 그림 3
def pd_split():
    H = 1090
    img, d, y = canvas(
        H, "멀티포트 분배표 읽기",
        "광고의 W는 합계입니다", "한 포트 값은 따로 봅니다",
        "노트북은 언제나 첫 포트(C1)에 꽂으십시오",
    )

    # 유그린
    d.rounded_rectangle([M, y, R, y + 356], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, y + 16), "유그린 Nexode Pro 100W (2C1A)", 23, INK, R - 24, bold=True)
    text(d, (M + 24, y + 50), "한 포트 100W · 합계 100W", 18, SUB, R - 24)

    groups = [
        ("C1 단독", [("C1", 100, ACCENT)]),
        ("C1+C2", [("C1", 65, ACCENT), ("C2", 30, BLUE)]),
        ("C1+C2+A", [("C1", 65, ACCENT), ("C2", 7.5, BLUE), ("A", 7.5, BLUE)]),
    ]
    gy = y + 92
    scale = 3.2
    for label, bars in groups:
        text(d, (M + 24, gy + 6), label, 18, (58, 60, 66), M + 158, bold=True)
        x = M + 172
        for name, watt, col in bars:
            w = max(int(watt * scale), 40)
            d.rounded_rectangle([x, gy, x + w, gy + 30], radius=5, fill=col)
            lab = f"{name} {watt:g}W"
            if w < 90:
                d.text((x + w + 7, gy + 6), lab, font=f(15, True), fill=(58, 60, 66))
                x += w + 80
            else:
                d.text((x + 9, gy + 6), lab, font=f(16, True), fill=(255, 255, 255))
                x += w + 14
        gy += 54
    para(d, (M + 24, y + 244),
         "합계가 100W여도 3개를 꽂으면 C1은 65W이고, 폰은 7.5W로 떨어집니다.",
         18, ACCENT, R - M - 48, 1.34, tag="ugreen-note")
    text(d, (M + 24, y + 278), "PPS 5A는 C1에만 표기됩니다 — 폰을 C2에 꽂으면 초고속 충전이 안 될 수 있습니다", 16, (72, 74, 80), R - 24, tag="pps-note")
    text(d, (M + 24, y + 310), "출처: 유그린 X757 공식 사양", 15, SUB, R - 24)

    # 벨킨
    by = y + 378
    d.rounded_rectangle([M, by, R, by + 330], radius=14, fill=WARM_BG)
    text(d, (M + 24, by + 16), "벨킨 부스트업 프로 200W (4포트)", 23, (120, 56, 32), R - 24, bold=True)
    text(d, (M + 24, by + 50), "한 포트 최대 140W · 네 개 동시 70+70+30+30", 18, SUB, R - 24)
    base = by + 232
    maxh = 118
    bw = 104
    gap = 40
    x0 = M + 44
    bars = [("C1", 70, ACCENT), ("C2", 70, ACCENT), ("C3", 30, BLUE), ("C4", 30, BLUE)]
    for i, (lab, p, col) in enumerate(bars):
        bx = x0 + i * (bw + gap)
        bh = int(maxh * p / 70)
        d.rounded_rectangle([bx, base - bh, bx + bw, base], radius=6, fill=col)
        d.text((bx + bw / 2, base - bh - 30), f"{p}W", font=f(24, True), fill=INK, anchor="ma")
        d.text((bx + bw / 2, base + 10), lab, font=f(19), fill=SUB, anchor="ma")
    d.line([(x0 - 6, base), (x0 + 4 * (bw + gap) - gap + 6, base)], fill=SUB, width=2)
    para(d, (M + 24, by + 276),
         "네 개를 다 꽂으면 16인치 맥북프로 몫이 140W에서 70W로 내려갑니다.",
         18, (120, 56, 32), R - M - 48, 1.34, tag="belkin")

    brand(d, H, "유그린 · 벨킨 공개 사양")
    out = os.path.join(IMG, "pd-fig-split.png")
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
    text(d, (70, 150), l1, 88, PAPER, w - 90, bold=True)
    text(d, (70, 258), l2, 88, PAPER, w - 90, bold=True)
    text(d, (72, 392), note, 30, SUB, w - 90)

    cy = 508
    for i, c in enumerate(chips):
        wd = tw(d, c, 28)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 60], radius=30, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 14), c, font=f(28), fill=(228, 224, 216))
        cy += 78

    if kind == "kc":
        cx0, cy0 = 880, 250
        d.rounded_rectangle([cx0, cy0, w - 80, cy0 + 400], radius=20, fill=(252, 250, 246))
        d.text((cx0 + 32, cy0 + 26), "적합성평가 현황 · 조회 결과", font=f(22), fill=SUB)
        d.rounded_rectangle([cx0 + 32, cy0 + 66, cx0 + 210, cy0 + 108], radius=8, fill=(28, 112, 84))
        d.text((cx0 + 44, cy0 + 74), "조회됨", font=f(24, True), fill=(255, 255, 255))
        rows = [("인증번호", "R-R-ugL-X757"), ("상호", "Ugreen Group Limited"),
                ("모델명", "X757 · 직류전원장치"), ("인증연월일", "2024-06-20")]
        ry = cy0 + 130
        for k, v in rows:
            d.text((cx0 + 32, ry), k, font=f(19), fill=SUB)
            d.text((cx0 + 150, ry - 3), v, font=f(22, True), fill=INK)
            ry += 56
        d.text((cx0 + 32, cy0 + 356), "rra.go.kr/conform/번호", font=f(19), fill=ACCENT)
    elif kind == "pd":
        bx0 = 900
        base = 700
        for i, (lab, watt, col, bh) in enumerate([
            ("60W", "20V·3A", (120, 122, 128), 128),
            ("100W", "20V·5A", ACCENT, 200),
            ("140W", "28V·5A", GREEN, 268),
        ]):
            x = bx0 + i * 190
            d.rounded_rectangle([x, base - bh, x + 140, base], radius=8, fill=col)
            d.text((x + 70, base - bh - 96), lab, font=f(40, True), fill=PAPER, anchor="ma")
            d.text((x + 70, base - bh - 46), watt, font=f(22), fill=SUB, anchor="ma")
        d.line([(bx0 - 16, base), (bx0 + 3 * 190 - 50, base)], fill=(90, 92, 98), width=3)
        d.text((bx0, base + 22), "케이블: 3A → 5A → EPR", font=f(24), fill=(206, 200, 190))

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
    text(d, (62, 110), l1, 58, PAPER, w - 100, bold=True)
    text(d, (62, 184), l2, 58, PAPER, w - 100, bold=True)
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
    kc_flow()
    kc_two_tracks()
    kc_bait()
    pd_rails()
    pd_cables()
    pd_split()

    thumb("thumb-kc-cert.png", "OVERSEAS BUYING · CHECK", "KC 인증 조회,", "관부가세까지",
          ["R-R- 조회 3분", "미끼 옵션 6가지", "150달러 기준"], "알리 전자제품 사기 전 확인 순서", kind="kc")
    thumb("thumb-pd-guide.png", "USB PD · PPS · CABLE", "65W·100W·140W,", "케이블이 갈랐다",
          ["20V 3A vs 5A", "28V EPR 140W", "멀티포트 분배"], "충전기 W 숫자만 보고 사면 60W가 나옵니다", accent=GREEN, kind="pd")

    og_card("og-kc-cert.png", "구매 가이드 · 해외직구", "KC 인증 조회와", "미끼 옵션·관부가세",
            "제휴 링크 없는 정보성 가이드 · 2026-12-11 기준",
            ["R-R- 번호 조회", "150달러 목록통관", "미끼 옵션 6가지"])
    og_card("og-pd-guide.png", "구매 가이드 · 충전기", "PD·PPS 65W·100W·140W", "5A 케이블 조건",
            "제휴 링크 없는 정보성 가이드 · 2026-12-11 기준",
            ["20V 3A vs 5A", "28V EPR 140W", "삼성 45W PPS"], accent=GREEN)
