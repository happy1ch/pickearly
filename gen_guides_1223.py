#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-23)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① SSD 고르는 법 — PCIe 4.0·5.0, M.2 크기·키, TLC·QLC, DRAM·HMB, SLC 캐시, TBW
  ② 겨울철 자동차 연비 — 15% 하락, 히터는 폐열, 공회전 예열 30초, 공기압·0.2%/psi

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


# ============================================================ ① SSD 그림 1
def ssd_speed():
    H = 1090
    img, d, y = canvas(
        H, "SSD · 인터페이스 속도",
        "SATA 560MB/s에서", "PCIe 5.0 14,800MB/s까지",
        "막대는 x4·단방향 이론 대역폭(MB/s), 막대 끝 숫자는 각 세대 대표 드라이브의 공식 최대 순차 읽기입니다.",
    )
    rows = [
        ("SATA 6Gb/s", 600, 560, "이론 600 · 870 EVO 560MB/s (8b/10b)", BLUE),
        ("PCIe 3.0 x4", 3938, 3500, "이론 3,938 · Gen3 NVMe 약 3,500MB/s", GREEN),
        ("PCIe 4.0 x4", 7877, 7450, "이론 7,877 · 990 PRO 7,450 · 5.0은 이 표에 없음", GREEN),
        ("PCIe 5.0 x4", 15754, 14800, "이론 15,754 · 9100 PRO 14,800MB/s", ACCENT),
    ]
    x0, x1 = M + 158, R - 96
    maxv = 16000.0
    for lab, theo, real, note, col in rows:
        text(d, (M, y + 2), lab, 18, INK, x0 - 8, bold=True)
        w = int((x1 - x0) * theo / maxv)
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 30], radius=8, fill=col)
        wr = int((x1 - x0) * real / maxv)
        d.rounded_rectangle([x0, y + 8, x0 + max(6, wr), y + 24], radius=7, fill=(255, 255, 255, 120))
        text(d, (x0 + w + 8, y + 3), f"{real:,}", 16, col, R + 6, bold=True)
        text(d, (x0, y + 35), note, 14, SUB, R)
        y += 66
    y += 4

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "PCIe 4.0 x4 = 16 GT/s × 128/130 ÷ 8 × 4 = 7.88GB/s", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "PCIe 3.0(8 GT/s)·4.0(16 GT/s)·5.0(32 GT/s)은 모두 128b/130b 부호화를 씁니다. 990 PRO는 7,450 ÷ 7,877 = 94.6%, 9100 PRO는 14,800 ÷ 15,754 = 93.9%로 이론 대역폭에 가깝습니다(픽얼리 계산).",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 112

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "세대가 낮은 슬롯에 꽂으면 그 속도로 내려갑니다", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "삼성 데이터시트: 990 PRO는 PCIe 3.0과 호환(PCIe 3.0 x4 3.94GB/s 상한), 9100 PRO는 PCIe 4.0 x4·3.0 x4와 호환. 5.0 드라이브를 4.0 슬롯에 꽂으면 4.0 속도(이론 7.88GB/s)까지만 나옵니다.",
         15, (110, 40, 30), R - M - 36, 1.36)
    y += 130

    d.rounded_rectangle([M, y, R, y + 84], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 13),
         "‘최대 읽기 속도’는 1MB·QD32 같은 조건의 순차 읽기 최고치입니다. 파일 복사·게임 로딩이 체감하는 것은 4K 랜덤(QD1)과 캐시가 찬 뒤의 지속 쓰기입니다(뒤 4·5장).",
         15, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "Samsung · PCI-SIG · 픽얼리 계산")
    out = os.path.join(IMG, "ssd-fig-speed.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① SSD 그림 2
def ssd_m2():
    H = 1250
    img, d, y = canvas(
        H, "SSD · M.2 크기와 키",
        "2280은 길이 80mm,", "M 키 하나가 NVMe x4입니다",
        "M.2는 모양(크기·키)이고 NVMe는 인터페이스입니다. 이름이 M.2라도 SATA일 수 있고, 키가 B+M이면 PCIe x2로 제한됩니다.",
    )
    # size bars: 22mm wide, lengths 30/42/60/80/110 scaled
    lengths = [("2230", 30, "핸드헬드·초소형"), ("2242", 42, "일부 미니PC·노트북"), ("2260", 60, "드묾"), ("2280", 80, "데스크톱·노트북·PS5"), ("22110", 110, "워크스테이션·서버")]
    scale = 3.35
    bx = M + 108
    for code, L, use in lengths:
        w = int(L * scale)
        d.rounded_rectangle([bx, y, bx + w, y + 54], radius=6, fill=WHITE, outline=INK, width=2)
        d.rectangle([bx, y + 16, bx + 12, y + 38], fill=GOLD)
        text(d, (bx + 18, y + 14), code, 16, INK, bx + w - 4, bold=True)
        text(d, (bx + w + 10, y + 15), use, 14, SUB, R)
        y += 66
    y += 8

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 12),
         "숫자는 ‘폭 22mm × 길이(mm)’. 2230은 30mm, 2280은 80mm, 22110은 110mm입니다. 슬롯의 나사 위치·길이와 제품 치수를 비교하십시오(Kingston FAQ).",
         15, (60, 62, 68), R - M - 36, 1.36)
    y += 92

    # key cards
    cw = (R - M - 16) // 2
    cards = [
        ("M 키", "NVMe PCIe x4까지", ["노치 1개(5핀 쪽)", "NVMe SSD의 일반형", "최대 PCIe x4 대역폭", "PS5 요구: Socket 3 Key M"], GREEN_BG, GREEN),
        ("B+M 키", "SATA 또는 PCIe x2", ["노치 2개", "SATA M.2에 흔함", "NVMe라도 PCIe x2 상한", "M 키 슬롯에 물리적으로는 들어감"], GOLD_BG, GOLD),
    ]
    for i, (head, sub, items, bg, col) in enumerate(cards):
        x = M + i * (cw + 16)
        d.rounded_rectangle([x, y, x + cw, y + 230], radius=16, fill=bg)
        text(d, (x + 20, y + 14), head, 22, col, x + cw - 12, bold=True)
        text(d, (x + 20, y + 46), sub, 15, SUB, x + cw - 12)
        yy = y + 82
        for s in items:
            d.ellipse([x + 20, yy + 4, x + 34, yy + 18], fill=col)
            text(d, (x + 44, yy), s, 15, (50, 52, 58), x + cw - 12)
            yy += 34
    y += 248

    d.rounded_rectangle([M, y, R, y + 116], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "M.2 SSD는 SATA·PCIe 중 하나로만 동작합니다", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "Kingston: M.2 SSD는 SATA이거나 PCIe이지 둘 다는 아니며, 메인보드 슬롯도 SATA·PCIe·겸용 중 무엇인지 설명서에 적혀 있습니다. 슬롯의 PCIe 세대(3.0/4.0/5.0)와 지원 길이, 다른 포트와의 레인 공유도 설명서에서 확인하십시오.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 132

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=WARM_BG)
    para(d, (M + 18, y + 12),
         "키가 맞아도 프로토콜이 다르면 인식되지 않습니다. SATA M.2는 NVMe 전용 슬롯에서 대개 동작하지 않고, PS5는 “M.2 SATA SSD는 지원하지 않는다”고 명시합니다.",
         15, (110, 40, 30), R - M - 36, 1.36)

    brand(d, H, "Kingston FAQ · Sony PlayStation · ADATA")
    out = os.path.join(IMG, "ssd-fig-m2.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① SSD 그림 3
def ssd_tbw():
    H = 1120
    img, d, y = canvas(
        H, "SSD · TBW(총 쓰기 보장량)",
        "같은 1TB여도 220TB와", "600TB — TLC·QLC의 차이",
        "공식 스펙의 TBW(Terabytes Written). 보증은 ‘기간(대개 5년)과 TBW 중 먼저 닿는 쪽’에 끝납니다.",
    )
    rows = [
        ("Crucial P3 Plus 1TB (QLC)", 220, "220TB · DRAM 없음(HMB)", GOLD),
        ("870 EVO 1TB (SATA·TLC)", 600, "600TB", BLUE),
        ("990 PRO 1TB (TLC)", 600, "600TB · 1GB DRAM", GREEN),
        ("990 PRO 2TB (TLC)", 1200, "1,200TB · 2GB DRAM", GREEN),
        ("9100 PRO 2TB (PCIe 5.0·TLC)", 1200, "1,200TB · 2GB DRAM", GREEN),
        ("9100 PRO 4TB (PCIe 5.0·TLC)", 2400, "2,400TB · 4GB DRAM", GREEN),
        ("9100 PRO 8TB (PCIe 5.0·TLC)", 4800, "4,800TB · 8GB DRAM", ACCENT),
    ]
    x0, x1 = M + 236, R - 92
    maxv = 4800.0
    for lab, val, note, col in rows:
        text(d, (M, y + 1), lab, 15, INK, x0 - 8, bold=True)
        w = int((x1 - x0) * val / maxv)
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 28], radius=8, fill=col)
        text(d, (x0 + w + 8, y + 2), f"{val:,}TB", 15, col, R + 6, bold=True)
        text(d, (x0, y + 31), note, 13, SUB, R)
        y += 58
    y += 6

    d.rounded_rectangle([M, y, R, y + 98], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "하루 쓰기량으로 환산 — 20GB/일이면 7.3TB/년", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "20GB × 365일 = 7.3TB/년 → 600TB는 82.2년, 220TB는 30.1년. 100GB/일(36.5TB/년)이면 600TB 16.4년, 220TB 6.0년입니다. 보통의 PC 사용에서는 5년 보증이 먼저 닿습니다(픽얼리 계산).",
         15, (34, 78, 70), R - M - 36, 1.36)
    y += 114

    d.rounded_rectangle([M, y, R, y + 98], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "DWPD = TBW ÷ (용량 × 보증일수)", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "990 PRO 2TB: 1,200TB ÷ (2TB × 1,825일) = 0.33 DWPD(하루에 용량의 1/3을 5년간 쓴다는 가정). TBW는 JEDEC JESD218의 클라이언트 작업 부하로 정한 내구 등급이고, 고장 예고가 아니라 보증 한도입니다.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 114

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 12),
         "영상 편집·캐시·서버처럼 매일 수백 GB를 쓰는 용도라면 TBW와 지속 쓰기 속도를 먼저 보고, 단순 게임·자료 보관이면 용량당 가격과 TLC·DRAM 여부를 봅니다.",
         15, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "Samsung · Crucial · JEDEC")
    out = os.path.join(IMG, "ssd-fig-tbw.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① SSD 그림 4
def ssd_pick():
    H = 1200
    img, d, y = canvas(
        H, "SSD · 고르는 순서",
        "슬롯이 먼저, 속도는", "마지막에 봅니다",
        "상품 페이지의 ‘최대 7,450MB/s’보다 내 기기의 M.2 슬롯·길이·세대가 먼저 맞아야 합니다. 순서대로 여섯 줄만 확인하십시오.",
    )
    steps = [
        ("① 슬롯", "M 키인지, PCIe 3.0/4.0/5.0 중 무엇인지, 지원 길이(2230·2242·2280)와 레인 공유. 메인보드·노트북 설명서."),
        ("② 용도", "운영체제용 메인 드라이브인지, 게임·자료 보관용인지, 외장함에 넣을 것인지."),
        ("③ NAND·DRAM", "TLC+DRAM(990 PRO·9100 PRO)은 지속 성능 유리. QLC+DRAM 없음(HMB)(P3 Plus)은 용량당 가격 유리."),
        ("④ TBW·보증", "1TB 600TBW면 20GB/일 기준 82년. 5년 보증과 TBW 중 먼저 닿는 쪽까지 보증."),
        ("⑤ 캐시·발열", "SLC 캐시(9100 PRO 1TB 114GB·2TB 226GB·4TB 442GB)를 넘으면 속도가 떨어짐. 노트북은 히트싱크 두께 확인."),
        ("⑥ PS5", "PCIe Gen4x4 M.2 NVMe Key M, 250GB~8TB, 순차 읽기 5,500MB/s 이상 권장, 방열 구조 필수. M.2 SATA 불가."),
    ]
    for i, (head, body) in enumerate(steps):
        bg = BLUE_BG if i % 2 == 0 else GREY_BG
        d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 18, BLUE if i % 2 == 0 else INK, M + 160, bold=True)
        para(d, (M + 168, y + 9), body, 14, (56, 58, 64), R - M - 184, 1.34)
        y += 96
    y += 8

    d.rounded_rectangle([M, y, R, y + 110], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "50GB 설치 이론값 — SATA 89초 · PCIe 4.0 6.7초 · PCIe 5.0 3.4초", 16, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "50,000MB ÷ 560MB/s = 89초, ÷ 7,450 = 6.7초, ÷ 14,800 = 3.4초(픽얼리 계산). 실제 복사는 원본 드라이브·인터넷 속도·랜덤 읽기가 함께 정합니다.",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "Samsung · Crucial · Sony PlayStation · Kingston")
    out = os.path.join(IMG, "ssd-fig-pick.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 연비 그림 1
def fuel_drop():
    H = 1080
    img, d, y = canvas(
        H, "겨울 연비 · 하락 폭",
        "영하 6.7℃ 도심에서 15%,", "5~6km 단거리는 24%",
        "fueleconomy.gov 시험값: 20°F(−6.7℃)와 77°F(25℃) 비교. EV는 AAA 2019 연구를 인용한 값.",
    )
    rows = [
        ("가솔린 도심", 15, "약 15% 낮음 (기준 25℃ 대비)", GREEN),
        ("가솔린 단거리", 24, "3~4마일(4.8~6.4km)에서 최대 24%", GREEN),
        ("하이브리드 도심", 34, "30~34% 낮음", BLUE),
        ("EV 복합", 39, "약 39% 낮음 · 주행거리 41% 감소", ACCENT),
    ]
    x0, x1 = M + 190, R - 84
    maxv = 45.0
    for lab, val, note, col in rows:
        text(d, (M, y + 1), lab, 17, INK, x0 - 8, bold=True)
        w = int((x1 - x0) * val / maxv)
        d.rounded_rectangle([x0, y + 2, x0 + w, y + 30], radius=8, fill=col)
        text(d, (x0 + w + 8, y + 3), f"{val}%", 17, col, R + 6, bold=True)
        text(d, (x0, y + 34), note, 13, SUB, R)
        y += 62
    y += 6

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "시험 조건에 따른 실제 범위", 17, INK, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "가솔린: 도심 10~20%, 단거리 15~33%. 하이브리드: 도심 20~40%, 단거리 25~45%. EV는 난방을 끄면 20°F에서 75°F보다 8% 낮고 주행거리는 약 12% 짧아집니다. 모두 미국 정부 시험 조건의 추정치이므로 한국 기온·차종에서 그대로 보장되지 않습니다.",
         15, (60, 62, 68), R - M - 36, 1.36)
    y += 134

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "추정 근거", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "가솔린·하이브리드는 미국 오크리지국립연구소(ORNL)가 2003~2006년 차량 614대(가솔린 600·하이브리드 14)를 2019년 데이터(가솔린 59·하이브리드 32)로 갱신한 분석, EV는 2019년 AAA 연구입니다(fueleconomy.gov).",
         15, (110, 40, 30), R - M - 36, 1.36)
    y += 120

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=BLUE_BG)
    para(d, (M + 18, y + 12),
         "같은 조건에서 여러 번 짧게 타는 것보다 한 번에 길게 타는 편이 낫습니다. 찬 시동으로 짧은 운행을 반복하면 같은 거리를 한 번에 달릴 때의 최대 두 배 연료가 들기도 합니다(fueleconomy.gov Planning).",
         15, (52, 74, 104), R - M - 36, 1.36)

    brand(d, H, "fueleconomy.gov (U.S. DOE·EPA) · ORNL · AAA")
    out = os.path.join(IMG, "fuel-fig-drop.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 연비 그림 2
def fuel_causes():
    H = 1210
    img, d, y = canvas(
        H, "겨울 연비 · 원인",
        "히터는 원인이 아닙니다 —", "차가운 엔진과 공기, 공기압",
        "내연기관 히터는 엔진 냉각수의 폐열을 씁니다. 한국에너지공단 시험에서 히터 설정 18·22·26℃의 연비 편차는 최대 1.2%(보도)였습니다.",
    )
    items = [
        ("① 차가운 엔진·오일", "기름이 굳어 마찰↑, 정상 온도까지 더 오래. 시동 직후 연료 분사가 늘어납니다.", BLUE_BG, BLUE),
        ("② 짧은 거리", "엔진이 데워지기 전에 도착. 찬 시동 반복은 같은 거리 한 번에 가는 것의 최대 2배.", BLUE_BG, BLUE),
        ("③ 공회전 예열", "0km/L. 시간당 0.25~0.5갤런 = 0.95~1.89L를 그냥 태웁니다(DOE).", WARM_BG, ACCENT),
        ("④ 공기 밀도 12%↑", "25℃→−6.7℃에 공기 밀도 1.119배(이상기체 계산). 고속에서 공기저항이 커집니다.", GREEN_BG, GREEN),
        ("⑤ 타이어 공기압↓", "10℃마다 0.07~0.14bar 하락. 평균 1psi 낮을 때 연비 0.2% 감소(DOE).", GREEN_BG, GREEN),
        ("⑥ 열선·디프로스터", "열선시트·핸들·뒷유리 열선·송풍기 팬은 전기를 더 씁니다(fueleconomy.gov).", GOLD_BG, GOLD),
        ("⑦ 겨울용 휘발유", "여름용보다 에너지 함량이 조금 낮습니다(fueleconomy.gov).", GOLD_BG, GOLD),
        ("⑧ 추운 배터리", "배터리 성능↓ → 발전기 부담↑. 하이브리드·EV 회생제동도 약해집니다.", PURPLE_BG, PURPLE),
    ]
    cw = (R - M - 14) // 2
    ch = 118
    for i, (head, body, bg, col) in enumerate(items):
        cx = M + (i % 2) * (cw + 14)
        cy = y + (i // 2) * (ch + 10)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=12, fill=bg)
        text(d, (cx + 14, cy + 8), head, 17, col, cx + cw - 10, bold=True)
        para(d, (cx + 14, cy + 36), body, 13, (56, 58, 64), cw - 28, 1.34)
    y += 4 * (ch + 10) + 2

    d.rounded_rectangle([M, y, R, y + 116], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "에어컨·제습(A/C)은 별개 — 최대 31.43% 감소", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "한국에너지공단 답변(부산일보 2023-07-15): 휘발유·경유 모두 에어컨을 켜면 연비가 최대 31.43%(3.1km/L) 낮아집니다. 겨울 김서림 제거에 A/C 버튼을 쓰면 컴프레서가 다시 돌아 연료가 더 듭니다. 맑아지면 끄십시오.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 132

    d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "전기차·하이브리드는 다릅니다", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "폐열이 없어 히터가 배터리 전력을 직접 씁니다. EV는 겨울 복합 연비 약 39%↓·주행거리 41%↓(난방 시). 충전 중 미리 데우고, 실내 난방 대신 열선시트를 쓰는 것이 미 DOE 권고입니다.",
         14, (34, 78, 70), R - M - 36, 1.34)

    brand(d, H, "fueleconomy.gov · 에너지공단")
    out = os.path.join(IMG, "fuel-fig-causes.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 연비 그림 3
def fuel_idle():
    H = 1140
    img, d, y = canvas(
        H, "겨울 연비 · 공회전 예열 계산",
        "10분 × 90일 = 15시간,", "14.2~28.4L를 태웁니다",
        "공회전 0.25~0.5갤런/시간 → ×3.785 = 0.95~1.89L/h(미 DOE). 휘발유 1,833.5원/L는 2026-12-13~17 오피넷 전국 평균(연합뉴스 보도).",
    )
    cols = [("하루 예열", M + 10), ("90일 합계", M + 168), ("연료", M + 356), ("비용(1,833.5원/L)", M + 546)]
    for lab, x in cols:
        text(d, (x, y), lab, 14, SUB, x + 220, bold=True)
    y += 28
    rows = [
        ("10분", "15.0시간", "14.2~28.4L", "26,027~52,054원", ACCENT),
        ("5분", "7.5시간", "7.1~14.2L", "13,014~26,027원", GOLD),
        ("1분", "1.5시간", "1.4~2.8L", "2,603~5,205원", BLUE),
        ("30초", "0.75시간", "0.71~1.42L", "1,301~2,603원", GREEN),
    ]
    for i, (a, b, c, e, col) in enumerate(rows):
        d.rounded_rectangle([M, y - 4, R, y + 36], radius=8, fill=GREY_BG if i % 2 == 0 else WHITE)
        text(d, (M + 10, y + 4), a, 17, INK, M + 158, bold=True)
        text(d, (M + 168, y + 4), b, 16, (60, 62, 68), M + 348)
        text(d, (M + 356, y + 4), c, 16, col, M + 538, bold=True)
        text(d, (M + 546, y + 4), e, 16, col, R - 6, bold=True)
        y += 42
    y += 10

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "30초면 충분합니다 — TS한국교통안전공단", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "에코드라이브 기준: 엔진 예열 적정 시간은 여름 10초~겨울 30초. 출발 5초 후 시속 20km(1,500rpm)에 도달하게 부드럽게 출발합니다. 미 DOE도 대부분 제조사가 약 30초 뒤 부드럽게 출발하라고 권한다고 적습니다.",
         15, (110, 40, 30), R - M - 36, 1.36)
    y += 120

    d.rounded_rectangle([M, y, R, y + 98], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "재시동은 약 10초분 연료 · 1분 넘는 정차면 시동 끄기", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "fueleconomy.gov: 재시동에 드는 연료는 약 10초분, 1분 이상 정차하면 끄는 것이 이득. 수동 재시동은 하루 평균 10회 이내, 시동 사이 5마일(8km) 이상 주행해 배터리를 충전하라고 안내합니다. 원격시동도 공회전입니다.",
         14, (52, 74, 104), R - M - 36, 1.34)
    y += 114

    d.rounded_rectangle([M, y, R, y + 76], radius=12, fill=GREY_BG)
    para(d, (M + 18, y + 12),
         "안전이 먼저입니다. 앞유리 성에·눈을 완전히 제거하고 시야를 확보한 뒤 출발하십시오. 30초는 ‘엔진 예열’ 기준이고 성에 제거 시간은 별도입니다.",
         15, (60, 62, 68), R - M - 36, 1.36)

    brand(d, H, "U.S. DOE · TS한국교통안전공단 · 오피넷")
    out = os.path.join(IMG, "fuel-fig-idle.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 연비 그림 4
def fuel_check():
    H = 1210
    img, d, y = canvas(
        H, "겨울 연비 · 한 달 계산과 점검",
        "15km/L 차가 1,500km면", "월 17.6~31.6L를 더 씁니다",
        "가정: 월 1,500km·15km/L·휘발유 1,833.5원/L. DOE 하락률(15%·24%)을 그대로 대입한 픽얼리 계산이며 차종·주행에 따라 달라집니다.",
    )
    cols = [("상황", M + 10), ("연비", M + 186), ("월 연료", M + 306), ("월 비용", M + 456), ("증가", M + 618)]
    for lab, x in cols:
        text(d, (x, y), lab, 14, SUB, x + 160, bold=True)
    y += 28
    rows = [
        ("정상 (25℃ 기준)", "15.0km/L", "100.0L", "183,350원", "—", INK),
        ("−15% 도심", "12.75km/L", "117.6L", "215,706원", "+32,356원", ACCENT),
        ("−24% 단거리", "11.40km/L", "131.6L", "241,250원", "+57,900원", ACCENT),
    ]
    for i, (a, b, c, e, g, col) in enumerate(rows):
        d.rounded_rectangle([M, y - 4, R, y + 36], radius=8, fill=GREY_BG if i % 2 == 0 else WHITE)
        text(d, (M + 10, y + 4), a, 16, col, M + 178, bold=True)
        text(d, (M + 186, y + 4), b, 15, (60, 62, 68), M + 298)
        text(d, (M + 306, y + 4), c, 15, (60, 62, 68), M + 448)
        text(d, (M + 456, y + 4), e, 15, (60, 62, 68), M + 610)
        text(d, (M + 618, y + 4), g, 15, col, R - 4, bold=True)
        y += 42
    y += 12

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "공기압 계산 — 20℃ 2.40bar가 −6.7℃에 2.09bar", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "절대압으로 계산: (2.40+1.013)×266.45÷293.15−1.013 = 2.09bar → 0.31bar(약 4.5psi) 하락. DOE의 0.2%/psi로 환산하면 연비 약 0.90% 손실. 10℃당 0.07~0.14bar(콘티넨탈)와 같은 방향입니다.",
         15, (34, 78, 70), R - M - 36, 1.36)
    y += 120

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "0.2%/psi — 작아 보여도 매 주행에 붙습니다", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "적정 공기압 유지는 평균 0.6%, 최대 3% 연비 개선(미 DOE). 4개 타이어 평균이 1psi 낮을 때마다 0.2%씩 떨어집니다. 2월처럼 20℃에서 −10℃로 내려가면 2.40 → 2.05bar(0.35bar↓ ≈ 5.1psi → 약 1.0% 손실)입니다.",
         15, (52, 74, 104), R - M - 36, 1.36)
    y += 128

    d.rounded_rectangle([M, y, R, y + 250], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "출발 전 60초 점검", 17, INK, R - 30, bold=True)
    checks = [
        "① 시동 후 30초 안에 부드럽게 출발 — 10분 공회전은 연 14.2~28.4L 낭비",
        "② 아침 냉간 상태에서 문 안쪽 스티커 권장 공기압 확인(2주마다)",
        "③ 짧은 볼일은 묶어서 한 번에 — 찬 시동 반복은 최대 2배 연료",
        "④ 열선시트·핸들·뒷유리 열선은 필요할 때만, 성에 제거 후 출발",
        "⑤ 김서림에 쓴 A/C는 맑아지면 끄기 — 에어컨 최대 31.43%↓",
        "⑥ 루프캐리어·불필요한 짐 정리, 제조사 권장 겨울 오일 점도 사용",
    ]
    yy = y + 42
    for s in checks:
        text(d, (M + 18, yy), s, 15, (56, 58, 64), R - 30)
        yy += 32
    y += 266

    d.rounded_rectangle([M, y, R, y + 62], radius=12, fill=WARM_BG)
    para(d, (M + 18, y + 11),
         "이 글의 계산은 미국 시험값을 한국 휘발유 가격에 대입한 추정입니다. 차종·시동 방식(하이브리드·EV 포함)·주행 환경에 따라 달라집니다.",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "fueleconomy.gov · 콘티넨탈 · 오피넷")
    out = os.path.join(IMG, "fuel-fig-check.png")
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

    if kind == "ssd":
        bx, by = 1010, 140
        d.rounded_rectangle([bx, by, bx + 500, by + 540], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        bars = [("SATA", 560, GREEN), ("PCIe 3.0", 3500, GREEN), ("PCIe 4.0", 7450, GOLD), ("PCIe 5.0", 14800, ACCENT)]
        yy = by + 50
        for lab, v, col in bars:
            text(d, (bx + 30, yy), lab, 22, (226, 222, 214), bx + 156, bold=True)
            bw = int(250 * v / 14800.0)
            d.rounded_rectangle([bx + 164, yy + 4, bx + 164 + max(8, bw), yy + 30], radius=8, fill=col)
            text(d, (bx + 164 + max(8, bw) + 8, yy + 3), f"{v:,}", 16, col, bx + 494, bold=True)
            yy += 86
        d.text((bx + 250, by + 428), "990 PRO 7,450 · 9100 PRO 14,800", font=f(25, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 250, by + 472), "MB/s · 1TB 600TBW / QLC 220TBW", font=f(21), fill=(206, 200, 190), anchor="ma")
    elif kind == "fuel":
        bx, by = 1010, 150
        d.rounded_rectangle([bx, by, bx + 500, by + 540], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        bars = [("가솔린 도심", 15, GREEN), ("가솔린 단거리", 24, GOLD), ("하이브리드", 34, BLUE), ("EV 복합", 39, ACCENT)]
        yy = by + 50
        for lab, v, col in bars:
            text(d, (bx + 30, yy), lab, 21, (226, 222, 214), bx + 190, bold=True)
            bw = int(220 * v / 45.0)
            d.rounded_rectangle([bx + 198, yy + 4, bx + 198 + bw, yy + 30], radius=8, fill=col)
            text(d, (bx + 198 + bw + 8, yy + 3), f"−{v}%", 18, col, bx + 494, bold=True)
            yy += 86
        d.text((bx + 250, by + 428), "예열 30초 · 공회전 0.95~1.89L/h", font=f(25, True), fill=(240, 150, 130), anchor="ma")
        d.text((bx + 250, by + 472), "히터는 폐열 · 10℃마다 0.07~0.14bar↓", font=f(21), fill=(206, 200, 190), anchor="ma")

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

    ssd_speed()
    ssd_m2()
    ssd_tbw()
    ssd_pick()

    fuel_drop()
    fuel_causes()
    fuel_idle()
    fuel_check()

    thumb("thumb-ssd.png", "STORAGE · SSD BUYING GUIDE", "최대 7,450MB/s,", "그 숫자보다 먼저 볼 것",
          ["SATA 560 · PCIe 4.0 7,450 · 5.0 14,800", "990 PRO 600TBW · P3 Plus 220TBW", "M.2 2280 · M키 · PS5 5,500MB/s"],
          "SSD 고르는 법 — PCIe 4.0·5.0·TLC·QLC·TBW·DRAM", accent=GREEN, kind="ssd")
    thumb("thumb-fuel.png", "WINTER · FUEL ECONOMY GUIDE", "겨울 연비 15% 하락,", "히터는 무죄 예열은 30초",
          ["가솔린 −15% · 단거리 −24%", "공회전 0.95~1.89L/h · 10분×90일", "공기압 10℃ 0.07~0.14bar↓"],
          "겨울철 자동차 연비 — 15% 하락과 예열·히터·공기압 계산", accent=BLUE, kind="fuel")

    og_card("og-ssd.png", "구매 가이드 · 저장장치", "최대 7,450MB/s,", "그 숫자보다 먼저 볼 것",
            "제휴 링크 없는 정보성 가이드 · 2026-12-23 기준",
            ["PCIe 4.0 7,880MB/s", "PCIe 5.0 15,754MB/s", "600TBW vs 220TBW"], accent=GREEN)
    og_card("og-fuel.png", "구매 가이드 · 자동차", "겨울 연비 15% 하락,", "히터는 무죄 예열은 30초",
            "제휴 링크 없는 정보성 가이드 · 2026-12-23 기준",
            ["도심 −15% · 단거리 −24%", "공회전 0.95~1.89L/h", "10℃ 0.07~0.14bar↓"], accent=BLUE)
