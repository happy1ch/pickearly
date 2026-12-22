#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-22)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 블루투스 코덱 — SBC·AAC·aptX·LDAC·LC3(LE Audio), 아이폰·안드로이드 설정
  ② TV 크기와 시청 거리 — 30°·40° 시야각, 4K 픽셀 한계, 거거익선, 시선 높이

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


def hbar(d, x0, x1, y, frac, col, h=28, bg=(226, 221, 211)):
    d.rounded_rectangle([x0, y, x1, y + h], radius=h // 2, fill=bg)
    xe = x0 + max(6, int((x1 - x0) * frac))
    d.rounded_rectangle([x0, y, xe, y + h], radius=h // 2, fill=col)
    return xe


# ============================================================ ① 블루투스 그림 1
def bt_bitrate():
    H = 1150
    img, d, y = canvas(
        H, "블루투스 · 코덱 비교",
        "SBC 328에서 LDAC 990까지,",
        "같은 블루투스도 3배 차이",
        "공식 자료의 최대 전송량(kbps). SBC는 A2DP 의무 코덱이고, 나머지는 폰과 이어폰이 둘 다 지원할 때만 쓰입니다.",
    )
    rows = [
        ("SBC", 345, "48kHz/16bit · 328~345 · A2DP 필수", BLUE),
        ("AAC", 256, "iPhone 기본 · iTunes Plus 256kbps AAC", GREEN),
        ("LC3 (LE Audio)", 320, "16~320(10ms) · 426.7(7.5ms) · 8~48kHz", GREEN),
        ("aptX", 384, "16bit · 352(44.1kHz) / 384(48kHz)", GOLD),
        ("aptX Adaptive", 420, "276~420 가변 · 저지연 약 80ms", GOLD),
        ("SSC (삼성)", 512, "88~512 가변 · SSC-UHQ 24bit/96kHz", PURPLE),
        ("aptX HD", 576, "24bit/48kHz · 529(44.1kHz)", GOLD),
        ("LDAC (소니)", 990, "96kHz/24bit · 330/660/990 · Best Effort", ACCENT),
        ("aptX Lossless", 1000, "~1Mbps · CD 16bit/44.1kHz 무손실", GOLD),
    ]
    x0, x1 = M + 162, R - 112
    maxv = 1050.0
    for lab, val, note, col in rows:
        text(d, (M, y + 2), lab, 18, INK, x0 - 8, bold=True)
        w = int((x1 - x0) * val / maxv)
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 30], radius=8, fill=col)
        text(d, (x0 + w + 8, y + 3), f"{val:,}", 17, col, R + 6, bold=True)
        text(d, (x0, y + 34), note, 13, SUB, R)
        y += 63
    y += 6

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "아이폰에는 LDAC·aptX가 없습니다", 18, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "애플은 에어팟이 Apple AAC 블루투스 코덱을 쓴다고 밝힙니다. LDAC 이어폰을 아이폰에 연결해도 AAC로 동작합니다. 안드로이드폰도 제조사·모델에 따라 지원 코덱이 다릅니다.",
         16, (110, 40, 30), R - M - 36, 1.36)
    y += 106

    d.rounded_rectangle([M, y, R, y + 72], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 13),
         "AAC는 규격이 비트레이트를 하나로 고정하지 않아 구현마다 다릅니다. 위 256은 애플이 쓰는 값입니다. SBC 최대는 스테레오 512kbps·모노 320kbps(A2DP).",
         16, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "Bluetooth SIG · Sony · Qualcomm · Apple")
    out = os.path.join(IMG, "bt-fig-bitrate.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 블루투스 그림 2
def bt_route():
    H = 980
    img, d, y = canvas(
        H, "블루투스 · 소리 경로",
        "코덱은 폰과 이어폰이",
        "둘 다 지원해야 켜집니다",
        "음원 → 인코딩(폰) → Bluetooth A2DP → 디코딩(이어폰) → 드라이버. A2DP가 의무로 정한 코덱은 SBC 하나뿐이고, 나머지는 선택 또는 제조사 전용입니다.",
    )
    boxes = [
        ("음원", "AAC 256kbps", "CD 1,411kbps", BLUE),
        ("폰 인코더", "코덱 선택", "SBC·AAC·aptX…", GREEN),
        ("Bluetooth", "A2DP", "SBC 의무", ACCENT),
        ("이어폰", "같은 코덱", "디코딩·복원", GREEN),
        ("드라이버", "소리", "앰프 → 유닛", BLUE),
    ]
    bw = 128
    gap = 16
    bx = M
    for i, (t1, t2, t3, col) in enumerate(boxes):
        d.rounded_rectangle([bx, y, bx + bw, y + 124], radius=12, fill=WHITE, outline=col, width=2)
        d.text((bx + bw // 2, y + 12), t1, font=f(15, True), fill=col, anchor="ma")
        d.text((bx + bw // 2, y + 44), t2, font=f(14, True), fill=INK, anchor="ma")
        d.text((bx + bw // 2, y + 74), t3, font=f(12), fill=SUB, anchor="ma")
        bx += bw
        if i < 4:
            d.text((bx + gap // 2, y + 48), "→", font=f(18, True), fill=SUB, anchor="mm")
            bx += gap
    y += 146

    rules = [
        ("① 폰이 지원하는 것", "안드로이드는 연결 뒤 개발자 옵션의 'Bluetooth 오디오 코덱' 목록에 보입니다. 아이폰은 코덱 메뉴가 없고 AAC·SBC만 씁니다.", BLUE_BG, BLUE),
        ("② 이어폰이 지원하는 것", "제품 페이지·상자·매뉴얼의 'Bluetooth codec' 항목입니다. SBC·AAC만 적혀 있으면 LDAC·aptX는 쓸 수 없습니다.", GREEN_BG, GREEN),
        ("③ 둘 다 있는 것 중 자동 협상", "폰이 우선순위대로 시도하고, 상대가 없으면 아래로 내려갑니다. 그래서 '폰은 되는데 이어폰이 안 됨'이 생깁니다.", PURPLE_BG, PURPLE),
    ]
    for head, body, bg, col in rules:
        d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=bg)
        text(d, (M + 18, y + 9), head, 17, col, R - 30, bold=True)
        para(d, (M + 18, y + 37), body, 15, (60, 62, 68), R - M - 36, 1.34)
        y += 98

    d.rounded_rectangle([M, y, R, y + 106], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "같은 이어폰도 폰이 바뀌면 코덱이 바뀝니다", 17, INK, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "iPhone + LDAC 이어폰 → AAC · Galaxy + Galaxy Buds → SSC/SSC-UHQ · 안드로이드 + LDAC 이어폰 → LDAC. 아이폰은 LDAC·aptX를 지원하지 않습니다.",
         15, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "Bluetooth SIG A2DP 1.4.1 · Apple · Samsung")
    out = os.path.join(IMG, "bt-fig-route.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 블루투스 그림 3
def bt_lossless():
    H = 990
    img, d, y = canvas(
        H, "블루투스 · 대역폭",
        "CD 1,411kbps, 96/24 4,608kbps",
        "블루투스는 약 1Mbps가 한계",
        "소니 LDAC 공식 안내: 블루투스 전송 한계는 약 1Mbps. 96kHz/24bit 원본 4.6Mbps를 보내려면 손실 압축이 필요합니다.",
    )
    rows = [
        ("96kHz/24bit 원본", 4608, "Hi-Res Audio · 4.6Mbps", ACCENT),
        ("CD 44.1kHz/16bit", 1411, "1,411kbps", BLUE),
        ("aptX Lossless", 1000, "~1Mbps · CD 16/44.1 무손실", GOLD),
        ("LDAC 990", 990, "96kHz/24bit · 3배 전송량", ACCENT),
        ("SBC High Quality", 345, "48kHz · 345kbps (44.1kHz는 328)", GREEN),
        ("AAC 256", 256, "애플 스트리밍·iTunes Plus", GREEN),
    ]
    x0, x1 = M + 190, R - 104
    maxv = 4800.0
    for lab, val, note, col in rows:
        text(d, (M, y + 2), lab, 17, INK, x0 - 8, bold=True)
        w = int((x1 - x0) * val / maxv)
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 30], radius=8, fill=col)
        text(d, (x0 + w + 8, y + 3), f"{val:,}", 17, col, R + 6, bold=True)
        text(d, (x0, y + 34), note, 13, SUB, R)
        y += 62
    y += 6

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "계산 — 4,608 ÷ 990 ≈ 4.65", 18, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "LDAC 최고 화질 990kbps로도 96/24 원본의 약 1/4.65만 보냅니다. 그래서 LDAC·aptX HD는 '하이레조를 손실 압축으로 보내는' 코덱이고, 무손실 그 자체는 아닙니다.",
         16, (110, 40, 30), R - M - 36, 1.36)
    y += 106

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "애플: Bluetooth connections aren't lossless", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "에어팟은 블루투스 연결로 무손실을 보낼 수 없습니다. AirPods Max(USB-C)는 USB-C 케이블로 유선 무손실이 되고, AirPods Pro 3·AirPods 4는 Apple Vision Pro와의 독점 무선 프로토콜에서만 무손실입니다(Apple Support).",
         15, (52, 74, 104), R - M - 36, 1.36)

    brand(d, H, "Sony LDAC · Apple Support · Qualcomm")
    out = os.path.join(IMG, "bt-fig-lossless.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 블루투스 그림 4
def bt_settings():
    H = 1180
    img, d, y = canvas(
        H, "블루투스 · 내 폰 설정",
        "아이폰은 코덱 선택이 없고,",
        "안드로이드는 개발자 옵션에서",
        "아이폰은 AAC·SBC만 쓰고 설정에서 바꿀 수 없습니다. 안드로이드는 이어폰을 연결한 상태에서 개발자 옵션의 'Bluetooth 오디오 코덱'으로 고릅니다.",
    )
    cw = (R - M - 16) // 2
    # iPhone card
    x = M
    d.rounded_rectangle([x, y, x + cw, y + 490], radius=16, fill=BLUE_BG)
    text(d, (x + 20, y + 14), "iPhone · iPad", 21, BLUE, x + cw - 12, bold=True)
    text(d, (x + 20, y + 44), "고를 수 없음 — AAC / SBC", 15, SUB, x + cw - 12)
    ips = [
        "설정 > Bluetooth에서 이어폰 연결",
        "별도의 코덱 메뉴가 없습니다",
        "애플: 에어팟은 AAC 블루투스 코덱",
        "LDAC·aptX 이어폰도 AAC로 연결",
        "무손실은 유선·USB-C (AirPods Max)",
    ]
    yy = y + 82
    for i, s in enumerate(ips):
        d.ellipse([x + 20, yy + 2, x + 42, yy + 24], fill=BLUE)
        d.text((x + 31, yy + 12), str(i + 1), font=f(13, True), fill=WHITE, anchor="mm")
        para(d, (x + 52, yy), s, 15, (36, 50, 74), cw - 68, 1.34)
        yy += 66
    # Android card
    x = M + cw + 16
    d.rounded_rectangle([x, y, x + cw, y + 490], radius=16, fill=GREEN_BG)
    text(d, (x + 20, y + 14), "Android", 21, GREEN, x + cw - 12, bold=True)
    text(d, (x + 20, y + 44), "연결한 뒤 코덱을 고릅니다", 15, SUB, x + cw - 12)
    ands = [
        "이어폰을 먼저 연결합니다",
        "설정 > Bluetooth > 기기 설정 > HD 오디오",
        "설정 > 휴대전화 정보 > 빌드 번호 7번 탭",
        "개발자 옵션 > Bluetooth 오디오 코덱",
        "LDAC는 '재생 품질'에서 330/660/990 고정",
        "Galaxy Buds는 SSC/UHQ (One UI 8.0 설정 또는 Galaxy Wearable)",
    ]
    yy = y + 82
    for i, s in enumerate(ands):
        d.ellipse([x + 20, yy + 2, x + 42, yy + 24], fill=GREEN)
        d.text((x + 31, yy + 12), str(i + 1), font=f(13, True), fill=WHITE, anchor="mm")
        para(d, (x + 52, yy), s, 15, (30, 68, 60), cw - 68, 1.34)
        yy += 68
    y += 508

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "목록에 없거나 회색이면 지원하지 않는 조합입니다", 17, INK, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "이어폰 전용 앱에서 HD 오디오·LDAC를 켜야 하는 모델도 있습니다(에디파이어 등). 코덱을 바꾼 뒤 연결이 끊기면 한 단계 낮은 코덱(예: LDAC 990 → 660 또는 적응형)으로 돌아가십시오.",
         15, (60, 62, 68), R - M - 36, 1.36)
    y += 110

    d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=PURPLE_BG)
    text(d, (M + 18, y + 10), "삼성 SSC — Galaxy끼리만", 17, PURPLE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "삼성 Scalable Codec은 88~512kbps로 비트레이트를 조절했고, 지금은 SSC-UHQ로 24bit/96kHz를 내보냅니다(One UI 6.1.1 이상 해당 기종). 다른 폰에 붙이면 AAC로 동작합니다.",
         15, (66, 44, 94), R - M - 36, 1.34)

    brand(d, H, "Apple Support · Android Developers · 삼성전자")
    out = os.path.join(IMG, "bt-fig-settings.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② TV 그림 1
def tv_angle():
    H = 1140
    img, d, y = canvas(
        H, "TV · 시청 거리 공식",
        "30°는 대각선×1.6,",
        "40°는 대각선×1.2",
        "화면이 시야에서 차지하는 가로 각도로 거리를 정합니다. 삼성·LG의 '대각선×1.2'는 40°, LG가 안내하는 SMPTE 30°는 55인치 2.3m입니다.",
    )
    # top-down angle diagram
    eye_x, eye_y = M + 26, y + 134
    scr_x = R - 26
    half = 130
    d.line([(scr_x, eye_y - half), (scr_x, eye_y + half)], fill=INK, width=5)
    d.line([(eye_x, eye_y), (scr_x, eye_y - half)], fill=ACCENT, width=3)
    d.line([(eye_x, eye_y), (scr_x, eye_y + half)], fill=ACCENT, width=3)
    d.ellipse([eye_x - 10, eye_y - 10, eye_x + 10, eye_y + 10], fill=BLUE)
    text(d, (eye_x, eye_y + 18), "눈", 15, BLUE, bold=True)
    text(d, (scr_x - 70, eye_y - half - 26), "화면 폭 W", 15, INK, bold=True)
    d.line([(scr_x, eye_y - half - 6), (scr_x, eye_y + half + 6)], fill=LINE, width=1)
    # labels on rays
    text(d, (eye_x + 62, eye_y - 44), "40°", 18, ACCENT, bold=True)
    text(d, (eye_x + 150, eye_y + 94), "거리 D", 16, SUB, bold=True)
    y += 306

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "거리 = 화면 폭 W ÷ (2 × tan(θ/2))", 18, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 42),
         "16:9 화면의 폭은 대각선×0.8716입니다. 40°: 0.8716 ÷ (2×tan20°) = 1.20×대각선. 30°: 0.8716 ÷ (2×tan15°) = 1.63×대각선. 그래서 '대각선×1.2'가 40°와 같습니다.",
         16, (52, 74, 104), R - M - 36, 1.36)
    y += 120

    cols = [("인치", M + 16), ("40° ×1.2 일반", M + 180), ("LG 40° 구간", M + 372), ("30° ×1.63", M + 560), ("40° 각도", M + 690)]
    for lab, x in cols:
        text(d, (x, y), lab, 14, SUB, x + 150, bold=True)
    y += 28
    rows = [
        ("55", "1.7m", "1.5~1.8m", "2.3m", "39.4°"),
        ("65", "2.0m", "1.8~2.1m", "2.7m", "40.3°"),
        ("75", "2.3m", "2.1~2.3m", "3.1m", "40.5°"),
        ("85", "2.6m", "2.3~2.6m", "3.5m", "40.9°"),
        ("98", "3.0m", "2.6~3.1m", "4.0m", "40.7°"),
    ]
    for i, (a, b, c, e, g) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y - 4, R, y + 34], radius=8, fill=GREY_BG)
        text(d, (M + 16, y + 3), a + "인치", 17, INK, M + 170, bold=True)
        text(d, (M + 180, y + 3), b, 17, BLUE, M + 360, bold=True)
        text(d, (M + 372, y + 4), c, 15, (60, 62, 68), M + 550)
        text(d, (M + 560, y + 3), e, 17, GREEN, M + 680, bold=True)
        text(d, (M + 690, y + 4), g, 15, SUB, R)
        y += 42
    y += 12

    d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=WARM_BG)
    para(d, (M + 18, y + 13),
         "삼성: 화면이 시야의 30~40°를 채울 때 편안합니다. 40°를 넘으면 고개를 돌려야 하고, 30° 아래면 몰입감이 떨어집니다. 40° 각도 열은 1.2× 거리에서 실제로 계산한 값입니다.",
         15, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "Samsung · LG · SMPTE (픽얼리 계산)")
    out = os.path.join(IMG, "tv-fig-angle.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② TV 그림 2
def tv_size():
    H = 1060
    img, d, y = canvas(
        H, "TV · 인치와 실제 크기",
        "55인치는 화면만 122×68cm,",
        "65인치는 144×81cm",
        "인치는 대각선입니다. 16:9 화면의 가로=대각선×0.8716, 세로=대각선×0.4903. 아래 화면 크기는 베젤을 뺀 계산값, 외형은 삼성 안내 값입니다.",
    )
    cols = [("인치", M + 14), ("화면(계산)", M + 104), ("외형 W×H (삼성)", M + 300), ("4K PPI", M + 530), ("8K PPI", M + 640)]
    for lab, x in cols:
        text(d, (x, y), lab, 14, SUB, x + 180, bold=True)
    y += 28
    rows = [
        ("43", "95.2 × 53.6cm", "96.5 × 56.0cm", "102.5", "204.9"),
        ("55", "121.8 × 68.5cm", "122.5 × 71.0cm", "80.1", "160.2"),
        ("65", "143.9 × 80.9cm", "144.0 × 83.1cm", "67.8", "135.6"),
        ("75", "166.0 × 93.4cm", "167.0 × 95.5cm", "58.7", "117.5"),
        ("85", "188.2 × 105.8cm", "188.5 × 108.0cm", "51.8", "103.7"),
        ("98", "217.0 × 122.0cm", "218.0 × 124.0cm", "45.0", "89.9"),
        ("100", "221.4 × 124.5cm", "223.0 × 127.5cm", "44.1", "88.1"),
    ]
    for i, (a, b, c, e, g) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y - 4, R, y + 34], radius=8, fill=GREY_BG)
        text(d, (M + 14, y + 3), a + "인치", 16, INK, M + 100, bold=True)
        text(d, (M + 104, y + 3), b, 15, BLUE, M + 296, bold=True)
        text(d, (M + 300, y + 3), c, 15, (60, 62, 68), M + 526)
        text(d, (M + 530, y + 3), e, 16, GREEN, M + 636, bold=True)
        text(d, (M + 640, y + 3), g, 15, SUB, R)
        y += 42
    y += 12

    d.rounded_rectangle([M, y, R, y + 100], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "설치 공간은 '화면'보다 '외형·다리'를 봅니다", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "98인치 외형 폭이 218cm, 100인치가 223cm입니다. TV장·벽의 좌우 여유와 스탠드 다리 폭, 소켓·벽걸이 위치까지 재야 합니다. 벽걸이 브래킷은 제품 스펙의 VESA 규격을 확인하십시오.",
         15, (110, 40, 30), R - M - 36, 1.36)
    y += 114

    d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "PPI = √(가로 픽셀² + 세로 픽셀²) ÷ 대각선 인치", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "4K는 3,840×2,160, 8K는 7,680×4,320입니다. 같은 55인치라도 8K PPI는 4K의 두 배(160.2)입니다. 패널·HDR·주사율 기준은 모니터 가이드와 HDMI 가이드에 정리했습니다.",
         15, (52, 74, 104), R - M - 36, 1.36)

    brand(d, H, "Samsung · 픽얼리 계산")
    out = os.path.join(IMG, "tv-fig-size.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② TV 그림 3
def tv_4k():
    H = 1080
    img, d, y = canvas(
        H, "TV · 4K와 픽셀 한계",
        "4K 55인치는 1.1m보다 가까우면",
        "픽셀이 보입니다 — 1분각 계산",
        "시력 20/20의 분해능은 1분각(1/60°). 픽셀 한 변이 1분각보다 커지는 거리가 '픽셀이 보이는' 한계이고, 4K는 약 1.6×화면 높이입니다.",
    )
    cols = [("인치", M + 12), ("4K 픽셀 한계", M + 96), ("8K 픽셀 한계", M + 232), ("삼성 4K 권장", M + 372), ("삼성 8K", M + 514), ("PPI(4K)", M + 622)]
    for lab, x in cols:
        text(d, (x, y), lab, 14, SUB, x + 150, bold=True)
    y += 28
    rows = [
        ("43", "0.85m", "0.42m", "1.1m", "—", "102.5"),
        ("55", "1.09m", "0.55m", "1.4m", "1.1m", "80.1"),
        ("65", "1.29m", "0.64m", "1.7m", "1.3m", "67.8"),
        ("75", "1.49m", "0.74m", "1.9m", "1.5m", "58.7"),
        ("85", "1.68m", "0.84m", "2.2m", "1.7m", "51.8"),
        ("98", "1.94m", "0.97m", "2.5m", "—", "45.0"),
        ("100", "1.98m", "0.99m", "2.5m", "—", "44.1"),
    ]
    for i, (a, b, c, e, g, h) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y - 4, R, y + 34], radius=8, fill=GREY_BG)
        text(d, (M + 12, y + 3), a + "인치", 16, INK, M + 92, bold=True)
        text(d, (M + 96, y + 3), b, 16, ACCENT, M + 228, bold=True)
        text(d, (M + 232, y + 3), c, 15, (60, 62, 68), M + 368)
        text(d, (M + 372, y + 3), e, 15, BLUE, M + 510, bold=True)
        text(d, (M + 514, y + 3), g, 15, BLUE, M + 618)
        text(d, (M + 622, y + 3), h, 15, SUB, R)
        y += 42
    y += 12

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "65인치 4K는 이렇게 계산합니다", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "화면 폭 1,439mm ÷ 3,840 = 픽셀 한 변 0.375mm. 1분각에서 그 크기가 보이는 거리 = 0.375 × 3,437.75 = 1,289mm ≈ 1.3m. 1분각은 tan(1/60°) ≈ 0.000291라서, 거리 = 크기 × 3,437.75입니다(픽얼리 계산).",
         15, (34, 78, 70), R - M - 36, 1.36)
    y += 132

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "삼성 '4K 권장 거리'는 픽셀 한계보다 멉니다", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "65인치 4K의 픽셀 한계는 1.3m인데 삼성 4K 권장 거리는 1.7m입니다. 삼성은 FHD는 대각선×1.6, 4K는 ×1.2로 안내하며, 8K 표(55인치 1.1m·65인치 1.3m)는 위 4K 픽셀 한계와 거의 같습니다. 시력이 1.0보다 나쁘면 픽셀은 더 멀리서도 보이므로, 권장 거리는 '편한 자리'의 기준으로 보십시오.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 118

    d.rounded_rectangle([M, y, R, y + 72], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 13),
         "시력 20/20의 이론적 분해능은 1분각이고(AAO EyeWiki), 20/20 이하이거나 안경을 쓰면 더 멀리서 픽셀이 보입니다. 8K는 4K 픽셀 한계의 절반 거리입니다.",
         15, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "AAO EyeWiki · Samsung · 픽얼리 계산")
    out = os.path.join(IMG, "tv-fig-4k.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② TV 그림 4
def tv_room():
    H = 1080
    img, d, y = canvas(
        H, "TV · 거실 배치",
        "2m면 65인치, 3m면 98인치,",
        "시선은 화면 중앙~위 1/3",
        "40° 기준 거리별 최대 크기(픽얼리 계산: 거리 ÷ 1.2). 눈높이는 화면 중앙과 위쪽 1/3 사이, THX는 화면 중심에서 위아래 15° 이내를 권합니다.",
    )
    cols = [("시청 거리", M + 16), ("40° 최대 (삼성·LG·THX)", M + 170), ("30° (SMPTE 혼합 시청)", M + 470)]
    for lab, x in cols:
        text(d, (x, y), lab, 14, SUB, x + 280, bold=True)
    y += 28
    rows = [
        ("1.5m", "49인치", "36인치"),
        ("2.0m", "65인치", "48인치"),
        ("2.5m", "82인치", "60인치"),
        ("3.0m", "98인치", "72인치"),
        ("3.5m", "115인치", "85인치"),
        ("4.0m", "131인치", "97인치"),
    ]
    for i, (a, b, c) in enumerate(rows):
        if i % 2 == 0:
            d.rounded_rectangle([M, y - 4, R, y + 34], radius=8, fill=GREY_BG)
        text(d, (M + 16, y + 3), a, 17, INK, M + 160, bold=True)
        text(d, (M + 170, y + 3), b, 17, BLUE, M + 460, bold=True)
        text(d, (M + 470, y + 3), c, 17, GREEN, R, bold=True)
        y += 42
    y += 14

    # eye level diagram
    cy = y + 96
    d.rounded_rectangle([M + 20, cy - 80, M + 320, cy + 80], radius=10, fill=WHITE, outline=INK, width=3)
    d.line([(M + 10, cy - 30), (M + 20, cy - 30)], fill=SUB, width=1)
    d.line([(M + 10, cy + 26), (M + 20, cy + 26)], fill=SUB, width=1)
    d.line([(M + 10, cy - 30), (M + 10, cy + 26)], fill=GREEN, width=4)
    text(d, (M + 340, cy - 78), "눈높이 — 화면 중앙에서 위쪽 1/3 사이", 17, INK, R, bold=True)
    para(d, (M + 340, cy - 46),
         "Samsung: 눈높이가 화면 중앙과 위쪽 1/3 사이에 오도록 설치합니다. THX: 시선이 화면 중심과 맞고, 위아래 15°를 넘지 않도록 합니다. 위로 올려다보는 설치일수록 목과 화질에 불리합니다.",
         15, (60, 62, 68), R - M - 360, 1.36)
    y += 206

    d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "벽걸이·스탠드·프로젝터", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "벽걸이는 화면이 벽 쪽으로 들어가 눈과의 거리가 더 멀어집니다(LG). 실측 거리로 다시 계산하십시오. 프로젝터는 투사비 1.2:1이면 100인치 화면 폭 221cm × 1.2 = 2.65m, 80인치는 2.12m입니다.",
         15, (110, 40, 30), R - M - 36, 1.36)
    y += 98

    d.rounded_rectangle([M, y, R, y + 72], radius=12, fill=BLUE_BG)
    para(d, (M + 18, y + 13),
         "TV장은 화면 폭이 아니라 외형과 다리 폭을 재고, 스피커·콘센트·통로를 뺀 자리를 확인합니다. 40°는 영화 기준, 뉴스·스포츠를 오래 보면 30° 구간이 편할 수 있습니다.",
         15, (52, 74, 104), R - M - 36, 1.36)

    brand(d, H, "Samsung Canada · THX · LG · 픽얼리 계산")
    out = os.path.join(IMG, "tv-fig-room.png")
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

    if kind == "codec":
        bx, by = 1010, 140
        d.rounded_rectangle([bx, by, bx + 500, by + 540], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        bars = [("SBC", 328, GREEN), ("AAC", 256, GREEN), ("aptX", 384, GOLD), ("aptX HD", 576, GOLD), ("LDAC", 990, ACCENT)]
        yy = by + 44
        for lab, v, col in bars:
            text(d, (bx + 32, yy), lab, 22, (226, 222, 214), bx + 150, bold=True)
            bw = int(280 * v / 1000.0)
            d.rounded_rectangle([bx + 160, yy + 4, bx + 160 + bw, yy + 30], radius=8, fill=col)
            text(d, (bx + 160 + bw + 8, yy + 3), str(v), 18, col, bx + 492, bold=True)
            yy += 62
        d.text((bx + 250, by + 420), "990 kbps = SBC의 3배", font=f(28, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 250, by + 464), "Bluetooth Classic 상한 ≈ 1Mbps", font=f(21), fill=(206, 200, 190), anchor="ma")
    elif kind == "tv":
        bx, by = 1010, 170
        d.rounded_rectangle([bx, by, bx + 500, by + 300], radius=16, fill=(24, 27, 32), outline=(150, 156, 166), width=6)
        d.line([(bx + 20, by + 150), (bx + 480, by + 150)], fill=(255, 255, 255, 28), width=2)
        d.line([(bx + 250, by + 20), (bx + 250, by + 280)], fill=(255, 255, 255, 28), width=2)
        d.text((bx + 250, by + 340), "55\" 1.7m · 65\" 2.0m", font=f(34, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 250, by + 392), "40° = 대각선 × 1.2", font=f(24), fill=(206, 200, 190), anchor="ma")
        d.text((bx + 250, by + 430), "30° = 대각선 × 1.63", font=f(24), fill=(206, 200, 190), anchor="ma")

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

    bt_bitrate()
    bt_route()
    bt_lossless()
    bt_settings()

    tv_angle()
    tv_size()
    tv_4k()
    tv_room()

    thumb("thumb-bt-codec.png", "AUDIO · CODEC GUIDE", "아이폰엔 LDAC이 없고,", "안드로이드는 990kbps",
          ["SBC 328 · AAC 256 · aptX 384", "LDAC 990 · LC3 320 · SSC 512", "코덱은 폰과 이어폰 둘 다"],
          "블루투스 코덱 — SBC·AAC·aptX·LDAC와 LE Audio 차이", accent=GREEN, kind="codec")
    thumb("thumb-tv-distance.png", "TV · VIEWING DISTANCE GUIDE", "55인치 1.7m,", "65인치 2.0m — 거거익선?",
          ["40° = 대각선×1.2 · 30° = 대각선×1.63", "4K 65인치 1.3m부터 픽셀 보임", "시선은 화면 중앙~위 1/3"],
          "TV 크기와 시청 거리 — 4K·거거익선·30°와 40° 기준", accent=BLUE, kind="tv")

    og_card("og-bt-codec.png", "구매 가이드 · 오디오", "아이폰엔 LDAC이 없고,", "안드로이드는 990kbps",
            "제휴 링크 없는 정보성 가이드 · 2026-12-22 기준",
            ["SBC 328 · AAC 256", "LDAC 990 · LC3 320", "aptX HD 576"], accent=GREEN)
    og_card("og-tv-distance.png", "구매 가이드 · TV", "55인치 1.7m,", "65인치 2.0m — 거거익선?",
            "제휴 링크 없는 정보성 가이드 · 2026-12-22 기준",
            ["40° ×1.2 · 30° ×1.63", "4K 65인치 1.3m", "화면 중앙~위 1/3"], accent=BLUE)
