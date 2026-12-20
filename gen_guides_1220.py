#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-20)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 모니터 고르는 법 — IPS·VA·OLED 패널, 주사율·응답속도(GtG·MPRT), PPI, DisplayHDR, 포트
  ② 타이어 교체 시기와 표시 읽기 — 마모한계 1.6mm, DOT 생산연도, 공기압, 겨울용 타이어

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


def badge(d, xy, n, col=ACCENT):
    x, y = xy
    d.ellipse([x, y, x + 36, y + 36], fill=col)
    d.text((x + 18, y + 17), str(n), font=f(20, True), fill=WHITE, anchor="mm")


def hbar(d, x0, x1, y, frac, col, h=30, bg=(226, 221, 211)):
    d.rounded_rectangle([x0, y, x1, y + h], radius=h // 2, fill=bg)
    xe = x0 + max(6, int((x1 - x0) * frac))
    d.rounded_rectangle([x0, y, xe, y + h], radius=h // 2, fill=col)
    return xe


# ============================================================ ① 모니터 그림 1
def mon_panels():
    H = 1000
    img, d, y = canvas(
        H, "모니터 · 패널",
        "IPS·VA·TN·OLED,",
        "장점과 약점이 서로 다릅니다",
        "패널은 시야각·명암비·응답속도·색의 출발점입니다. Mini LED는 패널이 아니라 백라이트입니다.",
    )
    cards = [
        ("IPS", BLUE, BLUE_BG,
         "넓은 시야각·높은 색 정확도. 사무·디자인·영상 편집의 기본.",
         "명암비는 VA·OLED보다 낮고, 백라이트 번짐(bleed)이 생길 수 있음."),
        ("VA", GREEN, GREEN_BG,
         "높은 명암비와 깊은 검정. 곡면 구현이 쉽고 영화·OTT에 유리.",
         "움직임이 빠른 장면에서 잔상·스미어가 생기기 쉬움. 시야각은 IPS보다 좁음."),
        ("TN", INK, GREY_BG,
         "가장 전통적인 LCD. 응답이 빠르고 값이 저렴.",
         "시야각이 좁아 비스듬히 보면 색이 변하고 색 반전이 생김."),
        ("OLED", ACCENT, WARM_BG,
         "픽셀마다 스스로 빛을 냄. 완전한 검정·무한대 명암비, 0.03ms대(GtG) 응답.",
         "번인 위험, 밝은 방에서 흰색이 상대적으로 어두움, 높은 가격, 텍스트 번짐."),
    ]
    cw = (R - M - 16) // 2
    for i, (name, col, bg, pro, con) in enumerate(cards):
        x = M + (i % 2) * (cw + 16)
        yy = y + (i // 2) * 264
        d.rounded_rectangle([x, yy, x + cw, yy + 250], radius=16, fill=bg)
        text(d, (x + 20, yy + 14), name, 30, col, x + cw - 16, bold=True)
        text(d, (x + 20, yy + 62), "강점", 16, col, x + cw - 30, bold=True)
        y1 = para(d, (x + 20, yy + 86), pro, 16, (52, 54, 60), cw - 40, 1.36)
        text(d, (x + 20, yy + 148), "약점", 16, ACCENT, x + cw - 30, bold=True)
        para(d, (x + 20, yy + 172), con, 16, (92, 56, 48), cw - 40, 1.36)
    y += 2 * 264 + 6

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "용도별 출발점", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "문서·사무: IPS면 충분. 영화·어두운 장면: VA 또는 OLED. 빠른 FPS 게임: IPS 고주사율 또는 OLED. "
         "HDR 인증·색 작업: 패널보다 DisplayHDR 등급과 캘리브레이션을 먼저 봅니다.",
         17, (60, 62, 68), R - M - 36, 1.34)

    brand(d, H, "삼성디스플레이 · Samsung · LG 공식")
    out = os.path.join(IMG, "mon-fig-panel.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 모니터 그림 2
def mon_refresh():
    H = 1130
    img, d, y = canvas(
        H, "모니터 · 주사율과 응답속도",
        "144Hz는 1장이 6.9ms,",
        "60Hz는 16.7ms 머뭅니다",
        "주사율(Hz)은 화면을 다시 그리는 횟수, 응답속도(ms)는 픽셀이 색을 바꾸는 시간입니다.",
    )
    bx0, bx1 = M + 104, R - 118
    maxv = 17.0
    rows = [
        ("60Hz", 16.67, "사무·영상 기본", GREEN),
        ("75Hz", 13.33, "약간 부드러움", GREEN),
        ("100Hz", 10.0, "사무·게임 겸용", BLUE),
        ("120Hz", 8.33, "콘솔·게임", BLUE),
        ("144Hz", 6.94, "FPS 게이밍 입문", BLUE),
        ("165Hz", 6.06, "QHD 게이밍", ACCENT),
        ("240Hz", 4.17, "고주사율 게이밍", ACCENT),
        ("360Hz", 2.78, "e스포츠 최상위", ACCENT),
    ]
    for lab, ms, desc, col in rows:
        text(d, (M, y + 4), lab, 20, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * ms / maxv)
        d.rounded_rectangle([bx0, y + 4, bx0 + w, y + 34], radius=9, fill=col)
        text(d, (bx0 + w + 10, y + 5), f"{ms:.1f}ms", 18, col, R, bold=True)
        text(d, (bx0, y + 38), desc, 13, SUB, bx0 + 200)
        y += 62
    y += 6

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "GtG와 MPRT는 다른 값입니다", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "GtG(Gray to Gray)는 픽셀이 한 회색에서 다른 회색으로 바뀌는 시간, MPRT는 움직이는 픽셀이 화면에 보이는 시간입니다. "
         "MPRT는 주사율과 백라이트 스트로빙에 좌우돼, 1ms GtG와 1ms MPRT를 나란히 비교할 수 없습니다.",
         17, (110, 40, 30), R - M - 36, 1.34)
    y += 132

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "GPU가 만드는 프레임률과 다른 숫자입니다", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "144Hz 모니터의 효과를 보려면 게임이 초당 144프레임 안팎을 내야 합니다. 프레임률이 낮으면 같은 장면이 반복됩니다.",
         17, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "HP · BenQ · LG · 삼성디스플레이 공식")
    out = os.path.join(IMG, "mon-fig-refresh.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 모니터 그림 3
def mon_hdr():
    H = 1030
    img, d, y = canvas(
        H, "모니터 · HDR",
        "HDR10은 '형식',",
        "등급은 DisplayHDR입니다",
        "VESA DisplayHDR CTS 1.2(2024-05-07): LCD는 400·500·600·1000·1400, OLED는 True Black 400~1400.",
    )
    bx0, bx1 = M + 126, R - 128
    maxv = 1400.0
    rows = [
        ("DisplayHDR 400", 400, "DCI-P3 90% · 명암 1,300:1", GREEN),
        ("DisplayHDR 500", 500, "DCI-P3 95% · 명암 7,000:1 · 1D 로컬디밍", BLUE),
        ("DisplayHDR 600", 600, "DCI-P3 95% · 명암 8,000:1", BLUE),
        ("DisplayHDR 1000", 1000, "DCI-P3 95% · 2D 로컬디밍 · 명암 30,000:1", ACCENT),
        ("DisplayHDR 1400", 1400, "DCI-P3 95% · 명암 50,000:1", ACCENT),
    ]
    for lab, nits, desc, col in rows:
        text(d, (M, y + 2), lab.replace("DisplayHDR ", "HDR "), 19, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * nits / maxv)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 30], radius=9, fill=col)
        text(d, (bx0 + w + 10, y + 1), f"{nits:,} nit", 17, col, R, bold=True)
        text(d, (bx0, y + 34), desc, 13, SUB, R, tag=desc)
        y += 62
    y += 4

    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=PURPLE_BG)
    text(d, (M + 18, y + 12), "DisplayHDR True Black — OLED용", 19, PURPLE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "True Black 400·500·600·1000·1400은 8% 패치 밝기는 각각 400~1,400nit지만, "
         "전체 화면 밝기는 250·300·350·500·700nit이고 검정은 0.0005cd/㎡입니다. "
         "픽셀을 끌 수 있어 로컬디밍 요건이 없습니다.",
         17, (66, 44, 94), R - M - 36, 1.34)
    y += 164

    d.rounded_rectangle([M, y, R, y + 160], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "확인 방법", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "제품 페이지에 'HDR10'만 있으면 색 형식(HDR10)을 받는다는 뜻일 뿐 등급이 아닙니다. "
         "VESA는 'HDR-400' 같은 비공식 표기를 쓰는 제품은 인증 요건을 충족하지 않을 가능성이 크다고 안내합니다. "
         "공식 인증은 DisplayHDR 400처럼 표기하고, displayhdr.org의 인증 제품 목록에서 확인합니다.",
         17, (60, 62, 68), R - M - 36, 1.34)

    brand(d, H, "VESA DisplayHDR CTS 1.2 · displayhdr.org")
    out = os.path.join(IMG, "mon-fig-hdr.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 모니터 그림 4
def mon_ports():
    H = 1160
    img, d, y = canvas(
        H, "모니터 · 포트와 케이블",
        "해상도·주사율을 살리려면",
        "포트의 대역폭을 봅니다",
        "HDMI는 최대 대역폭, DisplayPort는 링크(최대)와 페이로드(실제 데이터)를 함께 적습니다.",
    )
    bx0, bx1 = M + 182, R - 104
    maxv = 96.0
    rows = [
        ("HDMI 1.4", 10.2, 10.2, "4K 30Hz", SUB),
        ("HDMI 2.0", 18.0, 18.0, "4K 60Hz", GREEN),
        ("HDMI 2.1", 48.0, 48.0, "4K 120Hz · 8K 60Hz", BLUE),
        ("HDMI 2.2", 96.0, 96.0, "4K 240Hz · 8K 60Hz 4:4:4", ACCENT),
        ("DP 1.2", 21.6, 17.28, "HBR2 · QHD 144Hz대", GREEN),
        ("DP 1.4", 32.4, 25.92, "HBR3 · 4K 60Hz 10bit", BLUE),
        ("DP 2.1 (UHBR10)", 40.0, 38.69, "4K 고주사율", BLUE),
        ("DP 2.1 (UHBR20)", 80.0, 77.37, "8K 60Hz 30bpp · 4K 240Hz대", ACCENT),
    ]
    for lab, link, pay, desc, col in rows:
        text(d, (M, y + 2), lab, 17, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * link / maxv)
        wp = int((bx1 - bx0) * pay / maxv)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 26], radius=8, fill=(226, 221, 211))
        d.rounded_rectangle([bx0, y, bx0 + wp, y + 26], radius=8, fill=col)
        text(d, (bx0 + w + 8, y + 1), f"{link:g}Gbps", 15, col, R, bold=True)
        text(d, (bx0, y + 30), desc + ("" if link == pay else f" · 페이로드 {pay:g}Gbps"), 13, SUB, R, tag=desc)
        y += 62
    y += 2

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "자주 걸리는 경계: 4K 60Hz 10bit 4:4:4", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "필요 대역폭이 약 20.0Gbps라 HDMI 2.0(18Gbps)의 4K 60Hz 8bit(16.0Gbps)까지는 되지만 10bit에서는 색이 4:2:2·4:2:0으로 내려갑니다. "
         "DP 1.4(25.92Gbps)나 HDMI 2.1(48Gbps)이 필요합니다. 4K 120Hz 10bit 4:4:4는 약 40.1Gbps입니다.",
         17, (110, 40, 30), R - M - 36, 1.34)
    y += 132

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "USB-C 한 케이블 — DP Alt Mode와 PD", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "노트북 USB-C가 DP Alt Mode를 지원하면 USB-C 한 케이블로 영상+음성+데이터+전원(최대 90W, 일부 65W)을 함께 보냅니다. "
         "PD는 대부분 15W지만, PD 4.0 케이블은 최대 100W까지 공급합니다. 케이블 포함 여부는 모델마다 다릅니다.",
         17, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "VESA · HDMI LA · LG 공식 문서")
    out = os.path.join(IMG, "mon-fig-ports.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 타이어 그림 1
def tire_tread():
    H = 1130
    img, d, y = canvas(
        H, "타이어 · 마모한계",
        "7.0mm 53m, 1.6mm 91m",
        "고속도로 빗길 제동거리",
        "TS한국교통안전공단 자동차검사 안내. ABS 장착 차량, 시속 100km 기준(노면 마찰에 따라 달라짐).",
    )
    bx0, bx1 = M + 110, R - 108
    maxv = 110.0
    rows = [
        ("7.0mm", 53, "신품 수준(신품 약 8.0mm)", GREEN),
        ("4.0mm", 60, "43% 마모", GREEN),
        ("2.8mm", 74, "한국타이어 교체 고려선", BLUE),
        ("1.6mm", 91, "법적 마모한계", ACCENT),
        ("1.0mm", 105, "한계 미만", ACCENT),
    ]
    for lab, m, desc, col in rows:
        text(d, (M, y + 3), lab, 20, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * m / maxv)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 30], radius=9, fill=col)
        text(d, (bx0 + w + 10, y + 2), f"{m}m", 18, col, R - 10, bold=True)
        text(d, (bx0, y + 36), desc, 13, SUB, R, tag=desc)
        y += 62
    y += 6

    # 80 / 60 km/h table
    d.rounded_rectangle([M, y, R, y + 192], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "속도별 제동거리 (m)", 19, INK, R - 30, bold=True)
    cols = [("타이어 홈", 0), ("100km/h", 130), ("80km/h", 260), ("60km/h", 390)]
    for name, dx in cols:
        text(d, (M + 20 + dx, y + 50), name, 16, SUB, M + 20 + dx + 120, bold=True)
    data = [("7.0mm", 53, 36, 22), ("4.0mm", 60, 41, 25), ("2.8mm", 74, 52, 28), ("1.6mm", 91, 68, 32), ("1.0mm", 105, 82, 36)]
    yy = y + 78
    for name, a, b, c in data:
        hot = name in ("1.6mm", "1.0mm")
        col = ACCENT if hot else INK
        text(d, (M + 20, yy), name, 16, col, bold=True)
        text(d, (M + 150, yy), str(a), 16, col)
        text(d, (M + 280, yy), str(b), 16, col)
        text(d, (M + 410, yy), str(c), 16, col)
        yy += 22
    y += 206

    d.rounded_rectangle([M, y, R, y + 128], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "1.6mm는 '아직 괜찮다'가 아닙니다", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "7.0mm와 1.6mm의 차이는 100km/h에서 38m(+72%), 80km/h에서 32m(+89%), 60km/h에서 10m(+45%)입니다. "
         "2.8mm에서 1.6mm로 닳는 것만으로도 100km/h 제동거리가 17m(23%) 늘어납니다.",
         17, (110, 40, 30), R - M - 36, 1.34)
    y += 142

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=BLUE_BG)
    para(d, (M + 18, y + 14),
         "한국타이어는 빗길 안전을 위해 홈 깊이 약 3mm에서 여유 있게 교체하기를 제안합니다. "
         "제동거리는 브레이크를 밟은 뒤의 거리라, 위험을 보고 밟기까지의 공주거리는 포함되지 않습니다.",
         17, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "TS한국교통안전공단 · 한국타이어")
    out = os.path.join(IMG, "tire-fig-tread.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 타이어 그림 2
def tire_sidewall():
    H = 1350
    img, d, y = canvas(
        H, "타이어 · 옆면 표시",
        "205/55R16 91V,",
        "DOT 끝 3525를 읽는 법",
        "규격은 폭·편평비·구조·휠 지름·하중지수·속도기호 순서입니다. DOT 끝 4자리는 생산 주차와 연도입니다.",
    )
    # 표시 예
    d.rounded_rectangle([M, y, R, y + 104], radius=14, fill=INK)
    text(d, (M + 26, y + 16), "205/55R16 91V", 44, PAPER, bold=True)
    text(d, (M + 30, y + 72), "승용차 타이어 옆면 표시", 16, (200, 196, 188))
    y += 118

    parts = [
        ("205", "단면 폭 205mm", "타이어 바깥쪽과 안쪽 벽 사이의 거리", BLUE),
        ("55", "편평비 55%", "측면 높이 = 205 × 0.55 = 112.75mm", BLUE),
        ("R", "래디얼 구조", "실내 구조가 래디얼(방사형)", GREEN),
        ("16", "휠 지름 16인치", "장착되는 림의 직경", GREEN),
        ("91", "하중지수 91", "타이어 1개 최대 615kg", ACCENT),
        ("V", "속도기호 V", "최대 시속 240km", ACCENT),
    ]
    for code, head, desc, col in parts:
        d.rounded_rectangle([M, y, R, y + 70], radius=10, fill=WHITE, outline=LINE)
        d.rectangle([M, y, M + 6, y + 70], fill=col)
        text(d, (M + 22, y + 20), code, 26, col, M + 110, bold=True)
        text(d, (M + 120, y + 10), head, 18, INK, bold=True)
        text(d, (M + 120, y + 38), desc, 15, SUB, R - 16)
        y += 78
    y += 8

    # Load / speed tables
    colw = (R - M - 16) // 2
    d.rounded_rectangle([M, y, M + colw, y + 216], radius=12, fill=BLUE_BG)
    text(d, (M + 16, y + 10), "하중지수 (kg)", 18, BLUE, bold=True)
    li = [("82", "475"), ("90", "600"), ("91", "615"), ("95", "690"), ("100", "800"), ("104", "900")]
    yy = y + 44
    for a, b in li:
        text(d, (M + 20, yy), a, 16, INK)
        text(d, (M + 90, yy), b + "kg", 16, INK)
        yy += 27
    d.rounded_rectangle([M + colw + 16, y, R, y + 216], radius=12, fill=GREEN_BG)
    text(d, (M + colw + 32, y + 10), "속도기호 (km/h)", 18, GREEN, bold=True)
    sp = [("S", "180"), ("T", "190"), ("H", "210"), ("V", "240"), ("W", "270"), ("Y", "300")]
    yy = y + 44
    for a, b in sp:
        text(d, (M + colw + 36, yy), a, 16, INK)
        text(d, (M + colw + 90, yy), b, 16, INK)
        yy += 27
    y += 232

    d.rounded_rectangle([M, y, R, y + 142], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "DOT 끝 네 자리 = 생산 주차 + 연도", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "예: DOT 6U17 T1VX 3525 → 앞 두 자리 35는 35번째 주, 뒤 두 자리 25는 2025년. "
         "NHTSA 예시 0308은 2008년 3주차입니다. 날짜 코드는 옆면 한쪽에만 있을 수 있어 반대편도 확인합니다.",
         17, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "미쉐린 · 한국타이어 · NHTSA 공식")
    out = os.path.join(IMG, "tire-fig-sidewall.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 타이어 그림 3
def tire_pressure():
    H = 1040
    img, d, y = canvas(
        H, "타이어 · 공기압",
        "기온 10℃ 떨어지면",
        "0.07~0.14bar 내려갑니다",
        "콘티넨탈 공식 안내. 주행 후 뜨거운 타이어가 아니라 '식은 상태'에서 점검합니다.",
    )
    bx0, bx1 = M + 120, R - 138
    maxv = 2.5
    rows = [
        ("20℃", 2.40, "기준", GREEN),
        ("10℃", 2.28, "-0.12bar", BLUE),
        ("0℃", 2.17, "-0.23bar", BLUE),
        ("-10℃", 2.05, "-0.35bar", ACCENT),
        ("-20℃", 1.93, "-0.47bar", ACCENT),
    ]
    for lab, bar, desc, col in rows:
        text(d, (M, y + 4), lab, 20, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * bar / maxv)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 30], radius=9, fill=col)
        text(d, (bx0 + w + 10, y + 2), f"{bar:.2f}bar", 17, col, R - 60, bold=True)
        text(d, (bx0 + w + 92, y + 4), desc, 14, SUB, R)
        y += 54
    para(d, (M, y + 2),
         "이상기체 법칙(P ∝ 절대온도)으로 20℃ 2.40bar를 환산한 계산 예시입니다. 실제 감소 폭은 온도·습도·공기 누설에 따라 다릅니다.",
         14, SUB, R - M, 1.3)
    y += 38

    d.rounded_rectangle([M, y, R, y + 132], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "적정 공기압은 어디에 적혀 있나", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "운전석 문 안쪽 스티커(또는 주유구·사용설명서)에 적힌 차량 제조사 권장값입니다. "
         "타이어 옆면의 MAX PRESS는 타이어 구조가 견디는 최대 공기압이지 내 차의 권장 공기압이 아닙니다.",
         17, (60, 62, 68), R - M - 36, 1.34)
    y += 146

    d.rounded_rectangle([M, y, R, y + 108], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "측정은 타이어가 식은 뒤에", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "한국타이어는 주행 후 최소 3시간 뒤, 미쉐린은 주행 2km 미만일 때 측정하라고 안내합니다. "
         "주행 직후에는 열로 압력이 올라가 있어, 그 값에 맞춰 공기를 빼면 부족 상태가 됩니다.",
         17, (52, 74, 104), R - M - 36, 1.34)
    y += 122

    d.rounded_rectangle([M, y, R, y + 132], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "점검 주기와 겨울철 주의", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "한국타이어·미쉐린은 월 1회(장착 타이어)를 권하고, 콘티넨탈은 겨울철 2주마다 확인하라고 안내합니다. "
         "눈길 미끄러짐을 줄이려고 공기압을 낮추는 것은 절대 하지 않습니다. TPMS 경고가 뜨면 수동으로도 확인합니다.",
         17, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "콘티넨탈 · 한국타이어 · 미쉐린 공식")
    out = os.path.join(IMG, "tire-fig-pressure.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 타이어 그림 4
def tire_winter():
    H = 900
    img, d, y = canvas(
        H, "타이어 · 겨울",
        "기온 7℃ 아래에서는",
        "컴파운드가 굳습니다",
        "한국타이어 실험: 눈길 40km/h 제동 시 겨울용 18.49m vs 사계절용 37.84m.",
    )
    bx0, bx1 = M + 150, R - 120
    maxv = 40.0
    for lab, m, col, desc in [
        ("겨울용 타이어", 18.49, GREEN, "눈길 40km/h · 18.49m"),
        ("사계절용 타이어", 37.84, ACCENT, "눈길 40km/h · 37.84m (2.05배)"),
    ]:
        text(d, (M, y + 4), lab, 19, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * m / maxv)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 32], radius=9, fill=col)
        text(d, (bx0 + w + 10, y + 3), f"{m}m", 18, col, R - 10, bold=True)
        y += 58
    y += 6

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "같은 실험의 다른 결과", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "빙판길 20km/h 제동에서는 겨울용이 사계절용보다 제동거리가 약 14% 짧았습니다. "
         "한국타이어는 영상 7도 이하에서 겨울용 타이어의 특수 컴파운드가 쉽게 경화되지 않는다고 설명합니다. "
         "미쉐린·콘티넨탈도 7℃를 겨울용으로 바꾸는 기준으로 제시합니다.",
         17, (60, 62, 68), R - M - 36, 1.34)
    y += 132

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "표시: M+S vs 3PMSF", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "M+S(또는 All Season)는 진흙·눈용 트레드 표시이고, 3PMSF는 산 모양 표시로 눈길 시험을 통과한 타이어입니다. "
         "미쉐린은 겨울에는 눈길 성능이 최적화된 겨울용 타이어를 앞뒤 네 바퀴 모두에 장착하라고 권합니다.",
         17, (52, 74, 104), R - M - 36, 1.34)
    y += 132

    d.rounded_rectangle([M, y, R, y + 132], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 12), "겨울철 관리 세 가지", 19, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "① 공기압은 제조사 권장값 그대로(월 1회, 겨울엔 2주마다). ② 위치 교환은 약 8,000~10,000km마다. "
         "③ 공기압이 계속 빠지거나 진동·쏠림이 있으면 밸브·펑크·얼라인먼트를 점검합니다.",
         17, (34, 78, 70), R - M - 36, 1.34)

    brand(d, H, "한국타이어 · 미쉐린 · 콘티넨탈 공식")
    out = os.path.join(IMG, "tire-fig-winter.png")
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
    text(d, (70, 148), l1, 74, PAPER, w - 90, bold=True)
    text(d, (70, 240), l2, 74, PAPER, w - 90, bold=True)
    text(d, (72, 352), note, 26, SUB, w - 90)

    cy = 452
    for c in chips:
        wd = tw(d, c, 26)
        d.rounded_rectangle([70, cy, 70 + wd + 44, cy + 58], radius=29, outline=(255, 255, 255, 55), width=2)
        d.text((92, cy + 13), c, font=f(26), fill=(228, 224, 216))
        cy += 74

    if kind == "monitor":
        bx, by = 1010, 150
        d.rounded_rectangle([bx, by, bx + 500, by + 470], radius=20, fill=(34, 38, 46), outline=(104, 110, 120), width=3)
        d.rounded_rectangle([bx + 40, by + 40, bx + 460, by + 330], radius=12, fill=(16, 18, 22), outline=(90, 96, 106), width=2)
        d.rectangle([bx + 40, by + 40, bx + 240, by + 180], fill=(40, 72, 112))
        d.rectangle([bx + 240, by + 40, bx + 460, by + 180], fill=(31, 95, 85))
        d.rectangle([bx + 40, by + 180, bx + 250, by + 330], fill=(88, 60, 122))
        d.text((bx + 60, by + 74), "IPS", font=f(38, True), fill=(255, 255, 255))
        d.text((bx + 268, by + 74), "VA", font=f(38, True), fill=(255, 255, 255))
        d.text((bx + 60, by + 224), "OLED", font=f(38, True), fill=(255, 255, 255))
        d.rectangle([bx + 250, by + 240, bx + 460, by + 330], fill=(196, 52, 38))
        d.text((bx + 268, by + 258), "HDR?", font=f(34, True), fill=(255, 255, 255))
        d.text((bx + 250, by + 350), "144Hz = 6.9ms", font=f(30, True), fill=(240, 150, 130), anchor="ma")
        d.line([(bx + 250, by + 390), (bx + 250, by + 450)], fill=(120, 126, 136), width=8)
        d.line([(bx + 160, by + 450), (bx + 340, by + 450)], fill=(120, 126, 136), width=8)
    elif kind == "tire":
        bx, by = 1010, 110
        d.rounded_rectangle([bx, by, bx + 470, by + 560], radius=36, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        cy = by + 210
        d.ellipse([bx + 60, cy - 175, bx + 410, cy + 175], fill=(16, 18, 22), outline=(120, 126, 136), width=10)
        d.ellipse([bx + 130, cy - 105, bx + 340, cy + 105], fill=(52, 56, 64), outline=(140, 146, 156), width=8)
        for i in range(12):
            import math
            a = math.radians(i * 30)
            x1 = bx + 235 + int(math.cos(a) * 177)
            y1 = cy + int(math.sin(a) * 177)
            x2 = bx + 235 + int(math.cos(a) * 205)
            y2 = cy + int(math.sin(a) * 205)
            d.line([(x1, y1), (x2, y2)], fill=(180, 186, 196), width=10)
        d.text((bx + 235, by + 412), "1.6mm = 법적 한계", font=f(30, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 235, by + 458), "DOT 3525 = 25년 35주", font=f(24), fill=(206, 200, 190), anchor="ma")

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

    mon_panels()
    mon_refresh()
    mon_hdr()
    mon_ports()

    tire_tread()
    tire_sidewall()
    tire_pressure()
    tire_winter()

    thumb("thumb-monitor-panel.png", "MONITOR · BUYING GUIDE", "1ms는 GtG일까,", "MPRT일까",
          ["IPS · VA · OLED · TN", "144Hz 프레임 6.9ms", "HDR10 ≠ DisplayHDR"], 
          "모니터 고르는 법 — IPS·VA·OLED 패널과 주사율·응답속도·HDR 읽기", accent=BLUE, kind="monitor")
    thumb("thumb-tire-replacement.png", "TIRE · WINTER CHECK", "1.6mm는 법적 한계,", "빙판은 3mm부터",
          ["100km/h 53m → 91m", "DOT 3525 = 25년 35주", "10℃에 0.07~0.14bar"],
          "타이어 교체 시기와 표시 읽기 — 마모한계 1.6mm·생산연도·공기압", accent=ACCENT, kind="tire")

    og_card("og-monitor-panel.png", "구매 가이드 · 모니터", "1ms는 GtG일까,", "MPRT일까",
            "제휴 링크 없는 정보성 가이드 · 2026-12-20 기준",
            ["IPS · VA · OLED", "144Hz = 6.9ms", "HDR은 DisplayHDR"], accent=BLUE)
    og_card("og-tire-replacement.png", "구매 가이드 · 타이어", "1.6mm는 법적 한계,", "빙판은 3mm부터",
            "제휴 링크 없는 정보성 가이드 · 2026-12-20 기준",
            ["7.0mm 53m → 1.6mm 91m", "DOT 3525", "10℃에 0.1bar"], accent=ACCENT)
