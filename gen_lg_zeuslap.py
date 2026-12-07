#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-07 두 편의 도해·썸네일·OG 카드.

1) LG 퓨리케어 프리미엄 가습기 HW300BBB (쿠팡)
2) ZEUSLAP P16K 16인치 2.5K 144Hz 휴대용 모니터 (알리)
"""
import os

from PIL import Image

import gen_nabien_baseus as G
from gen_nabien_baseus import (
    BOLD, CARD, COBALT, COBALT_D, CORAL, GOOD, GOOD_BG, INK, LINE, M, PAPER, R,
    SUB, TINT, WARN, WARN_BG, brand, canvas, f, para, stat_row, text, thumb, og,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")
SHOTS = "/workspace/browser"


def photos():
    for src, dst, w in (
        ("lg-humidifier-2026-12-07-101404-1.png", "lg-puricare-humidifier.jpg", 555),
        ("zeuslap-photo-2026-12-07-101421.png", "zeuslap-p16k.jpg", 414),
    ):
        im = Image.open(os.path.join(SHOTS, src)).convert("RGB")
        out = os.path.join(IMG, dst)
        im.save(out, quality=94, optimize=True)
        print(out, im.size)


# ---------------------------------------------------------------- 1-A LG 가격
def lg_price():
    H = 1380
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · LG 퓨리케어 프리미엄 가습기 HW300BBB", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "50만 원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "22만 1,200원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 7일 오전, 쿠팡 상품 페이지에서 직접 확인", 23, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가 · 라이트블루 · 3.6L", 22, SUB)
    sw = text(d, (M + 30, y + 56), "500,000원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "55% 할인", 24, COBALT, bold=True)
    text(d, (M + 30, y + 150), "무료배송 · 내일(화) 12/8 도착", 20, SUB)
    text(d, (M + 30, y + 184), "상품평 459건 · 판매자 (주)컴퓨존 94%", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "221,200원", font=f(64, True), fill=GOOD)
    text(d, (M + 472, y + 140), "−278,800원 (55%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 180), "카드 조건 없이 붙은 값", 20, SUB)

    text(d, (M, y + 268), "판매자 3곳 — 가장 싼 곳이 가장 빨리 옵니다", 25, INK, R, bold=True)
    by = y + 310
    d.rounded_rectangle([M, by, R, by + 232], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("(주)컴퓨존", "221,200원", "내일(화) 도착 · 94%", GOOD),
        ("주식회사 트윈스몰", "229,000원", "3~5일 후 · 82%", INK),
        ("(주)우리홈쇼핑(롯데아이몰)", "248,530원", "3~5일 후 · 94%", INK),
    ]
    ry = by + 24
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 430, ry), b, font=f(23, True), fill=col, anchor="ra")
        text(d, (M + 460, ry + 2), c, 20, SUB, R - 24)
        ry += 56
    text(d, (M + 6, by + 196), "최저가와 최고가 차이 27,330원 — 같은 상품, 같은 색상입니다", 19, COBALT_D, R - 24)

    cy = by + 264
    d.rounded_rectangle([M, cy, R, cy + 128], radius=12, fill=WARN_BG)
    text(d, (M + 24, cy + 16), "결제 전에 한 번만 — 같은 색 이름의 다른 옵션", 21, WARN, bold=True)
    para(d, (M + 24, cy + 52), "같은 '라이트 블루'로 +87,800원(309,000원) 옵션이 함께 걸려 있습니다. 221,200원짜리를 골랐는지 결제 화면에서 확인하십시오.", 19, INK, R - 48, 1.35, tag="warn")

    fy = cy + 156
    para(d, (M, fy), "정가 50만 원은 LG전자의 소비자가입니다. 2015년 출시 모델이 지금도 이 값에 팔린다는 점은 5장에서 따로 다룹니다.", 20, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "쿠팡 상품 페이지 · 쿠팡 파트너스 (2026-12-07)", COBALT)
    out = os.path.join(IMG, "lg-puricare-humidifier-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-B LG 사양
def lg_spec():
    H = 1230
    img, d = canvas(H)
    text(d, (M, 56), "LG 퓨리케어 프리미엄 가습기 HW300BBB", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "22만 원에", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "들어온 것", 50, INK, R + 40, bold=True)

    stat_row(d, 236, [("3.6L", "물통 용량"), ("9W", "소비전력(강)"), ("22㎡", "사용면적 · 약 6.6평"), ("2015.10", "출시년월")])

    cols = [
        ("이 값에 들어온 것", GOOD, GOOD_BG, [
            "자연기화식(에어워셔) — 물을 끓이지 않음",
            "디스크에 묻은 물이 팬 바람에 증발",
            "백분 없음 · 화상 없음 · 공기청정기 영향 없음",
            "9W × 24시간 = 0.22kWh (하루 35원 계산)",
            "위에서 붓는 상부 급수 · 타이머",
            "정격 220V · 제조국 한국 · LG A/S",
        ]),
        ("확인할 것", WARN, WARN_BG, [
            "2015년 10월 출시 — 재고 모델",
            "생산년도는 판매자도 확답 못 함",
            "22㎡ — 거실 하나에는 모자람",
            "3.6L 채우면 무겁고 손잡이 없음",
            "디스크 세척이 사실상 유일한 관리",
            "2~3단은 소음 · 팬이 노출됨",
        ]),
    ]
    cy = 384
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 372], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 28), head, 26, col, x + cw2 - 20, bold=True)
        iy = cy + 84
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 20, INK, cw2 - 74, 1.32, tag=it) + 14

    ty = cy + 398
    text(d, (M, ty), "9W가 뜻하는 것", 24, INK, R, bold=True)
    d.rounded_rectangle([M, ty + 42, R, ty + 250], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("하루 24시간 최대 출력", "0.22kWh", "9W × 24h"),
        ("한 달(30일) 환산", "6.5kWh", "약 1,040원 (160원/kWh 계산)"),
        ("가열식과 비교", "수백 W", "물을 끓여 증기를 만드는 방식"),
    ]
    ry = ty + 62
    for a, b, c in rows:
        text(d, (M + 26, ry + 8), a, 21, SUB, bold=True)
        text(d, (M + 400, ry), b, 24, INK, 640, bold=True)
        text(d, (M + 400, ry + 32), c, 18, SUB, R - 30)
        ry += 64

    fy = ty + 268
    para(d, (M, fy), "값은 '습도가 얼마나 빨리 오르는가'가 아니라 '관리 항목이 몇 개인가'에 붙어 있습니다. 이 제품은 그 항목이 디스크 하나입니다.", 20, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "쿠팡 상품 페이지 · 쿠팡 파트너스 (2026-12-07)", COBALT)
    out = os.path.join(IMG, "lg-puricare-humidifier-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-C 가습 방식
def humidifier_types():
    H = 960
    img, d = canvas(H)
    text(d, (M, 56), "가습기 세 가지 방식", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "끓이는 것과", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "뿜는 것과 말리는 것", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "이 제품은 세 번째 — 물이 디스크에서 증발하는 자연기화식입니다", 22, SUB, R)

    boxes = [
        ("자연기화식 · 이 제품", GOOD, GOOD_BG,
         ["디스크에 묻은 물이 팬 바람에 증발",
          "백분 없음 · 화상 없음 · 9W",
          "수돗물 그대로 사용 가능",
          "느림 · 디스크 세척 필요"]),
        ("가열식", INK, TINT,
         ["물을 100℃로 끓여 증기",
          "끓여서 살균 · 빠름",
          "전력 큼 · 뜨거움",
          "물때(석회) 청소"]),
        ("초음파식", INK, TINT,
         ["진동으로 물을 잘게 부숴 분사",
          "값이 싸고 즉시 분사",
          "백분(미네랄) · 입자가 큼",
          "주변 가구에 물기"]),
    ]
    cy = 296
    cw = (R - M - 2 * 24) // 3
    for i, (head, col, bg, items) in enumerate(boxes):
        x = M + i * (cw + 24)
        d.rounded_rectangle([x, cy, x + cw, cy + 306], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw, cy + 8], fill=col)
        iy = para(d, (x + 22, cy + 30), head, 23, col, cw - 40, 1.3, bold=True, tag=head) + 18
        for it in items:
            d.ellipse([x + 24, iy + 9, x + 33, iy + 18], fill=col)
            iy = para(d, (x + 44, iy), it, 19, INK, cw - 66, 1.3, tag=it) + 12

    ty = cy + 330
    d.rounded_rectangle([M, ty, R, ty + 232], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 26, ty + 20), "같은 날 쿠팡에서 본 가격대", 22, INK, R - 26, bold=True)
    rows = [
        ("자연기화 LG HW300BBB (이 글)", "221,200원", "459건"),
        ("자연기화 cuore CHD-EH10W", "167,370원", "5 (185건)"),
        ("복합식 풀라스 FL-HF5000", "139,780원", "5 (1,127건)"),
        ("초음파 한경희 GF-HAD1571", "99,900원", "5 (170건)"),
    ]
    ry = ty + 66
    for a, b, c in rows:
        text(d, (M + 26, ry), a, 20, INK, 620)
        d.text((M + 640, ry), b, font=f(21, True), fill=INK, anchor="ra")
        text(d, (M + 668, ry + 2), c, 18, SUB, R - 26)
        ry += 40

    brand(d, H, "쿠팡 상품 페이지 (2026-12-07)", COBALT)
    out = os.path.join(IMG, "lg-puricare-humidifier-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-A ZEUSLAP 가격
def zeuslap_price():
    H = 1170
    img, d = canvas(H, ) if False else canvas(H)
    text(d, (M, 56), "알리 · ZEUSLAP P16K 16인치 2.5K 144Hz", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "34만 4,413원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "14만 885원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 7일 오전, 알리익스프레스 상품 페이지(1005007171498227)", 22, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가 · 2560×1600 · 무광", 22, SUB)
    sw = text(d, (M + 30, y + 56), "344,413원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "59% 할인 · 30일 최저가", 24, CORAL, bold=True)
    text(d, (M + 30, y + 150), "무료배송 · 12월 13~19일 도착", 20, SUB)
    text(d, (M + 30, y + 184), "평점 4.9 (492건) · 1★ 0건", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "140,885원", font=f(64, True), fill=GOOD)
    text(d, (M + 472, y + 140), "−203,528원 (59%)", 26, CORAL, bold=True)
    text(d, (M + 472, y + 180), "1인 3개까지 이 가격", 20, SUB)

    text(d, (M, y + 268), "같은 모델, 두 페이지 — 링크에 따라 4만 5,315원", 25, INK, R, bold=True)
    by = y + 310
    d.rounded_rectangle([M, by, R, by + 176], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("이 글의 초이스딜 페이지", "140,885원", "30일 최저가 · 4.9(492)", GOOD),
        ("같은 모델 정규 페이지", "186,200원", "상시 판매 · 4.8(493)", INK),
        ("차이", "45,315원", "같은 ZEUSLAP P16K", CORAL),
    ]
    ry = by + 24
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 520, ry), b, font=f(23, True), fill=col, anchor="ra")
        text(d, (M + 550, ry + 2), c, 20, SUB, R - 24)
        ry += 50

    cy = by + 208
    d.rounded_rectangle([M, cy, R, cy + 150], radius=12, fill=WARN_BG)
    text(d, (M + 24, cy + 16), "이 페이지의 후기 492건은 '묶음' 값입니다", 21, WARN, bold=True)
    para(d, (M + 24, cy + 52), "알리의 '같은 사양 다른 판매자' 페이지라, 후기·판매량은 이 모델과 사양이 같은 묶음 전체의 값입니다. 후기마다 'Review for similar item' 표기가 붙습니다.", 19, INK, R - 48, 1.35, tag="warn")

    fy = cy + 186
    para(d, (M, fy), "터치가 필요하면 221,000원, 165Hz 터치는 240,400원입니다. 14만 원대는 '터치 없이 화면만' 필요한 자리입니다.", 20, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "알리익스프레스 상품 페이지 (2026-12-07)", CORAL)
    out = os.path.join(IMG, "zeuslap-p16k-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-B ZEUSLAP 사양
def zeuslap_spec():
    H = 1290
    img, d = canvas(H)
    text(d, (M, 56), "ZEUSLAP-P16K · 16인치 2560×1600", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "144Hz는 Type-C,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "500nit는 케이블 2개", 50, INK, R + 40, bold=True)

    stat_row(d, 236, [("2.5K", "2560×1600 16:10"), ("144Hz", "Type-C 3.1 연결 시"), ("120Hz", "HDMI 2.0 연결 시"), ("500nit", "Type-C 2개 필요")], CORAL)

    cols = [
        ("이 값에 들어온 것", GOOD, GOOD_BG, [
            "16인치 IPS · 100% sRGB · 무광(MATT)",
            "1200:1 · 8bit+FRC(16.0B) · 올 메탈",
            "국내 전파인증 R-R-zhu-P16K",
            "Type-C 2개 — 둘 다 전원·화면 겸용",
            "C to C 1.2m 2개 · mini HDMI · 30W PD",
            "마그네틱 가죽 슬리브 · 6가지 화면 모드",
        ]),
        ("확인할 것", WARN, WARN_BG, [
            "144Hz는 노트북 그래픽카드가 결정",
            "휴대폰은 보통 60Hz까지",
            "500nit는 Type-C 두 개로 전원 따로",
            "복제 모드에서는 60Hz",
            "터치 없음 · 무게·두께 표기 없음",
            "보호필름 자국 · 12/13~19 도착",
        ]),
    ]
    cy = 384
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 372], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 28), head, 26, col, x + cw2 - 20, bold=True)
        iy = cy + 84
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 20, INK, cw2 - 74, 1.32, tag=it) + 14

    ty = cy + 398
    text(d, (M, ty), "144Hz를 확인하는 순서 (Windows 기준)", 24, INK, R, bold=True)
    d.rounded_rectangle([M, ty + 42, R, ty + 300], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("1", "설정 → 디스플레이 → 고급 디스플레이 설정", "제조사 설명에 적힌 경로"),
        ("2", "모니터 속성 → 지원되는 모든 모드 표시", "목록에 144Hz가 있는지"),
        ("3", "확장 모드로 사용", "복제면 60Hz로 떨어짐"),
        ("4", "밝기 100%는 Type-C 두 개", "한 개면 250nit(50%) 권장"),
    ]
    ry = ty + 62
    for n, a, c in rows:
        d.ellipse([M + 26, ry + 2, M + 52, ry + 28], fill=TINT)
        d.text((M + 39, ry + 5), n, font=f(18, True), fill=CORAL, anchor="ma")
        text(d, (M + 68, ry), a, 21, INK, 700, bold=True)
        text(d, (M + 700, ry + 3), c, 18, SUB, R - 26)
        ry += 60

    fy = ty + 328
    para(d, (M, fy), "'144Hz'는 스펙이 아니라 조건입니다. 케이블과 노트북이 감당할 때만 나오고, 그 확인법은 제조사가 직접 적어 두었습니다.", 20, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "알리익스프레스 상품 페이지 (2026-12-07)", CORAL)
    out = os.path.join(IMG, "zeuslap-p16k-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    photos()
    lg_price()
    lg_spec()
    humidifier_types()
    zeuslap_price()
    zeuslap_spec()

    lg = Image.open(os.path.join(IMG, "lg-puricare-humidifier.jpg")).convert("RGB")
    thumb(
        "thumb-lg-puricare-humidifier.png", lg,
        "쿠팡 · LG 퓨리케어 가습기 · 22만 1,200원",
        ["9W로 돌리는", "22만 1,200원", "LG 자연기화 가습기"],
        ["3.6L · 22㎡ · 무료배송 · 내일 도착", "500,000 → 221,200원 (55%) · 판매자 3곳 중 최저",
         ("끓이지 않는다", "백분·화상 없음 · 공기청정기 영향 없음"),
         ("디스크를 씻어야 한다", "자연기화식의 유일한 숙제"),
         ("2015년 출시 · 22㎡", "거실 하나에는 모자랍니다")],
        COBALT,
    )
    og(
        "og-lg-puricare-humidifier.png", lg,
        "쿠팡 · LG 퓨리케어 프리미엄 가습기 HW300BBB",
        ["물만 부으면 되는", "22만 1,200원 가습기"],
        "500,000 → 221,200원 (55%) · 무료배송 · 내일(12/8) 도착",
        ["3.6L", "9W", "22㎡", "자연기화"],
        COBALT,
    )

    zp = Image.open(os.path.join(IMG, "zeuslap-p16k.jpg")).convert("RGB")
    thumb(
        "thumb-zeuslap-p16k.png", zp,
        "알리 · ZEUSLAP P16K · 14만 885원",
        ["2.5K 144Hz", "16인치", "14만 885원"],
        ["2560×1600 · 무광 IPS · 무료반품", "344,413 → 140,885원 (59%) · 12/13~19 도착",
         ("같은 모델이 186,200원", "링크 따라 4만 5,315원 차이"),
         ("144Hz는 조건부", "노트북 GPU · 500nit는 케이블 2개"),
         ("4.9 (492건) · 1★ 0건", "국내 전파인증 R-R-zhu-P16K")],
        CORAL,
    )
    og(
        "og-zeuslap-p16k.png", zp,
        "알리 · ZEUSLAP P16K 16인치 2.5K 144Hz",
        ["16인치 2.5K 모니터", "14만 885원"],
        "344,413 → 140,885원 (59%) · 무료배송 · 12/13~19 도착",
        ["2.5K", "144Hz", "500nit", "4.9 (492)"],
        CORAL,
    )
