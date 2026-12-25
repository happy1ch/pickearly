#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정보성 가이드 2편(2026-12-25)의 도해 8장 + 썸네일 2장 + OG 카드 2장.

주제
  ① 식기세척기 전기·수도요금과 세제·린스·소금·필터 관리
       — 0.624kWh × 누진 단계별 151.4·258.2·363.0원 = 94·161·227원/회,
         물 14.9L = 18원, 소비자원 5종 1,305~1,846Wh, 세제·린스·소금·필터
  ② 노트북·PC 램 고르는 법 — DDR4·DDR5·LPDDR5X와 듀얼채널
       — 260·262핀 SODIMM, 1.2·1.1V, 대역폭 MT/s×8B, 듀얼채널 2배,
         작업 관리자 확인, Intel N95 1채널·최대 16GB, LPDDR5X 온보드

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


# ============================================================ ① 식기세척기 그림 1
def dw_cost():
    H = 1200
    img, d, y = canvas(
        H, "식기세척기 · 1회 요금",
        "0.624kWh면 1회 94~227원,",
        "물 14.9L는 18원",
        "전기는 한전 주택용 저압(2026)의 마지막 1kWh 단가(기후환경 9.0원·연료비조정 5.0원, 부가세 10%·기금 2.7% 반영). 물은 서울 가정용 상수도 580원+하수도 480원+물이용부담금 170원=1,230원/㎥.",
    )
    # 전기 3단계
    text(d, (M, y), "전기 — 1회 0.624kWh × 단계별 1kWh 단가", 18, INK, R, bold=True)
    y += 34
    rows = [
        ("1단계 · 200kWh 이하", "151.4원/kWh", 94, "월 30회 2,834원", GREEN),
        ("2단계 · 201~400kWh", "258.2원/kWh", 161, "월 30회 4,834원", GOLD),
        ("3단계 · 400kWh 초과", "363.0원/kWh", 227, "월 30회 6,795원", ACCENT),
    ]
    x0 = M + 220
    x1 = R - 190
    mx = 227.0
    for lab, rate, won, mon, col in rows:
        text(d, (M, y), lab, 17, INK, x0 - 8, bold=True)
        text(d, (M, y + 21), rate, 13, SUB, x0 - 8)
        bw = int((x1 - x0) * won / mx)
        d.rounded_rectangle([x0, y + 2, x0 + bw, y + 30], radius=9, fill=col)
        text(d, (x0 + bw + 8, y + 3), f"{won}원", 17, col, R - 110, bold=True)
        text(d, (R - 104, y + 5), mon, 13, SUB, R + 4)
        y += 60
    y += 2
    d.rounded_rectangle([M, y, R, y + 62], radius=10, fill=GREY_BG)
    para(d, (M + 16, y + 9),
         "0.624kWh는 삼성 DW80F73X1UEWS 표준코스 공시값. 한국에너지공단 등록 DW80F73X1UEW는 608.9Wh(1회 92·157·221원, 연 222.2kWh). 기본요금(910·1,600·7,300원)은 집 전체 사용량에 한 번 붙습니다.",
         14, (56, 58, 64), R - M - 32, 1.32)
    y += 80

    # 물
    text(d, (M, y), "물 — 1회 14.9L × 1,230원/㎥", 18, INK, R, bold=True)
    y += 32
    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "14.9L = 0.0149㎥ → 18.3원/회 · 월 30회 447L → 550원", 18, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "표준 14.9L · 강력 16.6L(20원) · 스팀불림 17.2L(21원) · 야간 저소음 11.1L(14원) · 쾌속 14.0L(17원) · AI 맞춤 10.0~22.8L(12~28원). 삼성 DW8000F 사용설명서 코스 표와 서울시 요금으로 픽얼리 계산.",
         14, (52, 74, 104), R - M - 36, 1.34)
    y += 110

    # 소비자원 실측
    d.rounded_rectangle([M, y, R, y + 122], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "실사용은 더 큽니다 — 소비자원 5종 자동코스 1,305~1,846Wh", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "198~670원/회 · 월 30회 5,927~20,103원 · 표준코스 1,177~1,293Wh는 178~469원/회. 라벨 시험은 오염 10%·수온 15℃ 조건이고, 소비자원 시험은 표시용량 80% 적재·수온 15℃·린스 없이 1일 1회 기준입니다.",
         14, (110, 40, 30), R - M - 36, 1.34)
    y += 140

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "표준코스 하루 1회 · 3단계 집 = 월 7,345원", 18, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 42),
         "전기 0.624kWh × 363.0원 × 30회 = 6,795원 + 수도 550원 = 7,345원. 1단계 집은 2,834+550=3,384원. 물값은 전체의 7% 안팎이고 전기 단계가 요금을 가릅니다.",
         15, (34, 78, 70), R - M - 36, 1.36)

    brand(d, H, "한전 요금표 · 서울 아리수 · 소비자원")
    out = os.path.join(IMG, "dw-fig-cost.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 식기세척기 그림 2
def dw_compare():
    H = 1080
    img, d, y = canvas(
        H, "식기세척기 · 소비자원 5종 시험",
        "자동코스 1회 1,305~1,846Wh,",
        "표준코스는 1,177~1,293Wh",
        "한국소비자원 2021-12-15 비교정보. 12~14인용 5종, 표시용량 80% 적재, 수온 15℃, 린스 없이 측정. 아래 연간 비용은 1일 1회·160원/kWh 기준(소비자원).",
    )
    rows = [
        ("밀레 G4310SC", 1368, 1270, 17.5, 10.8, "79,900 / 74,200원"),
        ("삼성 DW60T8075FG", 1375, 1267, 17.5, 13.8, "80,300 / 74,000원"),
        ("SK매직 DWA-81U0D", 1846, 1177, 21.2, 17.3, "107,800 / 68,700원"),
        ("LG DFB22MA", 1305, 1181, 15.0, 15.0, "76,200 / 69,000원"),
        ("쿠쿠 CDW-A1210UBS", 1546, 1293, 18.6, 14.8, "90,300 / 75,500원"),
    ]
    x0 = M + 186
    x1 = R - 88
    mx = 2000.0
    text(d, (M, y), "모델", 14, SUB, x0 - 6, bold=True)
    text(d, (x0 + 4, y), "자동코스(진한 막대) · 표준코스(옅은 막대)", 14, SUB, x1 + 70)
    y += 26
    for name, a, s, wa, ws, yearly in rows:
        text(d, (M, y + 2), name, 15, INK, x0 - 6, bold=True)
        text(d, (M, y + 24), f"물 {wa} / {ws}L", 12, SUB, x0 - 6)
        bw = int((x1 - x0) * a / mx)
        d.rounded_rectangle([x0, y, x0 + bw, y + 19], radius=7, fill=ACCENT)
        text(d, (x0 + bw + 6, y - 1), f"{a:,}Wh", 13, ACCENT, R + 4, bold=True)
        bw2 = int((x1 - x0) * s / mx)
        d.rounded_rectangle([x0, y + 23, x0 + bw2, y + 39], radius=7, fill=BLUE)
        text(d, (x0 + bw2 + 6, y + 21), f"{s:,}Wh", 12, BLUE, R + 4)
        y += 62
    y += 4

    d.rounded_rectangle([M, y, R, y + 82], radius=10, fill=GREY_BG)
    text(d, (M + 16, y + 8), "연간 에너지비용 (자동 / 표준, 1일 1회 · 160원/kWh, 소비자원)", 14, SUB, R - 16, bold=True)
    para(d, (M + 16, y + 34),
         "밀레 79,900/74,200 · 삼성 80,300/74,000 · SK매직 107,800/68,700 · LG 76,200/69,000 · 쿠쿠 90,300/75,500원. 자동코스 최대 차이는 연 31,600원입니다.",
         12, (56, 58, 64), R - M - 32, 1.36)
    y += 98

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "린스 하나로 전기 20%·시간 40분이 줄었습니다", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "소비자원: 전용 린스를 함께 쓰면 밀레·삼성·LG 3종의 소비전력이 평균 20% 이상 줄고(삼성 1,375→1,090Wh), 삼성·LG 2종은 세척시간이 40분 이상 짧아졌습니다. 물 사용량은 자동 15.0~21.2L, 표준 10.8~17.3L.",
         14, (34, 78, 70), R - M - 36, 1.34)
    y += 130

    d.rounded_rectangle([M, y, R, y + 96], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "건조는 자동문 열림 3종이 ‘우수’", 16, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "자동 문 열림이 있는 삼성·SK매직·LG가 상대적 ‘우수’, 밀레·쿠쿠는 ‘양호’였습니다. 대기전력은 0.15~1.18W, 세척성능은 5종 모두 우수했습니다.",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "한국소비자원 비교정보 2021-12-15")
    out = os.path.join(IMG, "dw-fig-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 식기세척기 그림 3
def dw_supplies():
    H = 1100
    img, d, y = canvas(
        H, "식기세척기 · 세 가지 소모품",
        "세제는 전용만, 린스는 액체만,",
        "소금은 연수장치가 있을 때만",
        "삼성 DW8000F(14인용) 사용설명서와 LG DUE4(디오스) 사용설명서(MFL71959121), 소비자원 시험을 대조했습니다. 모델마다 다르므로 내 모델 설명서의 부품 목록을 먼저 봅니다.",
    )

    # ① 세제
    items = [
        ("전용만", "식기세척기 전용 세제만. 일반 주방세제는 거품이 많이 생겨 세척력이 떨어지고 누수·감전·고장의 원인이 됩니다(삼성·LG 설명서)."),
        ("양", "오염 적음 가루 10~20g(세제함 1/3) 또는 태블릿 1/2개, 많음 가루 20~30g(1/2) 또는 태블릿 1개. 아주 더러우면 문 안쪽에 예비 세척용 8g 추가(삼성)."),
        ("형태", "가루·태블릿(고체)·젤을 권장하고, 액체 세제는 뚜껑 밖으로 흘러 권하지 않습니다(삼성). LG는 세제 제조사 권장량을 따르라고 안내합니다."),
    ]
    d.rounded_rectangle([M, y, R, y + 180], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "① 세제 — 전용만, 가루·태블릿이 기본", 18, BLUE, R - 30, bold=True)
    yy = y + 44
    for head, body in items:
        text(d, (M + 20, yy), head, 15, BLUE, M + 120, bold=True)
        yy = para(d, (M + 110, yy), body, 14, (52, 74, 104), R - M - 128, 1.34)
        yy += 6
    y += 192

    # ② 린스
    d.rounded_rectangle([M, y, R, y + 195], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "② 린스 — 액체만, MAX까지", 18, GREEN, R - 30, bold=True)
    yy = y + 44
    items = [
        ("역할", "헹굼·건조 보조제. 마지막 헹굼 때 자동으로 들어가 물자국·세제 얼룩을 줄이고 건조를 돕습니다. 린스함에는 세제를 넣지 마세요(삼성)."),
        ("양", "MAX 표시까지. 가루형 린스는 입구를 막아 고장을 냅니다. LG: 린스통 약 120mL, L0(끔)~L4, 기본 L2(1회 4cc·약 30회), 30% 이하에서 LED가 깜빡입니다."),
        ("효과", "소비자원: 전용 린스를 쓰면 3종의 소비전력이 평균 20% 이상 줄고, 2종은 세척시간이 40분 이상 짧아집니다. 광택제가 아니라 에너지 절약 장치이기도 합니다."),
    ]
    for head, body in items:
        text(d, (M + 20, yy), head, 15, GREEN, M + 120, bold=True)
        yy = para(d, (M + 110, yy), body, 14, (34, 78, 70), R - M - 128, 1.34)
        yy += 6
    y += 207

    # ③ 소금
    d.rounded_rectangle([M, y, R, y + 195], radius=12, fill=GOLD_BG)
    text(d, (M + 18, y + 10), "③ 소금 — 연수장치가 있는 모델만", 18, GOLD, R - 30, bold=True)
    yy = y + 44
    items = [
        ("LG", "연수장치 내장. 경도 0/75/125/250/375 → H0(끔)/H1/H2/H3/H4, 소금 1kg 보충 주기 10/5/2/1주. 처음 사용 때 물 1L+소금 1kg."),
        ("소금", "전용 소금 또는 순도 99% 이상 정제소금만. 천일염 등 일반 소금은 연수장치를 망칩니다. 보충 직후 짧은 코스를 1회 이상 돌립니다."),
        ("삼성", "DW8000F 설명서에는 소금·연수 항목이 없습니다. 부품 목록에 연수장치가 없는 모델에는 넣지 않습니다."),
    ]
    for head, body in items:
        text(d, (M + 20, yy), head, 15, GOLD, M + 120, bold=True)
        yy = para(d, (M + 110, yy), body, 14, (92, 68, 24), R - M - 128, 1.34)
        yy += 6
    y += 207

    d.rounded_rectangle([M, y, R, y + 74], radius=12, fill=GREY_BG)
    para(d, (M + 16, y + 10),
         "확인 순서: ① 내 모델 설명서 부품 목록에서 ‘연수 장치’를 찾는다 → ② 있으면 경도 키트로 물 경도를 재어 H 단계를 맞춘다 → ③ 없으면 소금은 사지 않는다. 흰 얼룩이 생기면 먼저 세제 양과 린스를 점검합니다(삼성).",
         14, (56, 58, 64), R - M - 32, 1.34)

    brand(d, H, "삼성 DW8000F · LG MFL71959121")
    out = os.path.join(IMG, "dw-fig-supplies.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ① 식기세척기 그림 4
def dw_care():
    H = 1140
    img, d, y = canvas(
        H, "식기세척기 · 청소",
        "필터는 한 달에 한 번,",
        "세척조는 구연산·식초로",
        "삼성 DW8000F 사용설명서(2026-01)와 LG DUE4 사용설명서(MFL71959121)의 관리 항목을 정리했습니다. 흐르는 물에 씻고 잘 말리는 것이 공통 원칙입니다.",
    )
    steps = [
        ("① 필터", "한 달에 한 번 이상(삼성). 하단 바구니를 빼고 Coarse(반시계) → Fine+Coarse → Micro 순서로 분리, 흐르는 물로 씻고 잘 말린 뒤 Micro부터 조립. 제대로 조립하지 않으면 세척력이 떨어집니다."),
        ("② 세척조", "내부를 비우고 구연산 또는 식초로. 삼성: 세제함에 구연산을 채우고 통살균 코스. LG: 식초 200~300mL를 그릇에 담아 통살균(P13). 식초를 직접 붓거나 과하게 쓰면 제품이 손상됩니다."),
        ("③ 노즐", "세척력이 떨어지거나 분사구가 막힌 것 같으면 분리해 청소합니다. 분리할 때 부러지지 않게 조심합니다(삼성)."),
        ("④ 고무 패킹", "문 앞의 고무 패킹은 분리하지 마세요. 분리하면 누수·고장의 원인이 됩니다(삼성). 닦기만 합니다."),
        ("⑤ 배수 모터", "5C 점검 코드가 뜨면 배수 모터에 이물이 낀 것입니다. 필터를 빼고 배수 모터 커버를 열어 펌프 날개의 이물을 제거합니다(삼성)."),
    ]
    for i, (head, body) in enumerate(steps):
        bg = BLUE_BG if i % 2 == 0 else GREY_BG
        d.rounded_rectangle([M, y, R, y + 88], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 18, BLUE if i % 2 == 0 else INK, M + 140, bold=True)
        para(d, (M + 130, y + 9), body, 14, (56, 58, 64), R - M - 150, 1.34)
        y += 96
    y += 4

    d.rounded_rectangle([M, y, R, y + 106], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "악취·필터 막힘을 줄이는 습관", 17, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "그릇의 음식물 덩어리·뼈·가시는 넣기 전에 털어내고, 뼈·과일 씨 같은 단단한 것은 필터의 배수 구멍을 막습니다(LG). 내부 악취는 식초를 채운 작은 그릇을 바구니에 놓고 통살균 코스를 돌립니다(삼성).",
         14, (34, 78, 70), R - M - 36, 1.34)
    y += 124

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "흰 얼룩·석회는 세제 양부터", 16, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "흰 얼룩이 남으면 세제 양을 줄이거나 린스를 씁니다. 그래도 남으면 구연산 청소를 합니다(삼성). 물에 녹은 칼슘·마그네슘의 석회 자국일 수 있으니 물 경도도 확인합니다(LG).",
         14, (110, 40, 30), R - M - 36, 1.34)

    brand(d, H, "삼성 DW8000F · LG MFL71959121")
    out = os.path.join(IMG, "dw-fig-care.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 램 그림 1
def ram_spec():
    H = 1180
    img, d, y = canvas(
        H, "메모리 · 세대별 한눈에",
        "DDR4·DDR5는 SODIMM 260·262핀,",
        "LPDDR5X는 온보드가 대부분",
        "표는 JEDEC·Intel·Kingston·Crucial 문서에서. LPDDR5X는 JEDEC JESD209-5B(2021-07-28)가 규정한 LPDDR5의 선택 확장으로 최대 8,533Mbps입니다.",
    )
    cols = [("DDR4", BLUE), ("DDR5", GREEN), ("LPDDR5X", PURPLE)]
    cw = (R - M - 132) // 3
    lw = 132
    # header
    text(d, (M + 4, y + 6), "", 14, SUB)
    for i, (name, col) in enumerate(cols):
        cx = M + lw + i * cw
        d.rounded_rectangle([cx, y, cx + cw - 6, y + 34], radius=8, fill=col)
        d.text((cx + (cw - 6) // 2, y + 17), name, font=f(18, True), fill=WHITE, anchor="mm")
    y += 42
    rows = [
        ("속도 (MT/s)", "2133 ~ 3200", "4800 ~ 9200", "LPDDR5 6400\nLPDDR5X 8533"),
        ("전압", "1.2V", "1.1V", "저전력 설계"),
        ("모듈", "SODIMM 260핀\nDIMM 288핀", "SODIMM 262핀\nDIMM 288핀", "온보드 납땜\n(보통)"),
        ("1모듈 대역폭", "3200 × 8B\n= 25.6GB/s", "5600 × 8B\n= 44.8GB/s", "8533 × 8B\n= 68.3GB/s"),
        ("채널 구조", "64비트 1채널", "32비트 2서브채널", "통합 메모리\n(64비트)"),
        ("ODECC", "없음", "있음(칩 내부)", "—"),
        ("업그레이드", "슬롯 교체", "슬롯 교체", "불가(대부분)"),
    ]
    rh = 66
    for ri, row in enumerate(rows):
        bg = GREY_BG if ri % 2 == 0 else PAPER
        d.rounded_rectangle([M, y, R, y + rh - 4], radius=8, fill=bg)
        text(d, (M + 8, y + 10), row[0], 14, INK, M + lw - 2, bold=True)
        for i in range(3):
            cx = M + lw + i * cw
            lines = row[i + 1].split("\n")
            yy = y + 8
            for ln in lines:
                col = cols[i][1]
                text(d, (cx + 6, yy), ln, 14, col if i == 2 else (44, 46, 52), cx + cw - 10, bold=(i == 2 or "핀" in ln))
                yy += 22
        y += rh
    y += 6

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "DDR4와 DDR5는 서로 꽂을 수 없습니다", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "핀 수(DIMM 288핀은 같지만 노치 위치가 다름, SODIMM 260 vs 262핀)와 전압(1.2V vs 1.1V)이 다릅니다. DDR5는 전원 관리 칩(PMIC)이 모듈에 올라갑니다(Crucial·Kingston).",
         14, (110, 40, 30), R - M - 36, 1.34)
    y += 110

    d.rounded_rectangle([M, y, R, y + 108], radius=12, fill=PURPLE_BG)
    text(d, (M + 18, y + 10), "LPDDR5X는 ‘느린 램’이 아니라 저전력·온보드입니다", 17, PURPLE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "LPDDR5 6400Mbps → LPDDR5X 8533Mbps(33% 향상), 64비트 기준 51.2 → 68.3GB/s. 다만 대부분 메인보드에 납땜돼 있어 나중에 용량을 늘릴 수 없습니다(LG 그램 AI 16은 16GB LPDDR5X 온보드, 교체·증설 불가).",
         14, (70, 48, 100), R - M - 36, 1.34)

    brand(d, H, "JEDEC · Intel · Kingston · Crucial")
    out = os.path.join(IMG, "ram-fig-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 램 그림 2
def ram_bandwidth():
    H = 1260
    img, d, y = canvas(
        H, "메모리 · 대역폭",
        "DDR4-3200 25.6GB/s,",
        "DDR5-6400 듀얼은 102.4GB/s",
        "대역폭(GB/s) = MT/s × 8바이트 ÷ 1,000 (64비트 1채널). 픽얼리 계산이며, Kingston 표의 ‘6400MT/s = 모듈당 51.2GB/s’와 같은 값입니다.",
    )
    rows = [
        ("DDR4-3200", "1채널", 25.6, BLUE),
        ("DDR5-4800", "1채널", 38.4, GREEN),
        ("DDR5-5600", "1채널", 44.8, GREEN),
        ("DDR5-6400", "1채널", 51.2, GREEN),
        ("LPDDR5X-8533", "64비트", 68.3, PURPLE),
    ]
    x0 = M + 160
    x1 = R - 96
    mx = 68.3
    text(d, (M, y), "모듈 1개", 15, SUB, x0, bold=True)
    y += 26
    for lab, subn, v, col in rows:
        text(d, (M, y - 1), lab, 16, INK, x0 - 8, bold=True)
        text(d, (M, y + 18), subn, 11, SUB, x0 - 8)
        bw = int((x1 - x0) * v / mx)
        d.rounded_rectangle([x0, y + 2, x0 + bw, y + 30], radius=9, fill=col)
        text(d, (x0 + bw + 8, y + 3), f"{v}GB/s", 16, col, R + 6, bold=True)
        y += 52
    y += 6

    text(d, (M, y), "같은 모듈을 2개 꽂으면(듀얼채널) 대역폭이 2배", 16, INK, R, bold=True)
    y += 28
    rows2 = [
        ("DDR4-3200 ×2", 51.2, BLUE),
        ("DDR5-5600 ×2", 89.6, GREEN),
        ("DDR5-6400 ×2", 102.4, GREEN),
    ]
    mx2 = 102.4
    for lab, v, col in rows2:
        text(d, (M, y - 1), lab, 16, INK, x0 - 8, bold=True)
        bw = int((x1 - x0) * v / mx2)
        d.rounded_rectangle([x0, y + 2, x0 + bw, y + 30], radius=9, fill=col)
        text(d, (x0 + bw + 8, y + 3), f"{v}GB/s", 16, col, R + 6, bold=True)
        y += 50
    y += 2

    d.rounded_rectangle([M, y, R, y + 98], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "듀얼채널 — 같은 램 2개가 128비트", 16, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "Kingston: 한 모듈(1채널)에 같은 모듈 하나를 더해 듀얼채널이 되면 대역폭이 사실상 2배가 됩니다. 네 개를 꽂아도 쿼드채널이 아니고, 2DPC(채널당 2개)에서는 속도가 내려갑니다 — 5600→4400(Core Ultra 2)·4000(Z790)·3600(AMD AM5).",
         14, (34, 78, 70), R - M - 36, 1.32)
    y += 116

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "CL 숫자만 보지 말고 나노초(ns)로", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "실제 지연 = 2000 ÷ MT/s × CL(픽얼리 계산). DDR4-3200 CL22 = 13.75ns, DDR5-4800 CL40 = 16.67ns, DDR5-5600 CL46 = 16.43ns, DDR5-6400 CL52 = 16.25ns. Crucial의 시스템 지연은 DDR4-3200 90.0ns vs DDR5-4800 92.8ns로 사실상 같습니다.",
         14, (52, 74, 104), R - M - 36, 1.32)
    y += 122

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "속도가 다르면 가장 느린 모듈에 맞춰집니다", 16, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "Intel: 호환되는 같은 속도를 쓰면 주파수는 그대로지만, 속도를 섞으면 보드가 지원하는 가장 낮은 주파수로 내려갑니다. Crucial: 시스템은 설치된 가장 느린 모듈 속도로 동작합니다.",
         14, (110, 40, 30), R - M - 36, 1.32)

    brand(d, H, "Kingston · Intel · Crucial · 픽얼리 계산")
    out = os.path.join(IMG, "ram-fig-bandwidth.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 램 그림 3
def ram_check():
    H = 1200
    img, d, y = canvas(
        H, "메모리 · 내 PC 확인",
        "작업 관리자 > 성능 > 메모리,",
        "속도·슬롯·폼팩터를 먼저",
        "업그레이드 전에 열어 볼 네 곳. Windows 11 한국어판 기준으로 성능 탭의 메모리 화면에 용량·속도·슬롯 사용·폼팩터가 함께 나옵니다.",
    )
    steps = [
        ("① 열기", "Ctrl+Shift+Esc → 성능 → 메모리. 오른쪽 위 총 용량, 아래쪽에 속도 / 슬롯 사용(예: 1 of 2) / 폼팩터(DIMM·SODIMM) / 하드웨어 예약이 보입니다."),
        ("② 슬롯", "‘슬롯 사용 1 of 2’면 빈 슬롯이 하나. ‘0 of 0’이거나 슬롯 항목이 없으면 메모리가 메인보드에 납땜된 온보드일 가능성이 큽니다."),
        ("③ 슬롯별 확인", "PowerShell: Get-CimInstance Win32_PhysicalMemory | Select DeviceLocator, @{n='GB';e={[math]::Round($_.Capacity/1GB)}}, Speed, ConfiguredClockSpeed — 슬롯 이름·용량·속도를 따로 봅니다."),
        ("④ 속도", "표시 속도가 라벨보다 낮으면 ①섞인 모듈 중 가장 느린 속도 ②CPU·보드 한계 ③XMP/EXPO 미설정(데스크톱) ④MHz와 MT/s 혼동(1600MHz = DDR4-3200)입니다."),
    ]
    for i, (head, body) in enumerate(steps):
        bg = BLUE_BG if i % 2 == 0 else GREY_BG
        d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 18, BLUE if i % 2 == 0 else INK, M + 150, bold=True)
        para(d, (M + 138, y + 9), body, 14, (56, 58, 64), R - M - 156, 1.34)
        y += 100
    y += 4

    # PowerShell box
    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=DARK)
    text(d, (M + 18, y + 10), "PowerShell에서 한 줄로 (예)", 14, (200, 205, 212), R - 30, bold=True)
    text(d, (M + 18, y + 36), "Get-CimInstance Win32_PhysicalMemory |", 14, (236, 230, 216), R - 20)
    text(d, (M + 18, y + 58), "  Select DeviceLocator, Capacity, Speed, ConfiguredClockSpeed", 14, (236, 230, 216), R - 20)
    para(d, (M + 18, y + 80), "ConfiguredClockSpeed가 실제 동작 속도입니다.", 13, (170, 176, 184), R - M - 36, 1.3)
    y += 122

    d.rounded_rectangle([M, y, R, y + 108], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "속도가 낮게 보이는 대표 이유", 16, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "DDR은 클럭마다 두 번 전송하므로 마케팅 숫자는 MT/s입니다(DDR4-3200을 1600MHz로 표시하기도 함). 작업 관리자가 펌웨어(SMBIOS) 값을 잘못 읽을 수도 있어, BIOS·PowerShell·Task Manager가 다르면 BIOS를 기준으로 봅니다.",
         14, (34, 78, 70), R - M - 36, 1.32)
    y += 126

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "최대 용량은 CPU·보드가 정합니다", 16, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "예: Intel Processor N95는 채널 1개·최대 16GB(DDR4 3200·DDR5 4800·LPDDR5 4800). 노트북은 제조사 설명서의 ‘최대 메모리’와 ‘슬롯 수’를 먼저 확인해야 합니다.",
         14, (110, 40, 30), R - M - 36, 1.32)

    brand(d, H, "Intel ARK · Kingston · Microsoft")
    out = os.path.join(IMG, "ram-fig-check.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ============================================================ ② 램 그림 4
def ram_pick():
    H = 1120
    img, d, y = canvas(
        H, "메모리 · 고르는 순서",
        "폼팩터·세대를 먼저 보고,",
        "용량과 짝을 정합니다",
        "램은 ‘빠른 것’보다 ‘내 기기에 맞는 것’이 먼저입니다. 아래 네 줄을 순서대로 확인하면 잘못 살 일이 줄어듭니다.",
    )
    blocks = [
        ("① 폼팩터·세대", BLUE, BLUE_BG,
         "데스크톱은 DIMM(288핀), 노트북은 SODIMM(260·262핀). DDR4·DDR5는 노치가 달라 서로 꽂히지 않습니다. 온보드(LPDDR5X 등)면 증설 자체가 불가능합니다."),
        ("② 용량", GREEN, GREEN_BG,
         "Windows 11 최소 4GB, Copilot+ PC는 16GB DDR5/LPDDR5 이상(256GB SSD·NPU 40 TOPS). 실사용은 8GB 문서·웹, 16GB 사무·탭 다수, 32GB 사진·영상·가상머신·로컬 AI가 기준선입니다."),
        ("③ 짝", PURPLE, PURPLE_BG,
         "같은 용량·속도 2개를 ‘킷’으로 사서 맞는 슬롯에 꽂으면 듀얼채널로 대역폭이 2배. 네 개를 꽂아도 쿼드채널이 아니고 2DPC에서 속도가 떨어집니다(Kingston)."),
        ("④ 확인", GOLD, GOLD_BG,
         "N95·GMKtec G3S는 채널 1개·최대 16GB에 8GB DDR4 SODIMM 1개. LG 그램 AI 16은 16GB LPDDR5X 온보드로 증설 불가. CPU ARK와 노트북 사양표가 기준입니다."),
    ]
    for head, col, bg, body in blocks:
        lines = wrap(d, body, 14, R - M - 176)
        h = 44 + 20 * len(lines) + 16
        d.rounded_rectangle([M, y, R, y + h], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 17, col, M + 168, bold=True)
        para(d, (M + 152, y + 10), body, 14, (56, 58, 64), R - M - 170, 1.34)
        y += h + 10
    y += 2

    d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=GREY_BG)
    text(d, (M + 18, y + 10), "램을 늘려도 저장 공간은 그대로", 16, INK, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "메모리(RAM)는 작업대이고 저장장치(SSD)는 창고입니다. 노트북이 느린 이유가 저장장치라면 램을 늘려도 해결되지 않습니다. M.2 슬롯·PCIe 세대·TLC/QLC·TBW는 SSD 고르는 법 글에서 봅니다.",
         14, (56, 58, 64), R - M - 36, 1.32)
    y += 122

    d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "사기 전 마지막 확인", 15, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 36),
         "① 작업 관리자 ‘슬롯 사용’ ② 제조사 최대 용량·속도 ③ 상품 페이지의 ‘SODIMM DDR5 262핀’ 표기 ④ 속도를 섞지 말고 같은 모듈 2개.",
         14, (110, 40, 30), R - M - 36, 1.32)

    brand(d, H, "Intel · Microsoft · Kingston · Crucial")
    out = os.path.join(IMG, "ram-fig-pick.png")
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

    if kind == "dw":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 28, by + 30), "1회 표준코스", 22, (226, 222, 214), bx + 490, bold=True)
        text(d, (bx + 28, by + 66), "0.624kWh · 14.9L", 40, PAPER, bx + 500, bold=True)
        rows = [("1단계 151.4원", "94원", GREEN), ("2단계 258.2원", "161원", GOLD), ("3단계 363.0원", "227원", ACCENT)]
        yy = by + 140
        for lab, val, col in rows:
            text(d, (bx + 28, yy), lab, 22, (206, 200, 190), bx + 380)
            text(d, (bx + 400, yy - 4), val, 30, col, bx + 508, bold=True)
            yy += 58
        d.line([(bx + 28, by + 330), (bx + 492, by + 330)], fill=(94, 98, 106), width=2)
        text(d, (bx + 28, by + 348), "물 14.9L = 18원", 24, BLUE, bx + 490, bold=True)
        text(d, (bx + 28, by + 386), "서울 1,230원/㎥ 기준", 19, (170, 176, 184), bx + 490)
        d.text((bx + 260, by + 462), "표준 하루 1회 · 3단계 = 월 7,345원", font=f(22, True), fill=(240, 150, 130), anchor="ma")
    elif kind == "ram":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        bars = [("DDR4-3200", 25.6, BLUE), ("DDR5-4800", 38.4, GREEN), ("DDR5-5600", 44.8, GREEN),
                ("DDR5-6400", 51.2, GREEN), ("LPDDR5X-8533", 68.3, PURPLE)]
        yy = by + 36
        for lab, v, col in bars:
            text(d, (bx + 24, yy), lab, 18, (226, 222, 214), bx + 190, bold=True)
            bw = int(210 * v / 68.3)
            d.rounded_rectangle([bx + 192, yy + 4, bx + 192 + bw, yy + 26], radius=8, fill=col)
            text(d, (bx + 192 + bw + 6, yy + 3), f"{v}", 15, col, bx + 516, bold=True)
            yy += 54
        d.line([(bx + 24, by + 320), (bx + 496, by + 320)], fill=(94, 98, 106), width=2)
        text(d, (bx + 24, by + 338), "같은 램 2개 = 듀얼채널 2배", 24, PAPER, bx + 500, bold=True)
        text(d, (bx + 24, by + 376), "DDR5-6400 ×2 = 102.4GB/s", 22, (240, 150, 130), bx + 500, bold=True)
        d.text((bx + 260, by + 452), "SODIMM 260핀 vs 262핀 · LPDDR5X 온보드", font=f(19), fill=(206, 200, 190), anchor="ma")
        d.text((bx + 260, by + 484), "단위 GB/s · 픽얼리 계산", font=f(17), fill=(150, 156, 164), anchor="ma")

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

    dw_cost()
    dw_compare()
    dw_supplies()
    dw_care()

    ram_spec()
    ram_bandwidth()
    ram_check()
    ram_pick()

    thumb("thumb-dw.png", "APPLIANCE · DISHWASHER CARE GUIDE", "1회 0.624kWh·14.9L,", "월 6,800원과 소금·린스",
          ["3단계 363원 → 1회 227원", "물 14.9L = 18원 (서울 1,230원/㎥)", "린스 쓰면 전기 20%↓ (소비자원)"],
          "식기세척기 전기·수도요금과 세제·린스·소금·필터 관리", accent=BLUE, kind="dw")
    thumb("thumb-ram.png", "PC · MEMORY UPGRADE GUIDE", "DDR4·DDR5·LPDDR5X,", "듀얼채널이면 대역폭 2배",
          ["DDR4-3200 25.6 · DDR5-5600 44.8GB/s", "SODIMM 260핀 vs 262핀", "LPDDR5X-8533 68.3GB/s · 온보드"],
          "노트북·PC 램 고르는 법 — DDR4·DDR5·LPDDR5X와 듀얼채널", accent=GREEN, kind="ram")

    og_card("og-dw.png", "구매 가이드 · 주방가전", "1회 0.624kWh·14.9L,", "월 6,800원과 소금·린스",
            "제휴 링크 없는 정보성 가이드 · 2026-12-25 기준",
            ["0.624kWh = 94~227원", "물 14.9L = 18원", "소금은 연수장치만"], accent=BLUE)
    og_card("og-ram.png", "구매 가이드 · PC 부품", "DDR4·DDR5·LPDDR5X,", "듀얼채널이면 대역폭 2배",
            "제휴 링크 없는 정보성 가이드 · 2026-12-25 기준",
            ["DDR4-3200 25.6GB/s", "DDR5-6400 듀얼 102.4GB/s", "LPDDR5X 68.3GB/s"], accent=GREEN)
