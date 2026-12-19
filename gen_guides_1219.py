#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-19)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 스마트홈 허브와 Zigbee·Thread·Matter (센서가 허브를 요구하는 이유)
  ② 블랙박스·홈캠 microSD 고르는 법 (속도 등급·내구성·용량 계산)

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


# ============================================================ ① 그림 1
def hub_layers():
    H = 930
    img, d, y = canvas(
        H, "스마트홈 · 세 이름",
        "Matter는 앱 언어,",
        "Zigbee·Thread는 무선입니다",
        "같은 '허브'라는 말로 묶이지만, 세 이름은 서로 다른 층에 있습니다.",
    )
    # Matter box
    d.rounded_rectangle([M, y, R, y + 118], radius=14, fill=WARM_BG)
    text(d, (M + 22, y + 16), "Matter — 응용 계층 (앱과 기기의 대화 규칙)", 25, ACCENT, R - 30, bold=True)
    para(d, (M + 22, y + 58),
         "Wi-Fi · 이더넷 · Thread 위에서 돕니다. 무선 규격이 아니므로, 어떤 무선 위에 올라가는지가 따로 정해집니다.",
         18, (110, 40, 30), R - M - 44, 1.34)
    y += 118 + 18

    # arrows down
    cx = [M + 110, M + 370, M + 630]
    for x in cx:
        d.line([(x, y - 16), (x, y + 6)], fill=SUB, width=3)
        d.polygon([(x - 7, y + 4), (x + 7, y + 4), (x, y + 16)], fill=SUB)
    y += 18

    # transport boxes
    bw = (R - M - 24) // 3
    boxes = [
        ("Wi-Fi", "공유기에 직접", GREEN_BG, GREEN),
        ("이더넷", "유선 LAN", GREY_BG, INK),
        ("Thread", "IEEE 802.15.4\n2.4GHz · 250kbps", BLUE_BG, BLUE),
    ]
    for i, (name, desc, bg, col) in enumerate(boxes):
        x = M + i * (bw + 12)
        d.rounded_rectangle([x, y, x + bw, y + 128], radius=12, fill=bg)
        text(d, (x + 18, y + 14), name, 26, col, x + bw - 16, bold=True)
        yy = y + 56
        for line in desc.split("\n"):
            text(d, (x + 18, yy), line, 16, (70, 72, 78), x + bw - 16, tag=line)
            yy += 26
    y += 128 + 26

    # Zigbee box, different stack
    d.rounded_rectangle([M, y, R, y + 152], radius=14, fill=GREEN_BG)
    text(d, (M + 22, y + 16), "Zigbee — 별도의 무선 네트워크", 25, GREEN, R - 30, bold=True)
    para(d, (M + 22, y + 58),
         "IEEE 802.15.4 · 2.4GHz · 250kbps · 16채널. 코디네이터(허브) 1대가 네트워크를 만들고, 상시 전원 라우터가 범위를 넓힙니다. "
         "Matter와 다른 규격이라, 브리지를 거쳐야 Matter 앱에 나타납니다.",
         18, (34, 78, 70), R - M - 44, 1.36)
    y += 152 + 18

    d.rounded_rectangle([M, y, R, y + 78], radius=12, fill=GREY_BG)
    para(d, (M + 20, y + 14),
         "정리: Zigbee·Thread = 무선(라디오) / Matter = 그 위의 언어. 그래서 'Matter 지원'만 보고 허브가 필요 없다고 판단하면 안 됩니다.",
         17, (60, 62, 68), R - M - 40, 1.34)

    brand(d, H, "CSA · Thread Group · Matter 규격")
    out = os.path.join(IMG, "hub-fig-layers.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 그림 2
def hub_mesh():
    H = 1120
    img, d, y = canvas(
        H, "스마트홈 · Zigbee 망",
        "코디네이터 1대에서 시작해",
        "라우터가 범위를 넓힙니다",
        "배터리 센서는 중계하지 않습니다. 상시 전원 플러그·전구가 라우터가 됩니다.",
    )

    # coordinator
    cx0, cy0, cx1, cy1 = M, y + 70, M + 150, y + 166
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=14, fill=GREEN)
    d.text(((cx0 + cx1) // 2, cy0 + 24), "코디네이터", font=f(19, True), fill=WHITE, anchor="ma")
    d.text(((cx0 + cx1) // 2, cy0 + 56), "허브 1대", font=f(16, True), fill=(200, 235, 225), anchor="ma")

    # routers
    r1 = [M + 250, y + 10, M + 420, y + 86]
    r2 = [M + 250, y + 156, M + 420, y + 232]
    for box, lab in ((r1, "라우터 ①"), (r2, "라우터 ②")):
        d.rounded_rectangle(box, radius=12, fill=WHITE, outline=GREEN, width=2)
        d.text((box[0] + 85, box[1] + 13), lab, font=f(18, True), fill=GREEN, anchor="ma")
        d.text((box[0] + 85, box[1] + 44), "상시전원 플러그·전구", font=f(14), fill=SUB, anchor="ma")

    # end devices
    sensors = [
        (M + 560, y + 48, "배터리 센서 ①"),
        (M + 690, y + 48, "배터리 센서 ②"),
        (M + 560, y + 196, "배터리 센서 ③"),
        (M + 690, y + 196, "배터리 센서 ④"),
    ]

    def line(a, b, col=SUB, w=3, dash=False):
        if dash:
            # simple dashed line
            x0, y0 = a
            x1, y1 = b
            n = 9
            for i in range(n):
                if i % 2 == 0:
                    t0, t1 = i / n, (i + 0.55) / n
                    d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0),
                            (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)], fill=col, width=w)
        else:
            d.line([a, b], fill=col, width=w)

    cc = (cx1, (cy0 + cy1) // 2)
    line(cc, (r1[0], (r1[1] + r1[3]) // 2))
    line(cc, (r2[0], (r2[1] + r2[3]) // 2))
    # router-to-router mesh
    line(((r1[0] + r1[2]) // 2, r1[3]), ((r2[0] + r2[2]) // 2, r2[1]), col=GREEN, w=2, dash=True)

    for sx, sy, lab in sensors:
        # connect to nearest router
        target = r1 if sy < y + 120 else r2
        line(((target[0] + target[2]) // 2, (target[1] + target[3]) // 2), (sx, sy), col=LINE, w=2)
    for sx, sy, lab in sensors:
        d.ellipse([sx - 26, sy - 26, sx + 26, sy + 26], fill=BLUE_BG, outline=BLUE, width=2)
        d.text((sx, sy - 10), "센서", font=f(15, True), fill=BLUE, anchor="ma")

    y_after = y + 232 + 30
    # legend
    rows = [
        ("코디네이터", "허브. 네트워크를 만들고 채널을 정합니다. 네트워크당 1대.", GREEN),
        ("라우터", "상시 전원 플러그·전구. 메시지를 중계해 범위를 넓힙니다.", GREEN),
        ("엔드 디바이스", "배터리 센서·리모컨. 부모와만 통신하고 중계하지 않습니다.", BLUE),
    ]
    for name, desc, col in rows:
        d.rounded_rectangle([M, y_after, R, y_after + 62], radius=10, fill=WHITE, outline=LINE)
        d.rectangle([M, y_after, M + 6, y_after + 62], fill=col)
        text(d, (M + 20, y_after + 8), name, 19, col, M + 180, bold=True)
        para(d, (M + 190, y_after + 10), desc, 16, (60, 62, 68), R - M - 210, 1.3)
        y_after += 70

    y_after += 8
    d.rounded_rectangle([M, y_after, R, y_after + 128], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y_after + 12), "Home Assistant 안내", 19, GREEN, R - 30, bold=True)
    para(d, (M + 18, y_after + 46),
         "Zigpy는 코디네이터에 직접 붙는 자식을 32개로 제한하지만, 라우터를 거치면 전체 수백 개 Zigbee 기기를 연결할 수 있습니다. "
         "배터리 센서가 멀면 사이에 상시 전원 라우터를 두십시오.",
         17, (34, 78, 70), R - M - 36, 1.34)
    y_after += 142

    d.rounded_rectangle([M, y_after, R, y_after + 96], radius=12, fill=BLUE_BG)
    para(d, (M + 18, y_after + 14),
         "Thread도 같은 IEEE 802.15.4 2.4GHz 무선입니다. 다만 Thread는 '보더 라우터'가 Wi-Fi·이더넷과 다리를 놓습니다. "
         "보더 라우터는 제품 이름이 아니라 스피커·TV·허브에 들어 있는 역할입니다.",
         17, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "CSA · Home Assistant · Thread Group")
    out = os.path.join(IMG, "hub-fig-mesh.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 그림 3
def hub_channels():
    H = 930
    img, d, y = canvas(
        H, "스마트홈 · Zigbee 채널",
        "Zigbee 11~26과 Wi-Fi 1·6·11,",
        "겹치지 않는 자리는 15·20·25",
        "Zigbee는 2MHz 폭·5MHz 간격, Wi-Fi는 20MHz 폭. Zigbee 중심 = 2405 + 5×(채널−11) MHz.",
    )
    f0, f1 = 2400.0, 2485.0

    def fx(freq):
        return M + (freq - f0) / (f1 - f0) * (R - M)

    band_y = y + 6
    band_h = 58
    wifi = [("Wi-Fi 1", 2412, 2401, 2423, "겹침 11~14"), ("Wi-Fi 6", 2437, 2426, 2448, "겹침 16~19"),
            ("Wi-Fi 11", 2462, 2451, 2473, "겹침 21~24")]
    for name, c, lo, hi, ov in wifi:
        x0, x1 = fx(lo), fx(hi)
        d.rounded_rectangle([x0, band_y, x1, band_y + band_h], radius=10, fill=BLUE_BG, outline=BLUE, width=2)
        d.text(((x0 + x1) / 2, band_y + 8), name, font=f(18, True), fill=BLUE, anchor="ma")
        d.text(((x0 + x1) / 2, band_y + 32), f"{c}MHz", font=f(14), fill=BLUE, anchor="ma")
        d.text(((x0 + x1) / 2, band_y + band_h + 10), ov, font=f(15, True), fill=ACCENT, anchor="ma")

    axis_y = band_y + band_h + 62
    d.line([(fx(f0 + 2), axis_y), (fx(f1 - 2), axis_y)], fill=LINE, width=2)
    for ch in range(11, 27):
        c = 2405 + 5 * (ch - 11)
        x = fx(c)
        hot = ch in (15, 20, 25)
        col = GREEN if hot else (130, 128, 122)
        r = 11 if hot else 7
        d.ellipse([x - r, axis_y - r, x + r, axis_y + r], fill=col)
        d.text((x, axis_y + 18), str(ch), font=f(15, hot), fill=GREEN if hot else SUB, anchor="ma")
        if hot:
            d.text((x, axis_y - 38), f"{c}", font=f(13, True), fill=GREEN, anchor="ma")

    y2 = axis_y + 64
    d.rounded_rectangle([M, y2, R, y2 + 100], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y2 + 12), "Home Assistant · Signify 권장", 19, GREEN, R - 30, bold=True)
    para(d, (M + 18, y2 + 46),
         "Zigbee 채널은 15·20·25만 쓰는 것이 일반 권장. 일부 기기는 다른 채널을 지원하지 않습니다. "
         "게이트웨이는 트래픽 높은 2.4GHz Wi-Fi AP에서 최소 3m 떨어뜨리십시오.",
         17, (34, 78, 70), R - M - 36, 1.34)
    y2 += 116

    d.rounded_rectangle([M, y2, R, y2 + 126], radius=12, fill=WARM_BG)
    text(d, (M + 18, y2 + 12), "왜 겹치면 안 되나", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y2 + 46),
         "Silicon Labs 시험에서 Wi-Fi와 Zigbee가 같은 채널이면 Wi-Fi가 켜져 있을 때 802.15.4 메시지 대부분이 막혔습니다. "
         "이웃 채널도 멀리 떨어진 채널보다 최대 20dB 더 나빴습니다. Wi-Fi 40MHz는 사이 틈까지 덮습니다.",
         17, (110, 40, 30), R - M - 36, 1.34)
    y2 += 140

    d.rounded_rectangle([M, y2, R, y2 + 92], radius=12, fill=GREY_BG)
    para(d, (M + 18, y2 + 14),
         "실전: 2.4GHz Wi-Fi를 1·6·11 중 가장 한산한 번호에 20MHz 폭으로 고정하고, Zigbee는 그 틈(15·20·25)에 둡니다. "
         "5GHz 채널·DFS·공유기 자리는 별도 가이드에 정리했습니다.",
         17, (60, 62, 68), R - M - 36, 1.34)

    brand(d, H, "Home Assistant · Signify · Silicon Labs")
    out = os.path.join(IMG, "hub-fig-channels.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 그림 4
def hub_platforms():
    H = 1150
    img, d, y = canvas(
        H, "스마트홈 · 플랫폼",
        "플랫폼마다 필요한 허브가",
        "다릅니다",
        "Matter 컨트롤러, Thread 보더 라우터, Zigbee 허브를 각각 확인하십시오.",
    )
    cards = [
        ("스마트싱스", GREEN, GREEN_BG,
         "스테이션·허브 V3·허브 내장 TV: Zigbee + Thread + Matter를 한 기기에서.",
         "스테이션·최신 허브·일부 TV·Family Hub에 Thread 보더 라우터 내장. 국내 ThingsOne 허브."),
        ("애플 홈", BLUE, BLUE_BG,
         "홈 허브(HomePod·Apple TV)가 자동화·원격 제어에 필요. iOS 18 아이폰은 제한적 로컬 사용.",
         "Thread: HomePod mini·HomePod 2·Apple TV 4K 2세대·3세대 Wi-Fi+이더넷. Wi-Fi 전용 3세대는 목록에 없음."),
        ("구글 홈", ACCENT, WARM_BG,
         "Matter 지원 허브가 먼저 있어야 기기를 추가하고 로컬 제어할 수 있습니다.",
         "Thread: Nest Hub 2세대·Nest Hub Max·Nest Wifi Pro·Google TV Streamer 4K. 공유기 IPv6 필수."),
        ("홈어시스턴트", INK, GREY_BG,
         "ZHA가 USB Zigbee 코디네이터(권장 Connect ZBT-2)로 자체 Zigbee 네트워크를 만듭니다.",
         "Thread·Matter는 별도 통합으로 구성. 허브를 사는 대신 안테나·코디네이터를 직접 관리합니다."),
    ]
    for name, col, bg, l1, l2 in cards:
        bh = 148
        d.rounded_rectangle([M, y, R, y + bh], radius=14, fill=WHITE, outline=LINE)
        d.rectangle([M, y, M + 6, y + bh], fill=col)
        text(d, (M + 24, y + 14), name, 24, col, R - 40, bold=True)
        para(d, (M + 24, y + 54), l1, 17, (50, 52, 58), R - M - 44, 1.34)
        yy = para(d, (M + 24, y + 96), l2, 15, (96, 98, 104), R - M - 44, 1.32)
        y += bh + 12

    d.rounded_rectangle([M, y + 4, R, y + 4 + 96], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 16), "Zigbee 센서는 저절로 Matter가 되지 않습니다", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 50),
         "휴 브리지처럼 Matter 브리지를 제공하는 허브에 물려야 Matter 앱에 나타납니다. "
         "모든 Zigbee 허브가 브리지를 제공하는 것은 아닙니다.",
         17, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "SmartThings · Apple · Google · HA 공식")
    out = os.path.join(IMG, "hub-fig-platforms.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 1
def sd_classes():
    H = 1010
    img, d, y = canvas(
        H, "microSD · 속도 등급",
        "속도 표시는 '최대'가 아니라",
        "'최소 지속 쓰기'입니다",
        "SD Association: Class 10·U1·V10 = 10MB/s · U3·V30 = 30MB/s · V60 = 60 · V90 = 90",
    )
    bx0, bx1 = M + 118, R - 20
    maxv = 92.0
    rows = [
        ("10 MB/s", 10, "Class 10 · U1 · V10", "HD ~ Full HD", GREEN),
        ("30 MB/s", 30, "U3 · V30", "Full HD ~ 4K · 블랙박스 기준선", GREEN),
        ("60 MB/s", 60, "V60", "4K~8K · UHS-II/III 호스트", BLUE),
        ("90 MB/s", 90, "V90", "8K · UHS-II/III 호스트", BLUE),
    ]
    for lab, val, name, use, col in rows:
        text(d, (M, y + 4), lab, 21, INK, bx0 - 10, bold=True)
        text(d, (bx0, y + 4), f"{name} — {use}", 17, col, R, tag=name)
        w = int((bx1 - bx0) * val / maxv)
        d.rounded_rectangle([bx0, y + 32, bx0 + w, y + 62], radius=10, fill=col)
        y += 68

    y += 4
    d.rounded_rectangle([M, y, R, y + 126], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "포장의 '최대 읽기 100MB/s'는 녹화 성능이 아닙니다", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 50),
         "블랙박스가 필요한 것은 쓰기입니다. 최소 지속 쓰기 등급(U/V)이 보장하는 하한선을 보십시오. "
         "A1·A2는 앱 실행용 랜덤 성능(IOPS)이라 영상 녹화와 상관이 적습니다.",
         17, (60, 62, 68), R - M - 36, 1.34)
    y += 142

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "용량과 파일시스템", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "SDHC: 2GB 초과~32GB · FAT32 / SDXC: 32GB 초과~2TB · exFAT. 64GB 이상 카드는 SDXC 지원 기기에서 쓰십시오.",
         17, (52, 74, 104), R - M - 36, 1.34)
    y += 110

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=WARM_BG)
    para(d, (M + 18, y + 14),
         "SD Association은 호스트가 요구하는 등급과 카드 등급이 다르면 숫자가 같아도 성능이 보장되지 않는다고 안내합니다. "
         "기기 설명서에 적힌 계열의 등급을 고르십시오.",
         17, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "SD Association 공식 문서")
    out = os.path.join(IMG, "sd-fig-classes.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 2
def sd_bitrate():
    H = 1000
    img, d, y = canvas(
        H, "microSD · 용량 계산",
        "비트레이트가 용량을 정합니다",
        "1Mbps = 시간당 0.45GB",
        "총 비트레이트 = 전방 + 후방. 70Mbps면 초당 8.75MB, 시간당 31.5GB입니다.",
    )
    bx0, bx1 = M + 112, R - 132
    maxv = 32.0
    rows = [
        ("14 Mbps", 14, "FHD 2채널 Normal (8+6)", 6.3, GREEN),
        ("24 Mbps", 24, "4K Normal 수준", 10.8, GREEN),
        ("35 Mbps", 35, "4K Highest 2채널 (25+10)", 15.75, BLUE),
        ("50 Mbps", 50, "4K Extreme H.264 (40+10)", 22.5, BLUE),
        ("70 Mbps", 70, "4K Extreme H.265 (60+10)", 31.5, ACCENT),
    ]
    for lab, mbps, desc, gbh, col in rows:
        text(d, (M, y + 4), lab, 20, INK, bx0 - 8, bold=True)
        text(d, (bx0, y + 4), desc, 15, SUB, bx1 - 70, tag=desc)
        w = int((bx1 - bx0) * gbh / maxv)
        d.rounded_rectangle([bx0, y + 32, bx0 + w, y + 62], radius=10, fill=col)
        text(d, (bx0 + w + 10, y + 34), f"{gbh} GB/h", 18, col, R, bold=True)
        y += 68

    y += 6
    d.rounded_rectangle([M, y, R, y + 146], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "128GB 공식 녹화 시간 (BlackVue DR970X-2CH Plus)", 19, INK, R - 30, bold=True)
    items = [
        "70Mbps (60+10) — 3시간 49분 · 이론 4.1시간의 94%",
        "35Mbps (25+10) — 7시간 23분 · 이론 8.1시간의 91%",
        "14Mbps (8+6) — 16시간 41분 · 이론 20.3시간의 82%",
    ]
    yy = y + 48
    for i, s in enumerate(items):
        badge(d, (M + 18, yy - 2), i + 1, BLUE if i < 2 else GREEN)
        text(d, (M + 64, yy), s, 17, (60, 62, 68), R - 30)
        yy += 31
    y += 160

    d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=WARM_BG)
    para(d, (M + 18, y + 14),
         "공식 시간이 이론값보다 짧은 이유는 예약 영역, 1분 단위 파일 관리, 이벤트·주차 영역 배분입니다. "
         "속도 여유: 70Mbps는 V10(10MB/s)의 1.14배, V30(30MB/s)의 3.4배 아래입니다.",
         17, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "BlackVue 공식 매뉴얼 · 픽얼리 계산")
    out = os.path.join(IMG, "sd-fig-bitrate.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 3
def sd_endurance():
    H = 1220
    img, d, y = canvas(
        H, "microSD · 내구성",
        "128GB FHD 26Mbps 기준",
        "70,080시간",
        "삼성 PRO Endurance 공식 내구 시간. 26Mbps = 시간당 11.7GB입니다.",
    )
    # Samsung group
    text(d, (M, y), "삼성 PRO Endurance", 22, ACCENT, R, bold=True)
    y += 40
    bx0, bx1 = M + 92, R - 150
    sam = [("32GB", 17520), ("64GB", 35040), ("128GB", 70080), ("256GB", 140160)]
    for lab, h in sam:
        text(d, (M, y + 4), lab, 18, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * h / 140160)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 30], radius=9, fill=GREEN if lab != "128GB" else ACCENT)
        text(d, (bx0 + w + 10, y + 3), f"{h:,}시간", 17, INK, R, bold=True)
        y += 46

    y += 20
    text(d, (M, y), "SanDisk High Endurance", 22, BLUE, R, bold=True)
    y += 40
    san = [("32GB", 2500), ("64GB", 5000), ("128GB", 10000), ("256GB", 20000), ("512GB", 40000)]
    for lab, h in san:
        text(d, (M, y + 4), lab, 18, INK, bx0 - 8, bold=True)
        w = int((bx1 - bx0) * h / 40000)
        d.rounded_rectangle([bx0, y, bx0 + w, y + 26], radius=8, fill=BLUE)
        text(d, (bx0 + w + 10, y + 1), f"{h:,}시간", 16, INK, R, bold=True)
        y += 40
    para(d, (M, y + 2),
         "SanDisk는 FHD 기준이라고만 적고 시험 비트레이트를 밝히지 않아, 두 브랜드 시간을 나란히 비교하지 않습니다.",
         15, SUB, R - M, 1.3)
    y += 46

    d.rounded_rectangle([M, y, R, y + 114], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 12), "숫자를 데이터양으로 바꾸면", 19, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "70,080시간 × 11.7GB/h = 819,936GB ≈ 820TB. 128GB 카드를 약 6,400번 처음부터 끝까지 다시 쓰는 양입니다.",
         17, (110, 40, 30), R - M - 36, 1.34)
    y += 130

    d.rounded_rectangle([M, y, R, y + 124], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "70Mbps 2채널이면 쓰기 부담 2.7배", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "선형 환산으로 70,080 × 26 ÷ 70 = 26,032시간(24시간 연속 약 3.0년)입니다. 보증은 5년이지만, "
         "보증은 교환 조건이지 수명 보장이 아닙니다.",
         17, (60, 62, 68), R - M - 36, 1.34)
    y += 138

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=BLUE_BG)
    para(d, (M + 18, y + 14),
         "EVO Plus·PRO Plus의 10년 보증은 차량용 블랙박스·CCTV 녹화 전용 사용을 제외합니다. "
         "블랙박스에는 연속 녹화용으로 보증된 Endurance 카드를 쓰십시오.",
         17, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "삼성 · SanDisk 공식 데이터시트 · 픽얼리 계산")
    out = os.path.join(IMG, "sd-fig-endurance.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 그림 4
def sd_life():
    H = 1010
    img, d, y = canvas(
        H, "microSD · 관리",
        "카드는 소모품입니다",
        "쓰기를 줄이는 설정이 먼저",
        "아이나비 QX100K 설명서: '메모리 카드는 사용 기간이 유한한 소모품, 무상보증 6개월'.",
    )
    # left column
    colw = (R - M - 18) // 2
    lx, rx = M, M + colw + 18
    d.rounded_rectangle([lx, y, lx + colw, y + 330], radius=14, fill=WARM_BG)
    text(d, (lx + 18, y + 14), "쓰기를 늘리는 것", 21, ACCENT, lx + colw - 16, bold=True)
    left = [
        ("충격 감도 '민감'", "작은 충격에도 이벤트 영상을 따로 저장 → 설명서가 '메모리 수명 단축' 명시"),
        ("주차 모드 모션·타임랩스", "주차 중 계속 기록. 쓰기 부담이 커집니다"),
        ("4K·QHD 2채널 24시간", "70Mbps면 26Mbps 기준보다 2.7배 빠르게 씁니다"),
    ]
    yy = y + 56
    for head, desc in left:
        badge(d, (lx + 16, yy), left.index((head, desc)) + 1, ACCENT)
        text(d, (lx + 60, yy - 2), head, 18, INK, lx + colw - 18, bold=True)
        yy = para(d, (lx + 60, yy + 28), desc, 15, (100, 50, 40), colw - 78, 1.3) + 12

    d.rounded_rectangle([rx, y, rx + colw, y + 330], radius=14, fill=GREEN_BG)
    text(d, (rx + 18, y + 14), "지키는 습관", 21, GREEN, rx + colw - 16, bold=True)
    right = [
        ("기기 메뉴에서 정기 포맷", "포맷 전 중요 영상은 백업. 포맷 중 전원·카드 분리 금지"),
        ("전원을 끄고 카드 분리", "작동 중 분리하면 저장 영상이 손상될 수 있음"),
        ("스마트폰에 직접 꽂지 않기", "카드를 휴대폰에서 재생하면 파일이 손실될 수 있음"),
        ("정품 카드·교체 예산", "타사 카드는 호환성·정상 동작 보증 안 함. 소모품 6개월 무상보증"),
    ]
    yy = y + 56
    for i, (head, desc) in enumerate(right):
        badge(d, (rx + 16, yy), i + 1, GREEN)
        text(d, (rx + 60, yy - 2), head, 18, INK, rx + colw - 18, bold=True)
        yy = para(d, (rx + 60, yy + 28), desc, 15, (34, 78, 70), colw - 78, 1.3) + 8

    y += 350
    d.rounded_rectangle([M, y, R, y + 132], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 12), "설명서에 적힌 문장", 19, INK, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "\"주행 충격 감도를 너무 민감하게 설정하는 경우 … 사고가 아닌 작은 충격에도 주행 충격 영상을 녹화하므로 "
         "메모리 수명이 단축될 수 있습니다.\"",
         17, (60, 62, 68), R - M - 36, 1.34)
    d.text((R - 16, y + 110), "— 아이나비 QX100K 사용설명서(2025.11)", font=f(14), fill=SUB, anchor="ra")
    y += 148

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 12), "교체 신호", 19, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 46),
         "인식 오류, 녹화 중간 끊김, 파일 손상이 반복되거나 같은 용량인데 저장 시간이 갑자기 줄면 카드를 먼저 바꿔 봅니다.",
         17, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "아이나비 QX100K 사용설명서(2025.11)")
    out = os.path.join(IMG, "sd-fig-life.png")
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

    if kind == "hub":
        bx, by = 1000, 170
        d.rounded_rectangle([bx, by, bx + 520, by + 470], radius=18, fill=(34, 38, 46), outline=(104, 110, 120), width=2)
        d.rounded_rectangle([bx + 180, by + 34, bx + 340, by + 104], radius=14, fill=(31, 95, 85))
        d.text((bx + 260, by + 52), "허브", font=f(26, True), fill=(255, 255, 255), anchor="ma")
        nodes = [("Zigbee", bx + 40, by + 180, (150, 200, 185)), ("Thread", bx + 360, by + 180, (150, 185, 230)),
                 ("Matter", bx + 200, by + 340, (240, 150, 130))]
        for lab, nx, ny, col in nodes:
            d.line([(bx + 260, by + 104), (nx + 50, ny)], fill=(120, 126, 136), width=3)
            d.rounded_rectangle([nx, ny, nx + 120, ny + 56], radius=12, outline=col, width=3)
            d.text((nx + 60, ny + 13), lab, font=f(22, True), fill=col, anchor="ma")
        d.text((bx + 30, by + 424), "세 이름은 같은 층이 아닙니다", font=f(22), fill=(206, 200, 190))
    elif kind == "card":
        # microSD card
        bx, by = 1010, 150
        d.rounded_rectangle([bx, by, bx + 360, by + 470], radius=26, fill=(38, 42, 50), outline=(120, 126, 136), width=3)
        # notch
        d.polygon([(bx + 250, by), (bx + 360, by), (bx + 360, by + 100)], fill=INK)
        d.text((bx + 30, by + 28), "microSD", font=f(26), fill=(180, 186, 196))
        d.text((bx + 30, by + 84), "128GB", font=f(54, True), fill=PAPER)
        d.rounded_rectangle([bx + 30, by + 176, bx + 200, by + 232], radius=12, fill=(40, 72, 112))
        d.text((bx + 115, by + 188), "V30 · U3", font=f(28, True), fill=(255, 255, 255), anchor="ma")
        d.text((bx + 30, by + 268), "최소 쓰기 30MB/s", font=f(22), fill=(200, 206, 216))
        # endurance bar
        d.rounded_rectangle([bx + 30, by + 330, bx + 330, by + 358], radius=14, fill=(60, 64, 72))
        d.rounded_rectangle([bx + 30, by + 330, bx + 270, by + 358], radius=14, fill=(196, 52, 38))
        d.text((bx + 30, by + 374), "FHD 26Mbps 기준 70,080시간", font=f(22, True), fill=(240, 150, 130))
        d.text((bx + 30, by + 416), "EVO Plus 10년 보증은 제외", font=f(20), fill=(206, 200, 190))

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

    hub_layers()
    hub_mesh()
    hub_channels()
    hub_platforms()
    sd_classes()
    sd_bitrate()
    sd_endurance()
    sd_life()

    thumb("thumb-smart-home-hub.png", "SMART HOME · HUB", "Zigbee는 허브가,", "Matter는 앱 언어입니다",
          ["투야 Zigbee = 게이트웨이 필수", "Thread = 보더 라우터", "채널 15 · 20 · 25"],
          "스마트홈 허브와 Zigbee·Thread·Matter — 센서가 허브를 요구하는 이유", accent=GREEN, kind="hub")
    thumb("thumb-dashcam-microsd.png", "DASHCAM · MICROSD", "EVO Plus 10년 보증은", "블랙박스에 없습니다",
          ["U3·V30 = 30MB/s", "128GB 70,080시간", "70Mbps = 31.5GB/h"],
          "블랙박스·홈캠 microSD 고르는 법 — 속도 등급·내구성·용량 계산", accent=BLUE, kind="card")

    og_card("og-smart-home-hub.png", "구매 가이드 · 스마트홈", "Zigbee는 허브,", "Matter는 앱 언어",
            "제휴 링크 없는 정보성 가이드 · 2026-12-19 기준",
            ["투야 Zigbee = 허브", "Thread = 보더 라우터", "채널 15·20·25"], accent=GREEN)
    og_card("og-dashcam-microsd.png", "구매 가이드 · microSD", "EVO Plus 10년 보증은", "블랙박스에 없습니다",
            "제휴 링크 없는 정보성 가이드 · 2026-12-19 기준",
            ["U3·V30 30MB/s", "70,080시간", "70Mbps 31.5GB/h"], accent=BLUE)
