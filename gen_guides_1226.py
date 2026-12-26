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



# ============================================================ ① 인덕션·하이라이트·가스 비교
def ih_compare():
    H = 1000
    img, d, y = canvas(
        H, "조리기기 비교 · 열효율",
        "인덕션 75%·하이라이트 60%,",
        "가스 44%만 요리에 남습니다",
        "한국소비자원 2009년 시험: 물 2L를 20℃에서 100℃로 올리는 데 인덕션 215.4Wh, 하이라이트 274.1Wh, 가스 31.3L. 열효율은 투입한 열 중 용기에 전달된 비율입니다.",
    )
    rows = [
        ("인덕션", "자기장으로 용기 바닥을 직접 가열", 75, "215.4Wh", GREEN),
        ("하이라이트", "열선이 상판을 달군 뒤 전달", 60, "274.1Wh", GOLD),
        ("가스레인지", "불꽃 열을 용기에 직접 전달", 44, "31.3L", ACCENT),
    ]
    x0 = M + 190
    x1 = R - 120
    for name, desc, pct, use, col in rows:
        text(d, (M, y), name, 18, INK, x0 - 8, bold=True)
        text(d, (M, y + 23), desc, 12, SUB, x0 - 8)
        bw = int((x1 - x0) * pct / 100)
        d.rounded_rectangle([x0, y + 2, x1, y + 32], radius=10, fill=GREY_BG)
        d.rounded_rectangle([x0, y + 2, x0 + bw, y + 32], radius=10, fill=col)
        text(d, (x0 + bw + 8, y + 3), f"{pct}%", 20, col, R + 10, bold=True)
        text(d, (x0 + bw + 72, y + 8), f"버려지는 열 {100 - pct}%", 12, SUB, R + 10)
        text(d, (x0 + 10, y + 8), f"물 2L → {use}", 13, WHITE if pct > 50 else INK, x0 + bw - 6, bold=True)
        y += 78
    y += 4

    d.rounded_rectangle([M, y, R, y + 102], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "가열 속도 — 6L 물 (삼성 자체 실험, 2016)", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "인덕션 6분 30초 · 라디언트(하이라이트) 9분 · 가스레인지 10분 30초. KBS 실험(2013)의 물 1L도 인덕션 6분 30초, 하이라이트 9분, 가스 10분 30초였습니다. 인덕션의 이점은 요금보다 조리 시간에서 먼저 드러납니다.",
         14, (52, 74, 104), R - M - 36, 1.34)
    y += 120

    d.rounded_rectangle([M, y, R, y + 100], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "전기 안에서는 인덕션이 하이라이트보다 27% 적게 씁니다", 16, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "0.2154kWh ÷ 0.2741kWh = 0.79. 같은 물을 끓이는 전력량이 하이라이트의 79%입니다. 다만 가스와 비교하면 이야기가 달라집니다(다음 그림): 1단계에서는 거의 같고 2·3단계에서는 가스가 더 쌉니다.",
         14, (34, 78, 70), R - M - 36, 1.34)

    brand(d, H, "한국소비자원 2009 · 삼성 뉴스룸 2016")
    out = os.path.join(IMG, "ih-fig-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


def ih_cost():
    H = 1080
    img, d, y = canvas(
        H, "물 2L 한 번 끓이는 요금",
        "인덕션 33·56·78원,",
        "가스는 어느 단계든 33원",
        "한전 주택용 저압(2026-12): 1·2·3단계 마지막 1kWh 151.4·258.2·363.0원. 서울도시가스 주택용 22.5268원/MJ(부가세 별도, 2026-12-01), 평균열량 42.648MJ/㎥로 가스 31.3L=1.335MJ=33.1원. 픽얼리 계산.",
    )
    stages = [
        ("1단계 · 151.4원/kWh", [("인덕션", 32.6, GREEN), ("하이라이트", 41.5, GOLD), ("가스", 33.1, ACCENT)]),
        ("2단계 · 258.2원/kWh", [("인덕션", 55.6, GREEN), ("하이라이트", 70.8, GOLD), ("가스", 33.1, ACCENT)]),
        ("3단계 · 363.0원/kWh", [("인덕션", 78.2, GREEN), ("하이라이트", 99.5, GOLD), ("가스", 33.1, ACCENT)]),
    ]
    x0 = M + 104
    x1 = R - 86
    mx = 100.0
    for title, items in stages:
        text(d, (M, y), title, 16, INK, R, bold=True)
        y += 26
        for lab, won, col in items:
            text(d, (M + 6, y), lab, 15, col, x0 - 8, bold=True)
            bw = int((x1 - x0) * won / mx)
            d.rounded_rectangle([x0, y + 1, x0 + bw, y + 27], radius=8, fill=col)
            text(d, (x0 + bw + 8, y + 1), f"{won}원", 16, col, R + 10, bold=True)
            y += 40
        y += 14

    d.rounded_rectangle([M, y, R, y + 78], radius=12, fill=BLUE_BG)
    text(d, (M + 16, y + 9), "가스 계산 — 31.3L는 부피가 아니라 열량으로", 15, BLUE, R - 26, bold=True)
    para(d, (M + 16, y + 35),
         "0.0313㎥ × 42.648MJ/㎥ = 1.335MJ → × 22.5268원 = 30.1원 → 부가세 10% = 33.1원. 1kWh(3.6MJ)는 89.2원/kWh에 해당합니다.",
         13, (52, 74, 104), R - M - 32, 1.32)
    y += 94

    d.rounded_rectangle([M, y, R, y + 92], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "1단계는 거의 같고, 2·3단계는 가스가 더 쌉니다", 16, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "1단계 인덕션 32.6원 vs 가스 33.1원(차이 0.5원). 3단계 인덕션 78.2원은 가스의 2.4배입니다. \"인덕션이 무조건 싸다\"는 말은 이미 200kWh 이하로 쓰는 집에서만 맞습니다.",
         14, (34, 78, 70), R - M - 36, 1.34)

    brand(d, H, "한전 요금표 · 서울도시가스 · 소비자원")
    out = os.path.join(IMG, "ih-fig-cost.png")
    img.save(out, optimize=True)
    print(out, img.size)


def ih_month():
    H = 1080
    img, d, y = canvas(
        H, "한 달 요금 · 하루 30분 1.65kW",
        "1단계는 가스와 거의 같고,",
        "2·3단계는 가스가 1.7~2.4배 쌉니다",
        "인덕션 1.65kW × 0.5시간 × 30일 = 24.75kWh. 하이라이트는 열효율 75/60(1.25배), 가스는 75/44(1.70배)로 같은 열을 내는 입력을 환산했습니다(픽얼리 계산). 가스는 서울 주택용 22.5268원/MJ·42.648MJ/㎥·부가세 포함.",
    )
    stages = [
        ("1단계 · 151.4원/kWh", [("인덕션", 3747, GREEN), ("하이라이트", 4684, GOLD), ("가스", 3764, ACCENT)]),
        ("2단계 · 258.2원/kWh", [("인덕션", 6390, GREEN), ("하이라이트", 7988, GOLD), ("가스", 3764, ACCENT)]),
        ("3단계 · 363.0원/kWh", [("인덕션", 8984, GREEN), ("하이라이트", 11230, GOLD), ("가스", 3764, ACCENT)]),
    ]
    x0 = M + 104
    x1 = R - 110
    mx = 11500.0
    for title, items in stages:
        text(d, (M, y), title, 16, INK, R, bold=True)
        y += 26
        for lab, won, col in items:
            text(d, (M + 6, y), lab, 15, col, x0 - 8, bold=True)
            bw = int((x1 - x0) * won / mx)
            d.rounded_rectangle([x0, y + 1, x0 + bw, y + 27], radius=8, fill=col)
            text(d, (x0 + bw + 8, y + 1), f"{won:,}원", 16, col, R + 10, bold=True)
            y += 40
        y += 12

    d.rounded_rectangle([M, y, R, y + 102], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "같은 조리, 다른 요금", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "1단계: 인덕션 3,747원 ≈ 가스 3,764원(차이 17원). 2단계: 인덕션 6,390원(+70%). 3단계: 인덕션 8,984원(+139%). 하이라이트는 인덕션보다 25% 더 듭니다. 400kWh 문턱에서 기본요금도 1,600→7,300원으로 오릅니다.",
         14, (52, 74, 104), R - M - 36, 1.34)
    y += 120

    d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "기본요금·슈퍼유저", 15, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 36),
         "기본요금(910·1,600·7,300원)은 집 전체 사용량에 한 번 붙습니다. 12~2월 1,000kWh 초과분에는 슈퍼유저요금 736.2원/kWh(부가세·기금 반영 847.5원/kWh)가 따로 붙습니다.",
         13, (110, 40, 30), R - M - 36, 1.32)

    brand(d, H, "한전 · 서울도시가스 · 픽얼리 계산")
    out = os.path.join(IMG, "ih-fig-month.png")
    img.save(out, optimize=True)
    print(out, img.size)


def ih_pot():
    H = 1120
    img, d, y = canvas(
        H, "인덕션 냄비 조건",
        "자석이 붙는 바닥 전체가",
        "화구 최소 지름을 넘어야 합니다",
        "LG전자 스토리·삼성전자서비스 안내와 제품 사용설명서. 화구별 기준은 모델마다 다르므로 내 모델 설명서를 우선합니다.",
    )
    d.rounded_rectangle([M, y, R, y + 150], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "① 자석 테스트 — 붙는지, 어디까지 붙는지", 17, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "냄비를 뒤집어 자석을 바닥 중앙과 가장자리 여러 곳에 대 봅니다. 바닥에 얇은 자성체를 붙인 용기는 자성이 약해 작동하지 않거나 열이 잘 전달되지 않을 수 있습니다(삼성). 용기 제조사가 IH·인덕션용으로 보증한 용기만 쓰고, 냄비 입구가 아니라 자석이 붙는 원의 지름을 잽니다.",
         14, (52, 74, 104), R - M - 36, 1.34)
    y += 166

    d.rounded_rectangle([M, y, R, y + 196], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "② 화구별 최소·권장 지름 (자성 바닥 기준)", 17, GREEN, R - 30, bold=True)
    yy = y + 44
    rows = [
        ("LG BEI3 계열", "대버너 19~22cm · 중버너 16~18cm · 소버너 14~15cm"),
        ("LG 1구 HEI1B·V", "210mm 버너에 14.5~22cm (14.5cm 미만 사용 불가)"),
        ("삼성 NZ63B4026AK", "280mm화구 18cm · 180mm 14cm · 145mm 10cm (권장 14~24cm)"),
        ("삼성 1구 NZ31DG200CFK", "12~24cm (최소 12cm)"),
    ]
    for head, body in rows:
        text(d, (M + 20, yy), head, 14, GREEN, M + 210, bold=True)
        text(d, (M + 210, yy), body, 14, (34, 78, 70), R - 16)
        yy += 34
    y += 214

    d.rounded_rectangle([M, y, R, y + 136], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "③ 인덕션에 쓸 수 없는 냄비", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 40),
         "알루미늄·구리·내열유리·일반 유리·도기·세라믹 뚝배기·직화구이 냄비·IH 표시 없는 스테인리스(LG). 바닥이 둥글거나 휘었거나 다리·요철이 있는 냄비도 쓰지 않습니다. 스테인리스라는 이름만으로 호환된다고 보면 안 됩니다.",
         14, (110, 40, 30), R - M - 36, 1.34)
    y += 154

    d.rounded_rectangle([M, y, R, y + 112], radius=12, fill=GOLD_BG)
    text(d, (M + 18, y + 10), "④ 가열 효율 시험 — LG 지수 9~10, 삼성 80% 이상", 16, GOLD, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "LG 용기가열지수: 0~4 사용 미권장 · 5~8 저효율 · 9~10 고효율. 삼성 용기 가열 효율 시험 모드: 효율 80% 이상이면 적합. 기기마다 표시 방법이 다르니 설명서를 봅니다.",
         14, (92, 68, 24), R - M - 36, 1.34)

    brand(d, H, "LG전자 · 삼성전자서비스 · 모델 설명서")
    out = os.path.join(IMG, "ih-fig-pot.png")
    img.save(out, optimize=True)
    print(out, img.size)



# ============================================================ ② 멀티탭 정격
def mt_rating():
    H = 900
    img, d, y = canvas(
        H, "멀티탭·콘센트 정격",
        "16A 250V는 4,000W가 아니라",
        "220V에서 3,520W, 80%는 2,816W",
        "허용 전력(W) = 전압(V) × 전류(A). 한국전기연구원·한국전기안전공사는 허용용량의 80% 이내 사용을 권장합니다. 아래 220V 기준.",
    )
    rows = [
        ("10A 멀티탭", 2200, 1760, BLUE),
        ("15A 멀티탭·콘센트", 3300, 2640, GREEN),
        ("16A 멀티탭·콘센트", 3520, 2816, ACCENT),
        ("20A 분기 차단기", 4400, 3520, GOLD),
    ]
    x0 = M + 190
    x1 = R - 140
    mx = 4400.0
    text(d, (M, y), "정격", 14, SUB, x0 - 8, bold=True)
    text(d, (M + 190, y), "색 = 80% 안전선 / 옅은 칸 = 정격 한계(80~100%)", 12, SUB, R + 10)
    y += 26
    for name, full, safe, col in rows:
        text(d, (M, y + 2), name, 16, INK, x0 - 8, bold=True)
        text(d, (M, y + 24), f"정격 {full:,}W · 80% {safe:,}W", 12, SUB, x0 - 8)
        bw = int((x1 - x0) * full / mx)
        sw = int((x1 - x0) * safe / mx)
        d.rounded_rectangle([x0, y + 2, x0 + bw, y + 32], radius=9, fill=WARM_BG, outline=col, width=2)
        d.rounded_rectangle([x0, y + 2, x0 + sw, y + 32], radius=9, fill=col)
        text(d, (x0 + bw + 8, y + 6), f"80% {safe:,}W", 14, col, R + 10, bold=True)
        text(d, (x0 + 8, y + 7), f"{full:,}W", 13, WHITE if col != GOLD else INK, x0 + sw - 4, bold=True)
        y += 62
    y += 2

    d.rounded_rectangle([M, y, R, y + 100], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "250V 표기와 220V 실제 전압", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "멀티탭 뒷면의 \"16A 250V\"는 250V에서 4,000W입니다. 한국 가정 전압 220V에서는 16A × 220V = 3,520W이고, LG전자 인덕션 설명서도 3,520W 이상 고용량 멀티탭을 기준으로 적습니다.",
         14, (52, 74, 104), R - M - 36, 1.34)
    y += 118

    d.rounded_rectangle([M, y, R, y + 86], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "계산식", 15, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 36),
         "허용 전력 = V × A → 안전선 = 허용 전력 × 0.8. 16A: 3,520W → 2,816W(12.8A). 10A: 2,200W → 1,760W(8A). 15A: 3,300W → 2,640W(12A).",
         14, (34, 78, 70), R - M - 36, 1.32)

    brand(d, H, "한국전기연구원 · 한국전기안전공사 · KEC")
    out = os.path.join(IMG, "mt-fig-rating.png")
    img.save(out, optimize=True)
    print(out, img.size)


def mt_gap():
    H = 920
    img, d, y = canvas(
        H, "차단기와 멀티탭의 틈",
        "20A 차단기는 16A를 넘어도",
        "아직 버팁니다",
        "한국화재보험협회 웹진 113호(2025-10): 멀티탭 정격전류는 보통 16A, 분전반 전열 분기 차단기는 20A라 16A를 초과하는 과부하에도 차단기가 차단되지 않는다.",
    )
    ax0 = M + 10
    ax1 = R - 10
    mx = 30.0
    def X(a):
        return int(ax0 + (ax1 - ax0) * a / mx)
    d.rounded_rectangle([ax0, y + 70, ax1, y + 110], radius=10, fill=GREY_BG)
    segs = [(0, 12.8, GREEN, "안전 80%"), (12.8, 16, GOLD, "여유 없음"), (16, 20, ACCENT, "틈"), (20, 29, BLUE, "차단기 동작(1.45배)")]
    for a, b, col, lab in segs:
        d.rectangle([X(a), y + 70, X(b), y + 110], fill=col)
        text(d, (X(a) + 4, y + 80), lab, 12, WHITE if col != GOLD else INK, X(b) - 4, bold=True)
        text(d, (X(a) + 2, y + 46), f"{a:g}A", 12, col, X(b) + 30, bold=True)
    text(d, (X(12.8) + 2, y + 120), "2,816W", 12, GREEN, X(16) + 10)
    text(d, (X(16) + 4, y + 120), "3,520W", 12, ACCENT, X(20) + 30)
    text(d, (X(20) + 4, y + 120), "4,400W", 12, BLUE, X(29) + 30)
    text(d, (X(29) - 30, y + 46), "29A", 12, BLUE, R)
    text(d, (X(16) - 4, y + 142), "16~20A(3,520~4,400W): 정격 초과인데 차단기는 안 내려감", 13, ACCENT, R, bold=True)
    y += 168

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "16~20A 구간(3,520~4,400W)에서 무슨 일이 있나", 17, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 42),
         "멀티탭 내부 전선과 접촉부에서 열이 쌓이는데 분전반 차단기는 차단되지 않습니다. KEC 212.4.1은 부하전류 ≤ 차단기 정격 ≤ 전선 허용전류를 요구하고, 63A 이하 과전류 차단기는 정격의 1.13배에서 60분간 동작하지 않고 1.45배에서 동작합니다(표 212.3-4). 20A 차단기는 22.6A까지 한 시간 가까이 버팁니다.",
         14, (110, 40, 30), R - M - 36, 1.34)
    y += 136

    d.rounded_rectangle([M, y, R, y + 102], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "기대야 할 것은 멀티탭 자체의 보호장치", 16, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "KS C 8305는 4구 이상 멀티콘센트에 퓨즈·차단기 같은 수동 복귀형 과부하 보호장치를 붙이도록 규정합니다(한국화재보험협회 인용). 뒷면의 16A 250V 표기와 과부하 차단 기능을 함께 확인합니다.",
         14, (34, 78, 70), R - M - 36, 1.34)
    y += 120

    d.rounded_rectangle([M, y, R, y + 102], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "전선 굵기 — 2.5㎟가 최소", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "KEC 231.3.1: 저압 옥내배선은 2.5㎟ 이상 연동선. KEC 232.5(KS C IEC 60364-5-52 부속서 B, 30℃·1회로): IV 2.5㎟ 전선관 단상 24A, HFIX 2.5㎟ 31A. 1.5㎟는 17.5A/23A이며 옥내배선 최소 굵기에 못 미칩니다.",
         14, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "한국화재보험협회 · KEC · KS C 8305")
    out = os.path.join(IMG, "mt-fig-gap.png")
    img.save(out, optimize=True)
    print(out, img.size)


def mt_appliances():
    H = 1120
    img, d, y = canvas(
        H, "고용량 가전 정격",
        "인덕션 3,400W·전기주전자 2,000W,",
        "에어프라이어 1,500W·전자레인지 1.1kW",
        "제조사 사용설명서·공식 사양·상품정보 고시에서 확인한 정격 소비전력(W). 같은 종류라도 모델마다 다르므로 내 제품 라벨을 봅니다. 전자레인지의 '출력 700W'는 소비전력이 아닙니다.",
    )
    rows = [
        ("인덕션 3구 (LG BEI3)", 3400, ACCENT),
        ("에어컨 (일반값)", 3000, ACCENT),
        ("드럼세탁기 (일반값)", 2200, GOLD),
        ("전기히터·온풍기 2kW", 2000, GOLD),
        ("전기주전자 (신일 SEP-LG15G)", 2000, GOLD),
        ("헤어드라이어 (유닉스 UN-A3020)", 1800, GOLD),
        ("에어프라이어 (필립스 NA229)", 1500, BLUE),
        ("전자레인지 (삼성 MJ25R4000AT)", 1550, BLUE),
        ("전자레인지 (삼성 MS23K3513AK)", 1100, BLUE),
    ]
    x0 = M + 300
    x1 = R - 100
    mx = 3400.0
    mx_line = int(x0 + (x1 - x0) * 2816 / mx)
    top = y
    for lab, w, col in rows:
        text(d, (M, y + 3), lab, 14, INK, x0 - 8, bold=True)
        bw = int((x1 - x0) * w / mx)
        d.rounded_rectangle([x0, y + 2, x0 + bw, y + 30], radius=8, fill=col)
        text(d, (x0 + bw + 8, y + 4), f"{w:,}W", 14, col, R + 10, bold=True)
        y += 50
    d.line([(mx_line, top), (mx_line, y - 8)], fill=ACCENT, width=2)
    d.text((mx_line - 6, top - 14), "16A 안전선 2,816W", font=f(12, True), fill=ACCENT, anchor="ra")
    y += 8

    d.rounded_rectangle([M, y, R, y + 118], radius=12, fill=WARM_BG)
    text(d, (M + 18, y + 10), "소비전력과 출력은 다릅니다", 16, ACCENT, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "전자레인지 23L 삼성 MS23K3513AK는 소비전력 1,100W·고주파 출력 700W, MS23M4023AG는 1,450W·출력 1,000W, MJ25R4000AT는 1,550W·출력 1,000W입니다. 전기 사용량은 소비전력으로 계산합니다.",
         14, (110, 40, 30), R - M - 36, 1.34)
    y += 136

    d.rounded_rectangle([M, y, R, y + 100], radius=12, fill=GREEN_BG)
    text(d, (M + 18, y + 10), "벽 콘센트에 단독으로 꽂을 기기", 16, GREEN, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "한국전기안전공사·한국전기연구원: 전열기구·냉난방기기·대형 가전은 멀티탭보다 벽 콘센트에 직접. 16A 선(2,816W)을 넘는 인덕션 3,400W는 220V·16A 전용 콘센트 단독이 원칙입니다(LG 설명서).",
         14, (34, 78, 70), R - M - 36, 1.34)

    brand(d, H, "LG · 삼성 · 필립스 · 한국전기안전공사")
    out = os.path.join(IMG, "mt-fig-appliances.png")
    img.save(out, optimize=True)
    print(out, img.size)


def mt_examples():
    H = 1040
    img, d, y = canvas(
        H, "조합 계산",
        "히터+전자레인지+에어프라이어",
        "= 4,600W · 20.9A",
        "220V, 소비전력 합계 ÷ 220 = 전류(A). 16A 멀티탭 정격 3,520W·안전선 2,816W, 10A 정격 2,200W·안전선 1,760W. 픽얼리 계산.",
    )
    cases = [
        ("① 히터 2,000 + 전자레인지 1,100 + 에어프라이어 1,500", "4,600W", "20.9A", "16A 초과 · 20A 차단기 경계", ACCENT, WARM_BG),
        ("② 에어프라이어 1,500 + 전기주전자 2,000", "3,500W", "15.9A", "16A 안이지만 80%(2,816W) 초과", GOLD, GOLD_BG),
        ("③ 전자레인지 1,100 + 전기주전자 1,500", "2,600W", "11.8A", "80% 안 (2,816W 이하)", GREEN, GREEN_BG),
        ("④ 10A 멀티탭: 에어프라이어 1,500 + 헤어드라이어 1,800", "3,300W", "15.0A", "10A 정격의 150% · 안전선 1,760W 초과", ACCENT, WARM_BG),
        ("⑤ TV 150 + 공유기 15 + 노트북 65 + 폰 20 + 스탠드 10", "260W", "1.2A", "여유 (80%의 9%)", GREEN, GREEN_BG),
    ]
    for head, watt, amp, verdict, col, bg in cases:
        d.rounded_rectangle([M, y, R, y + 104], radius=12, fill=bg)
        text(d, (M + 16, y + 10), head, 14, INK, R - 150, bold=True)
        text(d, (R - 142, y + 8), watt, 18, col, R - 66, bold=True)
        text(d, (R - 60, y + 12), amp, 14, col, R - 4, bold=True)
        text(d, (M + 16, y + 40), verdict, 15, col, R - 16, bold=True)
        y += 112
    y += 2

    d.rounded_rectangle([M, y, R, y + 100], radius=12, fill=BLUE_BG)
    text(d, (M + 18, y + 10), "결론 — 16A 멀티탭에 전열기구 두 개는 이미 위험권", 16, BLUE, R - 30, bold=True)
    para(d, (M + 18, y + 38),
         "②처럼 16A 정격 안이어도 80% 선(2,816W)을 넘으면 여유가 없습니다. 10A 멀티탭은 소형 가전 전용입니다. 안전한 조합은 전열기구 하나만 꽂는 것입니다.",
         14, (52, 74, 104), R - M - 36, 1.34)

    brand(d, H, "픽얼리 계산 · 220V 기준")
    out = os.path.join(IMG, "mt-fig-examples.png")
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

    elif kind == "ih":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "물 2L 한 번 · 열효율", 21, (226, 222, 214), bx + 496, bold=True)
        rows = [("인덕션 75%", 75, "215.4Wh", GREEN), ("하이라이트 60%", 60, "274.1Wh", GOLD), ("가스 44%", 44, "31.3L", ACCENT)]
        yy = by + 84
        for lab, pct, use, col in rows:
            text(d, (bx + 26, yy), lab, 19, (226, 222, 214), bx + 240, bold=True)
            bw = int(260 * pct / 100)
            d.rounded_rectangle([bx + 240, yy + 4, bx + 240 + bw, yy + 26], radius=8, fill=col)
            text(d, (bx + 468, yy + 3), f"{pct}%", 18, col, bx + 512, bold=True)
            yy += 58
        d.line([(bx + 26, by + 268), (bx + 494, by + 268)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 284), "2L 요금: 인덕션 33·56·78원", 21, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 320), "가스 33원 (누진 1·2·3단계)", 21, (240, 150, 130), bx + 500, bold=True)
        text(d, (bx + 26, by + 372), "냄비: 자석 + 바닥 지름", 19, (206, 200, 190), bx + 500)
        text(d, (bx + 26, by + 404), "콘센트: 220V·16A 단독", 19, (206, 200, 190), bx + 500)
        d.text((bx + 260, by + 470), "전기레인지 구매 가이드 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")
    elif kind == "mt":
        bx, by = 1000, 150
        d.rounded_rectangle([bx, by, bx + 520, by + 520], radius=28, fill=(30, 34, 40), outline=(110, 116, 126), width=4)
        text(d, (bx + 26, by + 26), "멀티탭 16A 250V", 21, (226, 222, 214), bx + 496, bold=True)
        text(d, (bx + 26, by + 64), "220V → 3,520W", 34, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 110), "80% 안전선 2,816W", 26, (240, 150, 130), bx + 500, bold=True)
        bw0, bw1 = bx + 28, bx + 492
        sw = int((bw1 - bw0) * 2816 / 3520)
        d.rounded_rectangle([bw0, by + 170, bw1, by + 208], radius=10, fill=(66, 44, 40), outline=ACCENT, width=2)
        d.rounded_rectangle([bw0, by + 170, bw0 + sw, by + 208], radius=10, fill=ACCENT)
        text(d, (bw0 + 8, by + 178), "2,816W", 16, WHITE, bw0 + sw - 2, bold=True)
        text(d, (bw1 - 92, by + 178), "3,520W", 14, (240, 150, 130), bw1 - 4, bold=True)
        rows2 = [("10A 멀티탭", "2,200W · 80% 1,760W", BLUE), ("16A 멀티탭", "3,520W · 80% 2,816W", ACCENT), ("20A 차단기", "4,400W · 16~20A는 안 내려감", GOLD)]
        yy = by + 236
        for lab, val, col in rows2:
            text(d, (bx + 26, yy), lab, 18, col, bx + 170, bold=True)
            text(d, (bx + 172, yy), val, 17, (226, 222, 214), bx + 500)
            yy += 44
        d.line([(bx + 26, by + 382), (bx + 494, by + 382)], fill=(94, 98, 106), width=2)
        text(d, (bx + 26, by + 398), "히터+전자레인지+에어프라이어", 19, PAPER, bx + 500, bold=True)
        text(d, (bx + 26, by + 428), "= 4,600W · 20.9A (16A 초과)", 19, (240, 150, 130), bx + 500, bold=True)
        d.text((bx + 260, by + 478), "멀티탭·전선 안전 가이드 · 2026-12", font=f(17), fill=(150, 156, 164), anchor="ma")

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
    ih_compare()
    ih_cost()
    ih_month()
    ih_pot()
    mt_rating()
    mt_gap()
    mt_appliances()
    mt_examples()

    thumb("thumb-ih.png", "APPLIANCE · COOKING COST GUIDE", "인덕션 75%·가스 44%,", "3단계면 가스가 더 쌉니다",
          ["물 2L: 인덕션 33·56·78원 vs 가스 33원", "인덕션 냄비: 자석 + 바닥 지름", "220V·16A 전용 콘센트 단독"],
          "인덕션·하이라이트·가스레인지 — 전기요금과 냄비 호환", accent=GREEN, kind="ih")
    thumb("thumb-mt.png", "HOME · MULTI-TAP SAFETY GUIDE", "16A 멀티탭은 3,520W,", "안전선은 2,816W",
          ["10A 2,200W · 80% 1,760W", "20A 차단기는 16~20A에서 안 내려감", "히터+전자레인지+에어프라이어 = 20.9A"],
          "멀티탭 16A·10A — 3,520W 과부하 계산과 안전 사용", accent=ACCENT, kind="mt")

    og_card("og-ih.png", "구매 가이드 · 주방 조리기기", "인덕션 75%·가스 44%,", "3단계면 가스가 더 쌉니다",
            "제휴 링크 없는 정보성 가이드 · 2026-12-26 기준",
            ["물 2L 인덕션 33·56·78원", "가스 33원 · 서울 22.5268원/MJ", "냄비는 자석·바닥 지름"], accent=GREEN)
    og_card("og-mt.png", "구매 가이드 · 전기 안전", "16A 멀티탭은 3,520W,", "안전선은 2,816W",
            "제휴 링크 없는 정보성 가이드 · 2026-12-26 기준",
            ["10A 2,200W · 80% 1,760W", "20A 차단기와 16A 멀티탭의 틈", "4,600W = 20.9A"], accent=ACCENT)
