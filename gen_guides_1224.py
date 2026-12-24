#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-24)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① USB-C 케이블 종류 — 480Mbps·USB 10/20/40/80Gbps·썬더볼트 5 120Gbps, 4개 고속 레인,
      4K 120Hz 10bit 4:4:4 = 40.1Gbps vs DP 1.4 HBR3 25.92Gbps
  ② IP 등급 읽는 법 — IEC 60529 두 자리(고체 0~6, 물 0~9K), IP68 제조사 조건,
      5ATM(정지 50m·10분)과 IPX8(1.5m·30분), 젖었을 때 건조 절차

도해는 모바일에서도 읽히도록 캔버스를 840px로 좁게 잡고 글자를 크게 쓴다.
"""
import math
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


# ============================================================ ① USB-C 그림 1
def usbc_speed():
    H = 1120
    img, d, y = canvas(
        H, "USB-C · 데이터 속도",
        "같은 USB-C 커넥터,",
        "480Mbps에서 120Gbps까지",
        "막대 길이는 로그 눈금(속도가 2배면 같은 길이만큼 길어짐). 이름은 USB-IF 소비자용 표기와 규격 이름을 함께 적었습니다.",
    )
    rows = [
        ("USB 2.0", "Hi-Speed USB", 480, "480Mbps · 기본 충전 케이블", SUB),
        ("USB 5Gbps", "USB 3.2 Gen 1", 5000, "5Gbps · 고속 레인 1개", BLUE),
        ("USB 10Gbps", "Gen 2 / Gen 1×2", 10000, "10Gbps · USB-C 2레인(5Gbps×2)도", BLUE),
        ("USB 20Gbps", "USB 3.2 Gen 2×2", 20000, "20Gbps · USB-C 2레인(10Gbps×2)", GREEN),
        ("USB 40Gbps", "USB4 1.0", 40000, "40Gbps · DP·PCIe·USB3 터널링", GREEN),
        ("USB 80Gbps", "USB4 v2", 80000, "80Gbps · PAM3, 비대칭 120/40", ACCENT),
        ("TB5 Boost", "썬더볼트 5", 120000, "120Gbps(송신)·40Gbps(수신)", ACCENT),
    ]
    x0, x1 = M + 172, R - 110
    lo, hi = math.log2(480), math.log2(120000)
    for lab, subn, val, note, col in rows:
        text(d, (M, y - 2), lab, 18, INK, x0 - 8, bold=True)
        text(d, (M, y + 20), subn, 12, SUB, x0 - 8)
        frac = (math.log2(val) - lo) / (hi - lo)
        w = max(8, int((x1 - x0) * frac))
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 32], radius=9, fill=col)
        lab2 = f"{val/1000:g}Gbps" if val >= 1000 else f"{val}Mbps"
        text(d, (x0 + w + 8, y + 4), lab2, 16, col, R + 6, bold=True)
        text(d, (x0, y + 38), note, 13, SUB, R)
        y += 72
    y += 6

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "USB-IF 소비자용 이름 (2022-09 개편, 2024-01 지침)", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "USB 5Gbps·10Gbps·20Gbps·40Gbps·80Gbps 다섯 이름만 쓰고, USB 3.2 Gen 2×2·USB4 Version 2.0·SuperSpeed는 제품명·포장에 쓰지 말라고 안내합니다. 최대 속도는 480Mbps의 250배(120Gbps)입니다.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 120

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "충전 W와 데이터 Gbps는 별개입니다", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "애플 240W USB-C 충전 케이블: 충전 240W · 데이터 USB 2(480Mbps). 애플 Thunderbolt 5 Pro 케이블(1m): 120Gb/s · 240W · DP 2.1 UHBR20. 애플 Thunderbolt 4 Pro 케이블(1.8m·3m): 40Gb/s · 100W · DP HBR3.",
         15, (110, 40, 30), R - M - 36, 1.36)

    brand(d, H, "USB-IF · Apple · 픽얼리 계산")
    out = os.path.join(IMG, "usbc-fig-speed.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① USB-C 그림 2
def usbc_lanes():
    H = 1180
    img, d, y = canvas(
        H, "USB-C · 고속 레인 4개",
        "레인 4개를 DisplayPort와",
        "USB 3.2가 나눠 씁니다",
        "USB-C 커넥터의 고속 차동 쌍은 4개. USB 2.0 데이터(D+/D−)와 USB PD 전원은 별도 핀으로 어떤 구성에서도 함께 흐릅니다(VESA).",
    )

    def lane_bar(yy, blocks, note, colmap):
        # blocks: list of (label, span, color)
        bx, bw = M, R - M
        total = sum(s for _, s, _ in blocks)
        x = bx
        for lab, span, col in blocks:
            w = int(bw * span / total)
            d.rounded_rectangle([x + 2, yy, x + w - 2, yy + 54], radius=8, fill=col)
            text(d, (x + 12, yy + 14), lab, 16, WHITE if col != GREY_BG else INK, x + w - 8, bold=True)
            x += w
        d.rounded_rectangle([bx, yy + 62, R, yy + 96], radius=8, fill=GREY_BG, outline=LINE)
        d.rounded_rectangle([bx, yy + 62, bx + 250, yy + 96], radius=8, fill=(210, 205, 195))
        text(d, (bx + 12, yy + 69), "USB 2.0 (D+/D−)", 14, INK, bx + 244, bold=True)
        d.rounded_rectangle([bx + 254, yy + 62, R, yy + 96], radius=8, fill=(210, 205, 195))
        text(d, (bx + 268, yy + 69), "USB PD 전원 (CC 핀)", 14, INK, R - 6, bold=True)
        text(d, (bx, yy + 104), note, 13, SUB, R)

    text(d, (M, y), "A. DisplayPort Alt Mode — DP 4레인 (USB 데이터는 USB 2.0만)", 17, INK, R, bold=True)
    y += 30
    lane_bar(y, [("DisplayPort 레인 4개 — DP 1.4 HBR3 25.92Gbps까지", 4, BLUE)], "최고 영상 대역폭: 4레인 HBR3로 5K@60 24bpp(압축 없음). USB 3.2 데이터는 함께 못 보냄.", None)
    y += 142

    text(d, (M, y), "B. DisplayPort 2레인 + USB 3.2 2레인 (도크·USB 허브 모니터)", 17, INK, R, bold=True)
    y += 30
    lane_bar(y, [("DisplayPort 2레인", 2, BLUE), ("USB 3.2 2레인 (10Gbps)", 2, GREEN)],
             "2레인 HBR3: 4K@60 24bpp(압축 없음), DSC로 5K@60. VESA: 2레인이 USB-C DP Alt Mode에서 흔한 구성.", None)
    y += 142

    text(d, (M, y), "C. USB4·썬더볼트 — 레인을 나누지 않고 터널링", 17, INK, R, bold=True)
    y += 30
    lane_bar(y, [("USB4 패브릭 — DP·PCIe·USB 3.2를 동적으로 배분 (40·80·120Gbps)", 4, PURPLE)],
             "USB4 1.0은 호스트 20Gbps 필수·40Gbps 선택. TB5는 80Gbps(양방향), Boost 시 120Gbps 송신·40Gbps 수신.", None)
    y += 142

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "DisplayPort Alt Mode의 배선", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "DisplayPort AUX 채널은 SBU 핀, HPD(핫플러그 감지)는 CC 핀으로 갑니다. 4레인 DP는 USB 2.0과 함께 동작하고, 2레인 DP는 남은 2레인으로 USB 3.2(10Gbps)를 동시에 보냅니다(VESA 2014).",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 128

    d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "‘USB-C면 화면이 나온다’는 아닙니다", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "포트가 DisplayPort Alt Mode를 지원해야 하고, 케이블이 DisplayPort를 포함한 ‘풀 피처(Full-Feature)’ 케이블이어야 합니다. 충전 전용 케이블로는 화면이 나오지 않습니다.",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "VESA · USB-IF · TI")
    out = os.path.join(IMG, "usbc-fig-lanes.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① USB-C 그림 3
def usbc_video():
    H = 1150
    img, d, y = canvas(
        H, "USB-C · 영상 대역폭",
        "4K 120Hz 10bit 4:4:4는 40.1Gbps,",
        "DP 1.4 HBR3는 25.92Gbps",
        "막대는 CTA-861 픽셀 클록(60Hz 594MHz·120Hz 1,188MHz) × 픽셀당 비트 × 18/16 여유로 픽얼리가 계산한 값. 세로선은 VESA가 밝힌 사용 가능한 데이터 대역폭.",
    )
    bx, x1 = M + 250, R - 90
    maxv = 85.0

    def X(v):
        return bx + int((x1 - bx) * v / maxv)

    rows = [
        ("4K 60Hz 8bit 4:4:4", 16.0, "16.0Gbps", GREEN),
        ("4K 60Hz 10bit 4:4:4", 20.0, "20.0Gbps", GREEN),
        ("4K 120Hz 10bit 4:2:0", 20.0, "20.0Gbps", GREEN),
        ("4K 120Hz 8bit 4:4:4", 32.1, "32.1Gbps", ACCENT),
        ("4K 120Hz 10bit 4:4:4", 40.1, "40.1Gbps", ACCENT),
    ]
    ry = y
    for lab, val, vtxt, col in rows:
        text(d, (M, ry), lab, 17, INK, M + 250, bold=True)
        xv = X(val)
        d.rounded_rectangle([bx, ry + 2, xv, ry + 28], radius=7, fill=col)
        text(d, (xv + 8, ry + 3), vtxt, 16, col, R + 4, bold=True)
        ry += 44
    y = ry + 10

    # reference lines drawn as a small legend chart
    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "USB-C 영상이 낼 수 있는 데이터 대역폭 (VESA)", 17, INK, R - 30, bold=True)
    refs = [
        ("DP 1.4 HBR3 · 2레인 (USB 3.2와 함께 쓸 때)", 12.96, "12.96Gbps", GOLD),
        ("DP 1.4 HBR3 · 4레인", 25.92, "25.92Gbps", BLUE),
        ("DP 2.1 UHBR20 · 4레인", 77.37, "77.37Gbps", PURPLE),
    ]
    yy = y + 42
    for lab, val, vtxt, col in refs:
        text(d, (M + 18, yy), lab, 15, INK, M + 340, bold=True)
        xa, xb = M + 350, R - 96
        d.rounded_rectangle([xa, yy + 3, xb, yy + 21], radius=9, fill=(226, 221, 211))
        d.rounded_rectangle([xa, yy + 3, xa + max(8, int((xb - xa) * val / maxv)), yy + 21], radius=9, fill=col)
        text(d, (xb + 6, yy + 1), vtxt, 14, col, R + 4, bold=True)
        yy += 34
    y += 166

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "경계 — 25.92Gbps를 넘으면 DSC 또는 DP 2.1", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "4K 120Hz 10bit 4:4:4(40.1Gbps)는 HBR3 4레인 데이터 25.92Gbps를 넘어 DSC 압축이 필요합니다. 4K 120Hz 10bit 4:2:0(20.0Gbps)은 HBR3 4레인 안에 들어갑니다. DP 2.1 UHBR20은 4레인 페이로드 77.37Gbps(128b/132b)입니다.",
         15, (110, 40, 30), R - M - 36, 1.36)
    y += 120

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "VESA 표 그대로: 레인 구성별 화면 능력 (DP 1.4a HBR3)", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "4레인·압축 없음 5K@60 24bpp / 4레인·DSC 8K@60 30bpp / 2레인·압축 없음 4K@60 24bpp / 2레인·DSC 5K@60 24bpp. 30bpp는 DisplayHDR 동작에 필요합니다. DP 2.1은 4레인 10K@60, 2레인 8K@30, DSC로 16K@60(4레인)·10K@72(2레인)입니다.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 128

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=GREEN_BG)
    para(d, (M + 18, y + 12),
         "DP 1.4 HBR3 = 레인당 8.1Gbps × 4 = 32.4Gbps, 8b/10b 부호화로 데이터 25.92Gbps(32.4×0.8). DP 2.1 UHBR20 = 레인당 20Gbps × 4 = 80Gbps, 128b/132b로 페이로드 77.37Gbps.",
         15, (34, 78, 70), R - M - 36, 1.36)

    brand(d, H, "VESA · CTA-861 · 픽얼리 계산")
    out = os.path.join(IMG, "usbc-fig-video.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① USB-C 그림 4
def usbc_pick():
    H = 1210
    img, d, y = canvas(
        H, "USB-C · 고르는 순서",
        "포트가 먼저, 케이블 표기는",
        "그다음입니다",
        "상품 페이지의 ‘USB-C’라는 글자만 보고 사면 480Mbps 케이블이 올 수 있습니다. 여섯 줄만 순서대로 확인하십시오.",
    )
    steps = [
        ("① 포트", "내 기기 USB-C가 USB 2·5·10·20·40·80Gbps, 썬더볼트 중 무엇인지 설명서·사양에서 확인."),
        ("② 케이블 표기", "포장에 Gbps 숫자가 있는지(USB 5/10/20/40/80Gbps). ‘USB 3.2’나 ‘USB4’만 있으면 숫자를 묻습니다."),
        ("③ 영상", "포트가 DisplayPort Alt Mode를 지원하는지, 케이블이 풀 피처인지, USB-C→DP 케이블은 방향(단방향)이 맞는지."),
        ("④ 해상도·DSC", "4K 120Hz 10bit 4:4:4(40.1Gbps)는 DSC나 DP 2.1 필요. USB 3.2와 함께 쓰는 도크는 DP 2레인으로 줄어듦."),
        ("⑤ 충전", "100W 이상은 5A E-Marker, 140W 이상은 EPR 케이블. 충전 W와 데이터 Gbps는 따로 봅니다."),
        ("⑥ 기기", "아이폰 15·16 프로만 USB 3 10Gbps(10Gb/s 케이블 조건). 일반 15·16은 USB 2 480Mbps."),
    ]
    for i, (head, body) in enumerate(steps):
        bg = BLUE_BG if i % 2 == 0 else GREY_BG
        d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 18, BLUE if i % 2 == 0 else INK, M + 160, bold=True)
        para(d, (M + 168, y + 9), body, 14, (56, 58, 64), R - M - 184, 1.34)
        y += 94
    y += 6

    d.rounded_rectangle([M, y, R, y + 120], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "10GB 파일 이론 시간 — 80Gbit ÷ 링크 속도 (픽얼리 계산)", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "USB 2.0 480Mbps 2분 47초 · USB 5Gbps 16초 · 10Gbps 8초 · 20Gbps 4초 · 40Gbps 2초 · 80Gbps 1초 · 썬더볼트 5 120Gbps 0.7초. 실제는 프로토콜 오버헤드와 저장장치 속도로 더 깁니다.",
         15, (34, 78, 70), R - M - 36, 1.36)
    y += 136

    d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "240W 케이블이 USB 2일 수 있습니다", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "애플 240W USB-C 충전 케이블(2m)은 최대 240W 충전·USB 2 데이터입니다. 반대로 애플 썬더볼트 5 Pro 케이블(1m)은 120Gb/s·240W·DP 2.1 UHBR20입니다.",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "USB-IF · VESA · Intel · Apple")
    out = os.path.join(IMG, "usbc-fig-pick.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② IP 그림 1
def ip_code():
    H = 1190
    img, d, y = canvas(
        H, "IP 등급 · 두 자리 읽기",
        "IP 6 8 — 앞은 먼지,",
        "뒤는 물입니다",
        "IEC 60529: 첫째 숫자 0~6(고체·접촉), 둘째 숫자 0~9K(물). 물 등급만 표시할 때는 IPX4·IPX8처럼 X를 넣습니다. 하이픈은 쓰지 않습니다(IPX-8은 잘못된 표기).",
    )
    # big code
    cw, chh = 150, 130
    bx = M + 20
    text(d, (bx, y + 18), "IP", 76, INK, bold=True)
    d.rounded_rectangle([bx + 130, y, bx + 130 + cw, y + chh], radius=14, fill=BLUE_BG, outline=BLUE, width=3)
    d.rounded_rectangle([bx + 130 + cw + 12, y, bx + 130 + 2 * cw + 12, y + chh], radius=14, fill=GREEN_BG, outline=GREEN, width=3)
    d.text((bx + 130 + cw // 2, y + chh // 2 - 2), "6", font=f(84, True), fill=BLUE, anchor="mm")
    d.text((bx + 130 + cw + 12 + cw // 2, y + chh // 2 - 2), "8", font=f(84, True), fill=GREEN, anchor="mm")
    text(d, (bx + 130 + 34, y + chh + 6), "고체·먼지", 18, BLUE, bold=True)
    text(d, (bx + 130 + cw + 50, y + chh + 6), "물", 18, GREEN, bold=True)
    ex = bx + 130 + 2 * cw + 52
    text(d, (ex, y + 14), "예: IP68", 26, INK, R + 6, bold=True)
    para(d, (ex, y + 52), "먼지 통과 없음(6) + 1m보다 깊은 잠수, 제조사가 정한 조건(8). IP67이면 1m·30분, IPX4면 물 튀김만입니다.",
         17, (60, 62, 68), R - ex, 1.34)
    y += chh + 52

    # solid digit table
    d.rounded_rectangle([M, y, R, y + 262], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "첫째 숫자 — 고체·먼지 (0~6)", 18, BLUE, R - 30, bold=True)
    solid = [
        ("0", "보호 없음"), ("1", "지름 50mm 이상"), ("2", "지름 12.5mm 이상(손가락)"),
        ("3", "지름 2.5mm 이상(공구)"), ("4", "지름 1mm 이상(전선)"),
        ("5", "먼지 보호 — 작동을 방해할 만큼 쌓이지 않음"), ("6", "먼지 통과 없음(방진) — 진공 시험 최대 8시간"),
    ]
    yy = y + 44
    for num, desc in solid:
        col = GREEN if num == "6" else INK
        text(d, (M + 22, yy), num, 17, col, M + 44, bold=True)
        text(d, (M + 60, yy), desc, 15, (56, 58, 64) if num != "6" else GREEN, R - 20, bold=(num == "6"))
        yy += 30
    y += 278

    # water digit summary
    d.rounded_rectangle([M, y, R, y + 232], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "둘째 숫자 — 물 (0~9K) 요약", 18, BLUE, R - 30, bold=True)
    water = [
        ("4", "물 튀김(사방) — 진동관 10분"), ("5", "물줄기 — 6.3mm 노즐 12.5 L/분"),
        ("6", "강한 물줄기 — 12.5mm 노즐 100 L/분"), ("7", "잠수 1m · 30분"),
        ("8", "연속 잠수 1m 이상 — 제조사가 정한 깊이·시간"),
        ("9K", "80℃ 고압 물줄기 80~100 bar (ISO 20653 · IP6K9K)"),
    ]
    yy = y + 44
    for num, desc in water:
        col = GREEN if num in ("7", "8") else (GOLD if num == "9K" else INK)
        text(d, (M + 22, yy), num, 17, col, M + 58, bold=True)
        text(d, (M + 66, yy), desc, 15, (56, 58, 64), R - 20)
        yy += 30
    y += 248

    d.rounded_rectangle([M, y, R, y + 120], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "등급이 쌓이지 않는 지점", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "6까지는 낮은 등급을 포함합니다. 그러나 7·8은 물줄기(5·6)를 포함하지 않습니다. IPX7·IPX8로만 표시된 기기는 물줄기에 노출시키기에 적합하지 않다고 IEC 60529가 규정합니다. 시험은 모두 담수(민물)로 합니다.",
         15, (110, 40, 30), R - M - 36, 1.36)

    brand(d, H, "IEC 60529 · ISO 20653 · IEC")
    out = os.path.join(IMG, "ip-fig-code.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② IP 그림 2
def ip_water():
    H = 1190
    img, d, y = canvas(
        H, "IP 등급 · 물 시험 조건",
        "1m에 30분은 IPX7뿐,",
        "IPX8은 제조사가 정합니다",
        "IEC 60529 Table 8의 시험 조건 요약. 시험은 모두 담수로 하고, 7·8은 물줄기(5·6) 시험을 포함하지 않습니다.",
    )
    rows = [
        ("1", "수직 낙하수", "1mm/분 · 10분", INK),
        ("2", "15° 기울인 낙하수", "3mm/분 · 4방향 각 2.5분", INK),
        ("3", "60°까지 분사수", "10 L/분 · 50~150kPa · 최소 5분", INK),
        ("4", "물 튀김(사방)", "진동관 10분 또는 노즐 최소 5분", BLUE),
        ("5", "물줄기", "노즐 6.3mm · 12.5 L/분 · 3m에서 30kPa", BLUE),
        ("6", "강한 물줄기", "노즐 12.5mm · 100 L/분 · 3m에서 100kPa", BLUE),
        ("7", "잠수 1m · 30분", "가장 낮은 곳 수면 아래 1,000mm · 30분", GREEN),
        ("8", "연속 잠수(1m 이상)", "깊이·시간 제조사 합의 · IPX7보다 가혹", GREEN),
        ("9K", "고압·고온 물줄기", "80℃ · 14~16 L/분 · 80~100 bar · 4각도 각 30초", GOLD),
    ]
    cy = y
    for num, head, body, col in rows:
        bg = GREY_BG if col in (INK, BLUE) else (GREEN_BG if col == GREEN else GOLD_BG)
        d.rounded_rectangle([M, cy, R, cy + 62], radius=10, fill=bg)
        d.rounded_rectangle([M + 12, cy + 10, M + 72, cy + 52], radius=8, fill=col)
        text(d, (M + 26 if len(num) == 1 else M + 16, cy + 15), num, 22, WHITE, M + 70, bold=True)
        text(d, (M + 88, cy + 8), head, 17, col if col != INK else INK, R - 20, bold=True)
        text(d, (M + 88, cy + 34), body, 14, (60, 62, 68), R - 20)
        cy += 70
    y = cy + 8

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "IPX4·IP54·IP57 — 이어폰은 어디까지?", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "IPX4(물 튀김): 에어팟 프로 1·에어팟 3. IP54(먼지 보호+튀김): 에어팟 4·에어팟 프로 2(USB-C)·갤럭시 버즈3 FE. IP57(방진+1m·30분 잠수): 에어팟 프로 3·에어팟 5·갤럭시 버즈3·버즈3 프로. IP57도 수영·샤워용은 아닙니다.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 120

    d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "IP68이어도 샤워·수압 세척은 등급 밖", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "Apple: 수영·목욕, 샤워 같은 가압·고속 물, 사우나·스팀룸, 의도적 잠수를 피하라. 삼성: 해변·수영장 사용 비권장, 젖은 뒤 잔여물을 헹구고 말리라. IP 시험은 담수 기준이며 소금·염소·비누·세제·향수는 해당하지 않습니다.",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "IEC 60529 · Apple · Samsung")
    out = os.path.join(IMG, "ip-fig-water.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② IP 그림 3
def ip_depth():
    H = 1150
    img, d, y = canvas(
        H, "IP · 깊이와 압력",
        "IP68 6m는 1.58atm,",
        "5ATM 50m는 정지 10분",
        "깊이 1m마다 약 0.097atm이 더해진다고 보고 대기압(1atm)을 포함해 계산(픽얼리 계산). 5ATM·IPX8의 시험 조건은 기준과 시간이 다릅니다.",
    )
    rows = [
        ("IPX7 · IP67", "1m · 30분", 1.0, 1.10, "아이폰 7~XR, SE 2·3세대", BLUE),
        ("IP68", "1.5m · 30분", 1.5, 1.15, "갤럭시 S25, 워치 IPX8(1.5m·30분)", GREEN),
        ("IP68", "6m · 30분", 6.0, 1.58, "아이폰 12~18 Pro(최대 6m)", GREEN),
        ("5ATM", "50m · 10분 정지", 50.0, 5.85, "워치 ISO 22810:2010 (정지 시험)", GOLD),
        ("10ATM · 100m", "100m", 100.0, 10.69, "갤럭시 워치 울트라·애플 워치 울트라", ACCENT),
    ]
    x0, x1 = M + 210, R - 112
    maxv = 11.5
    for badge, cond, dep, atm, note, col in rows:
        text(d, (M, y), badge, 16, col, x0 - 8, bold=True)
        text(d, (M, y + 22), cond, 12, SUB, x0 - 8)
        w = int((x1 - x0) * atm / maxv)
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 32], radius=9, fill=col)
        text(d, (x0 + w + 8, y + 4), f"{atm:.2f}atm", 15, col, R + 6, bold=True)
        text(d, (x0, y + 38), note, 13, SUB, R)
        y += 70
    y += 6

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=GOLD_BG)
    text(d, (M + 18, y + 10), "5ATM은 ‘수영 깊이 50m’가 아닙니다", 17, GOLD, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "삼성 UK: 5ATM은 민물 50m에서 10분간 움직이지 않고 담가 두는 시험(ISO 22810:2010). IPX8은 민물 1.5m·30분(IEC 60529). 삼성 뉴질랜드: 10m마다 1atm이 더해지며, 움직이는 활동은 얕은 물에서만 권장합니다.",
         15, (94, 68, 22), R - M - 36, 1.36)
    y += 128

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "애플 워치 울트라 — 100m 등급, 다이빙 한도는 40m", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "애플 워치 시리즈 2 이후·SE: 50m(ISO 22810:2010), 시리즈 7 이후 IP6X. 애플 워치 울트라: 100m(ISO 22810) + EN13319, 레크리에이션 스쿠버 다이빙 최대 40m. ‘50m’ 등급의 일반 모델은 다이빙·수상 스키를 하면 안 됩니다.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 128

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 12),
         "계산: 절대 압력(atm) = 1 + (1,000 kg/㎥ × 9.81 m/s² × 깊이 m) ÷ 101,325 Pa. 예: 6m → 1 + 58,860 ÷ 101,325 = 1.58atm. 바닷물(약 1.025배)이면 조금 더 높습니다. 이 계산은 픽얼리 계산입니다.",
         15, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "IEC 60529 · ISO 22810 · Apple · Samsung")
    out = os.path.join(IMG, "ip-fig-depth.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② IP 그림 4
def ip_care():
    H = 1200
    img, d, y = canvas(
        H, "IP · 물에 젖었을 때",
        "전원을 끊고 말립니다 —",
        "쌀·열풍·면봉은 금지",
        "Apple 지원 102643·108039, 삼성 US·UK 지원 문서의 안내를 정리했습니다. 액체 손상은 보통 보증에서 제외됩니다.",
    )
    steps = [
        ("① 연결 끊기", "충전 케이블·액세서리를 즉시 뽑습니다. 젖은 상태로 충전하면 핀 부식으로 영구 손상이 생길 수 있습니다(Apple)."),
        ("② 물기 털기", "커넥터를 아래로 향하게 하고 손에 톡톡 칩니다. 삼성은 포트를 아래로 5~10회 가볍게 흔들라고 안내합니다."),
        ("③ 닦고 말리기", "부드러운 보풀 없는 천으로 닦고, 통풍이 되는 건조한 곳에 둡니다. 선풍기의 찬 바람은 도움이 될 수 있습니다(Apple)."),
        ("④ 기다리기", "최소 30분 뒤 시도, 경보가 또 뜨면 최대 24시간(Apple). 삼성: USB 포트 물은 보통 1~2시간에 증발."),
        ("⑤ 충전은 나중에", "완전히 마른 뒤 충전합니다. Apple은 ‘최소 5시간 뒤’라고 안내합니다. 무선 충전은 기기·패드가 마른 뒤 가능."),
        ("⑥ 비오염수는 헹구기", "바다·수영장·음료·비누에 닿았으면 민물로 헹구고 마른 천으로 닦아 말립니다(Apple·Samsung)."),
    ]
    for i, (head, body) in enumerate(steps):
        bg = BLUE_BG if i % 2 == 0 else GREY_BG
        d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 18, BLUE if i % 2 == 0 else INK, M + 190, bold=True)
        para(d, (M + 196, y + 9), body, 14, (56, 58, 64), R - M - 212, 1.34)
        y += 96
    y += 6

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "하지 말 것 — Apple이 명시한 것", 17, ACCENT, R - 30, bold=True)
    bad = ["× 외부 열원(헤어드라이어 등)으로 말리기", "× 압축 공기 분사", "× 면봉·휴지 같은 이물을 커넥터에 넣기", "× 쌀봉지에 넣기 — 쌀 알갱이가 기기를 손상시킬 수 있음"]
    yy = y + 42
    for s in bad:
        text(d, (M + 20, yy), s, 15, (110, 40, 30), R - 30)
        yy += 25
    y += 166

    d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "물기 경보는 보호 장치입니다", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "IP68 이상 갤럭시는 USB 포트에 물기가 감지되면 충전을 멈추고 물방울 아이콘을 띄웁니다(삼성 UK). 아이폰은 ‘Liquid Detected in USB-C Connector’ 경보를 띄웁니다. 경보를 무시하지 말고 말리십시오.",
         14, (34, 78, 70), R - M - 36, 1.34)

    brand(d, H, "Apple Support · Samsung Support")
    out = os.path.join(IMG, "ip-fig-care.png")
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
    text(d, (70, 148), l1, 68, PAPER, w - 90, bold=True)
    text(d, (70, 236), l2, 68, PAPER, w - 90, bold=True)
    text(d, (72, 344), note, 25, SUB, w - 90)

    cy = 446
    for c in chips:
        wd = tw(d, c, 25)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 56], radius=28, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(25), fill=(228, 224, 216))
        cy += 72

    if kind == "usbc":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        bars = [("USB 2.0", 480, SUB), ("USB 5", 5000, BLUE), ("USB 10", 10000, BLUE),
                ("USB 20", 20000, GREEN), ("USB 40", 40000, GREEN), ("USB 80", 80000, ACCENT), ("TB5 120", 120000, ACCENT)]
        yy = by + 40
        lo, hi = math.log2(480), math.log2(120000)
        for lab, v, col in bars:
            text(d, (bx + 28, yy), lab, 19, (226, 222, 214), bx + 140, bold=True)
            bw = max(8, int(230 * (math.log2(v) - lo) / (hi - lo)))
            d.rounded_rectangle([bx + 148, yy + 4, bx + 148 + bw, yy + 28], radius=8, fill=col)
            vtxt = f"{v/1000:g}G" if v >= 1000 else f"{v}M"
            text(d, (bx + 148 + bw + 6, yy + 3), vtxt, 15, col, bx + 514, bold=True)
            yy += 56
        d.text((bx + 260, by + 442), "USB 2 480Mbps → USB4 v2 80Gbps", font=f(22, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 260, by + 480), "애플 240W 케이블 = USB 2 · 4K120 10bit = 40.1Gbps", font=f(18), fill=(206, 200, 190), anchor="ma")
    elif kind == "ip":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        d.text((bx + 260, by + 34), "IP", font=f(56, True), fill=(226, 222, 214), anchor="ma")
        for i, (digit, lab, col) in enumerate([("6", "먼지 통과 없음", BLUE), ("8", "제조사가 정한 잠수", GREEN)]):
            cx = bx + 90 + i * 180
            d.rounded_rectangle([cx, by + 120, cx + 160, by + 290], radius=18, outline=col, width=4, fill=(38, 44, 52))
            d.text((cx + 80, by + 140), digit, font=f(100, True), fill=col, anchor="ma")
            d.text((cx + 80, by + 300), lab, font=f(19, True), fill=(206, 200, 190), anchor="ma")
        rows2 = [("IP67", "1m · 30분", BLUE), ("IP68", "1.5m~6m · 30분", GREEN), ("5ATM", "정지 50m · 10분", GOLD)]
        yy = by + 356
        for a, b2, col in rows2:
            text(d, (bx + 40, yy), a, 22, col, bx + 190, bold=True)
            text(d, (bx + 200, yy), b2, 21, (226, 222, 214), bx + 505)
            yy += 46
        d.text((bx + 260, by + 520 - 6), "", font=f(18), fill=(206, 200, 190), anchor="ma")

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

    usbc_speed()
    usbc_lanes()
    usbc_video()
    usbc_pick()

    ip_code()
    ip_water()
    ip_depth()
    ip_care()

    thumb("thumb-usbc.png", "CONNECTOR · USB-C CABLE GUIDE", "480Mbps에서 120Gbps까지,", "같은 USB-C의 다른 속도",
          ["USB 2 480Mbps · USB4 40 · USB4 v2 80", "애플 240W 케이블은 USB 2", "4K 120Hz 10bit 4:4:4 = 40.1Gbps"],
          "USB-C 케이블 종류 — 480Mbps·USB4·썬더볼트·4K 출력", accent=BLUE, kind="usbc")
    thumb("thumb-ip.png", "RATING · WATER & DUST GUIDE", "IP68은 6m가 아니라", "제조사가 정한 조건",
          ["IP67 1m 30분 · IP68 1.5~6m 30분", "5ATM 정지 50m 10분", "IPX4 물튀김 · IP57 1m 30분"],
          "IP 등급 읽는 법 — IP68·IP67·IPX4·5ATM 방수·방진 차이", accent=GREEN, kind="ip")

    og_card("og-usbc.png", "구매 가이드 · 케이블", "480Mbps에서 120Gbps까지,", "같은 USB-C의 다른 속도",
            "제휴 링크 없는 정보성 가이드 · 2026-12-24 기준",
            ["USB 2 480Mbps", "USB4 40Gbps", "USB 80Gbps", "썬더볼트 5 120Gbps"], accent=BLUE)
    og_card("og-ip.png", "구매 가이드 · 방수·방진", "IP68은 6m가 아니라", "제조사가 정한 조건",
            "제휴 링크 없는 정보성 가이드 · 2026-12-24 기준",
            ["IP67 1m 30분", "IP68 1.5~6m 30분", "5ATM 50m 10분"], accent=GREEN)
