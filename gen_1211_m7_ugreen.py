#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-11 두 편의 도해·썸네일·OG 카드.

1) 삼성 스마트모니터 M7 32인치 + 이동식 스탠드 패키지 — 쿠팡
2) UGREEN Nexode Pro 100W (X757) KR 플러그 — 알리익스프레스
"""
import os

from PIL import Image

from gen_nabien_baseus import (
    BOLD, CARD, COBALT, COBALT_D, CORAL, CORAL_D, CORAL_TINT, GOOD, GOOD_BG, INK, LINE,
    M, PAPER, R, SUB, TINT, WARN, WARN_BG, brand, canvas, f, og, para, stat_row, text,
    thumb, tw, wrap,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")
SRC = "/workspace/tmp_1211"


def _trim_white(im, pad=18):
    """흰 배경 여백을 잘라낸다(상품 사진 누끼)."""
    from PIL import ImageChops
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 12 else 0)
    box = diff.getbbox()
    if not box:
        return im
    box = (max(0, box[0] - pad), max(0, box[1] - pad),
           min(im.width, box[2] + pad), min(im.height, box[3] + pad))
    return im.crop(box)


def photos():
    im = _trim_white(Image.open(os.path.join(SRC, "m7_pkg.jpg")).convert("RGB"))
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(IMG, "m7-package.jpg"), quality=94, optimize=True)
    print("m7-package.jpg", im.size)

    im = Image.open(os.path.join(SRC, "Sa5ff2a06421846b08e1447e14df783e47.jpg")).convert("RGB")
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(IMG, "ugreen-100w.jpg"), quality=92, optimize=True)
    print("ugreen-100w.jpg", im.size)


def row_table(d, y, head, rows, widths, accent=INK, h=54, sz=21):
    x = M
    d.rounded_rectangle([M, y, R, y + h], radius=8, fill=TINT if accent == INK else CORAL_TINT)
    for i, c in enumerate(head):
        text(d, (x + 14, y + 15), c, 20, SUB, bold=True)
        x += widths[i]
    y += h
    for k, r in enumerate(rows):
        if k % 2 == 0:
            d.rectangle([M, y, R, y + h - 4], fill=(255, 255, 255))
        x = M
        for i, c in enumerate(r):
            col = INK if i == 0 else SUB
            bold = i == 0
            text(d, (x + 14, y + 14), str(c), sz, col, x + widths[i] - 10, bold=bold)
            x += widths[i]
        y += h - 4
    return y


# ------------------------------------------------------------- 쿠팡 1-A 가격
def m7_price():
    H = 1105
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · 삼성 스마트모니터 M7 32인치 + 이동식 스탠드", 25, COBALT, R, bold=True)
    text(d, (M - 2, 96), "90만 원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "59만 9천 원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 11일 오전, 쿠팡 상품 페이지(9731628246)에서 직접 확인", 22, SUB, R)

    y = 286
    d.rounded_rectangle([M, y, R, y + 244], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 20), "M7 32인치 화이트 + 이동식 스탠드 화이트", 21, SUB, M + 460)
    sw = text(d, (M + 30, y + 58), "900,000원", 38, SUB, bold=True)
    d.line([(M + 28, y + 92), (M + 28 + sw + 4, y + 92)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 114), "33% 할인 · 판매자 표시 정가 기준", 23, COBALT, bold=True)
    text(d, (M + 30, y + 152), "무료배송 · 로젠택배 · 내일(토) 12/12 도착", 20, SUB, M + 460)
    text(d, (M + 30, y + 186), "상품평 119건 · '100명 이상 만족했어요'", 20, SUB, M + 460)

    text(d, (M + 486, y + 18), "지금 값", 22, GOOD, bold=True)
    d.text((M + 484, y + 54), "599,000원", font=f(56, True), fill=GOOD)
    text(d, (M + 488, y + 144), "−300,010원 (33%)", 26, GOOD, bold=True)
    text(d, (M + 488, y + 186), "월 119,800원~ (5개월 무이자)", 19, SUB, R - 4)

    text(d, (M, y + 276), "값을 만드는 조건", 25, INK, R, bold=True)
    by = y + 318
    rows = [
        ("정가", "900,000원", "판매자가 상품 페이지에 표시한 값"),
        ("할인", "−300,010원", "33%"),
        ("상품가", "599,000원", "옵션 1가지(화이트 + 스탠드)"),
        ("적립", "최대 5,990원", "쿠페이 머니 결제 시"),
        ("도착", "내일(토) 12/12", "로젠택배 · 판매자 직접배송"),
    ]
    d.rounded_rectangle([M, by, R, by + 60 + 56 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = by + 22
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 300, ry), b, font=f(22, True), fill=GOOD if ("599,000" in b or "−300" in b) else INK)
        text(d, (M + 600, ry), c, 20, SUB, R - 10)
        ry += 56
    brand(d, H, "확인 2026-12-11", COBALT)
    img.save(os.path.join(IMG, "m7-price.png"), optimize=True)
    print("m7-price.png", img.size)


# ------------------------------------------------------------- 쿠팡 1-B 스펙
def m7_spec():
    H = 1120
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · 삼성 스마트모니터 M7 32인치 (M70D 계열)", 25, COBALT, R, bold=True)
    text(d, (M - 2, 98), "59만 9천 원에 들어온", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "큰 화면과 작은 부품들", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "삼성전자 공식 사양 표기(M70D)에서 확인", 22, SUB, R)

    y = 282
    boxes = [
        ("32인치", "4K UHD 3840×2160"),
        ("60Hz", "VA 패널 · 4ms(GTG)"),
        ("300nit", "HDR10 · 명암비 3,000:1"),
        ("65W", "USB-C 한 포트로 충전"),
        ("2개", "HDMI 2.0 · USB-A 3개"),
        ("타이젠", "넷플릭스·유튜브 앱"),
        ("10W", "내장 스피커 2채널"),
        ("6.8kg", "기본 스탠드 포함 무게"),
        ("리모컨", "솔라셀 리모컨 동봉"),
    ]
    bw = (R - M - 2 * 18) // 3
    for i, (big, small) in enumerate(boxes):
        cx = M + (i % 3) * (bw + 18)
        cy = y + (i // 3) * 150
        d.rounded_rectangle([cx, cy, cx + bw, cy + 128], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (cx + 20, cy + 26), big, 32, INK, cx + bw - 14, bold=True)
        text(d, (cx + 20, cy + 78), small, 19, SUB, cx + bw - 14)

    y += 3 * 150 + 12
    d.rounded_rectangle([M, y, R, y + 232], radius=14, fill=WARN_BG, outline=WARN, width=2)
    text(d, (M + 26, y + 20), "숫자 뒤에 붙는 조건 네 가지", 23, WARN, bold=True)
    ty = y + 60
    for line, tag in (
        ("① 60Hz입니다. 문서·영상·OTT에는 넉넉하지만 144Hz 게이밍 모니터가 아닙니다.", "s1"),
        ("② 스마트 기능은 삼성 계정 로그인이 필요하고, TV 수신 튜너는 없습니다(지상파 안 됨).", "s2"),
        ("③ 이동식 스탠드의 높이·하중·VESA 제원은 판매 페이지에 적혀 있지 않습니다.", "s3"),
        ("④ 2024년형 M70D(LS32DM701)와 2025년형 M70F가 같은 이름으로 팔립니다.", "s4"),
    ):
        ty = para(d, (M + 26, ty), line, 21, INK, R - M - 52, 1.45, tag=tag) + 10
    brand(d, H, "확인 2026-12-11", COBALT)
    img.save(os.path.join(IMG, "m7-spec.png"), optimize=True)
    print("m7-spec.png", img.size)


# ------------------------------------------------------------ 쿠팡 1-C 비교
def m7_compare():
    H = 1370
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · 같은 날 같은 값대의 선택지", 25, COBALT, R, bold=True)
    text(d, (M - 2, 98), "59만 9천 원으로", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "무엇을 살 수 있나", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "2026년 12월 11일 오전, 쿠팡 파트너스 상품 검색에 표시된 값", 22, SUB, R)

    rows = [
        ("이 글 M7 32\" + 스탠드", "599,000", "33%", "4K · 스탠드 포함"),
        ("M7 32\" 단품", "639,000", "8%", "스탠드 없음"),
        ("M5 32\" IPTV + 스탠드", "429,000", "37%", "FHD · 하위 모델"),
        ("M50D 32\"", "338,000", "29%", "FHD · 스탠드 없음"),
        ("M7 43\" + 스탠드", "799,000", "—", "4K 43인치"),
        ("M7 43\" 4K 단품", "689,000", "31%", "43인치 · 스탠드 없음"),
        ("위드라이프 40\" QLED", "369,000", "19%", "중소 브랜드 · 4K"),
        ("스카이뷰 32\" 삼탠바이미", "269,000", "32%", "FHD · 중소 브랜드"),
    ]
    y = 286
    y = row_table(d, y, ("제품", "표시가", "할인", "구성"), rows, (400, 190, 120, 320), h=56, sz=20)

    y += 22
    d.rounded_rectangle([M, y, R, y + 176], radius=14, fill=GOOD_BG, outline=GOOD, width=2)
    text(d, (M + 26, y + 18), "표에서 이 제품의 자리", 23, GOOD, bold=True)
    para(d, (M + 26, y + 58), "삼성 M7 32인치(4K)에 이동식 스탠드까지 붙은 구성이 60만 원 아래인 경우는 드뭅니다.", 21, INK, R - M - 52, 1.45, tag="c1")
    para(d, (M + 26, y + 104), "다만 단품(639,000원)과 판매자가 다르고, 단품은 로켓배송일 수 있어 배송·반품 조건이 다릅니다.", 21, INK, R - M - 52, 1.45, tag="c2")

    y += 206
    stat_row(d, y, [("599,000원", "4K 32인치 + 스탠드"), ("119건", "상품평"), ("95% / 839", "판매자 평가")], COBALT)
    brand(d, H, "확인 2026-12-11", COBALT)
    img.save(os.path.join(IMG, "m7-compare.png"), optimize=True)
    print("m7-compare.png", img.size)


# ------------------------------------------------------------- 알리 2-A 가격
def ugreen_price():
    H = 1135
    img, d = canvas(H)
    text(d, (M, 56), "알리 · UGREEN Nexode Pro 100W (X757) · KR 플러그", 24, CORAL, R, bold=True)
    text(d, (M - 2, 96), "7만 4,772원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "5만 2,400원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 11일 오전, 알리익스프레스 상품 페이지(1005006579895295)에서 직접 확인", 21, SUB, R)

    y = 286
    d.rounded_rectangle([M, y, R, y + 244], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 20), "KR GaN 100W · Ugreen 공식 스토어", 21, SUB, M + 470)
    sw = text(d, (M + 30, y + 58), "74,772원", 38, SUB, bold=True)
    d.line([(M + 28, y + 92), (M + 28 + sw + 4, y + 92)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 114), "30% 할인 · 12/13 23:59 종료", 23, CORAL, bold=True)
    text(d, (M + 30, y + 152), "무료배송 · 12/16~22 도착 · 무료반품", 20, SUB, M + 470)
    text(d, (M + 30, y + 186), "10,000+ 판매 · 평점 4.9 (후기 2,292)", 20, SUB, M + 470)

    text(d, (M + 482, y + 18), "지금 값", 22, GOOD, bold=True)
    d.text((M + 480, y + 54), "52,400원", font=f(58, True), fill=GOOD)
    text(d, (M + 484, y + 146), "−22,372원 (30%)", 26, GOOD, bold=True)
    text(d, (M + 484, y + 188), "6,000원 쿠폰 → 46,400원", 20, SUB, R - 4)

    text(d, (M, y + 276), "값을 만드는 조건", 25, INK, R, bold=True)
    by = y + 318
    rows = [
        ("정가", "74,772원", "할인 전 표시가"),
        ("할인", "−22,372원", "30% · 12/13 23:59까지"),
        ("상품가", "52,400원", "KR GaN 100W 옵션"),
        ("쿠폰", "−6,000원", "5만 원 이상 · 12/13까지"),
        ("예상 결제가", "46,400원", "쿠폰이 붙을 경우"),
        ("배송", "12/16~22", "무료 · 지연 시 1,300원 쿠폰"),
    ]
    d.rounded_rectangle([M, by, R, by + 60 + 56 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = by + 22
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 320, ry), b, font=f(22, True), fill=GOOD if ("52,400" in b or "−" in b) else INK)
        text(d, (M + 640, ry), c, 20, SUB, R - 10)
        ry += 56
    brand(d, H, "확인 2026-12-11", CORAL)
    img.save(os.path.join(IMG, "ugreen-price.png"), optimize=True)
    print("ugreen-price.png", img.size)


# ------------------------------------------------------------ 알리 2-B 포트
def ugreen_ports():
    H = 1300
    img, d = canvas(H)
    text(d, (M, 56), "알리 · UGREEN X757 · 포트 3개에 100W를 나누는 방식", 23, CORAL, R, bold=True)
    text(d, (M - 2, 98), "C1이 100W,", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "C2는 30W입니다", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "UGREEN 공식 사양(X757) 표를 그대로 옮김", 22, SUB, R)

    y = 282
    bw = (R - M - 2 * 16) // 3
    heads = [("USB-C1", "100W", "단독 사용 시 (20V/5A)"), ("USB-C2", "30W", "단독 사용 시"), ("USB-A", "22.5W", "단독 사용 시")]
    for i, (port, watt, note) in enumerate(heads):
        cx = M + i * (bw + 16)
        d.rounded_rectangle([cx, y, cx + bw, y + 168], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (cx + 20, y + 20), port, 22, SUB, cx + bw - 12, bold=True)
        d.text((cx + 18, y + 56), watt, font=f(52, True), fill=INK)
        text(d, (cx + 20, y + 126), note, 19, SUB, cx + bw - 12)

    y += 200
    text(d, (M, y), "두 개를 함께 꽂으면", 25, INK, R, bold=True)
    rows = [
        ("C1 + C2", "65W + 30W", "노트북 + 태블릿"),
        ("C1 + USB-A", "65W + 22.5W", "노트북 + 보조기기"),
        ("C2 + USB-A", "15W (나눠 씀)", "폰 + 이어폰"),
        ("C1 + C2 + A", "65W + 7.5W + 7.5W", "3대 동시"),
    ]
    y = row_table(d, y + 44, ("조합", "출력", "이런 때"), rows, (300, 330, 370), accent=CORAL, h=56, sz=21)

    y += 22
    d.rounded_rectangle([M, y, R, y + 214], radius=14, fill=CORAL_TINT, outline=CORAL, width=2)
    text(d, (M + 26, y + 18), "스펙 표 (UGREEN 공식 · 상품 페이지)", 23, CORAL_D, bold=True)
    ty = y + 58
    for line, col, tag in (
        ("입력 100~240V 1.8A · 크기 71×43×33mm · 무게 212g · PPS 3.3~21V/5A(삼성 45W 초고속충전 2.0)", INK, "p1"),
        ("프로토콜 PD3.0·PPS·QC4+/3.0·SCP·FCP·AFC를 지원합니다. 단, C2는 30W·A는 22.5W입니다.", INK, "p2"),
        ("100W는 C1 한 포트를 단독으로 쓸 때만 나옵니다. 3대를 꽂으면 C1이 65W로 내려갑니다.", WARN, "p3"),
    ):
        ty = para(d, (M + 26, ty), line, 21, col, R - M - 52, 1.45, tag=tag) + 6
    brand(d, H, "확인 2026-12-11", CORAL)
    img.save(os.path.join(IMG, "ugreen-ports.png"), optimize=True)
    print("ugreen-ports.png", img.size)


# ------------------------------------------------------------ 알리 2-C 비교
def ugreen_compare():
    H = 1420
    img, d = canvas(H)
    text(d, (M, 56), "알리 · 국내 정품과 무엇이 다른가", 25, CORAL, R, bold=True)
    text(d, (M - 2, 98), "같은 X757인데", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "8,500원이 갈리는 이유", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "국내 가격은 2026년 12월 11일 가격비교 사이트·유그린 공식몰 표시값", 21, SUB, R)

    rows = [
        ("이 상품 (KR 플러그)", "52,400", "2핀 · 케이블 없음 · 해외배송"),
        ("쿠폰 적용 시", "46,400", "5만 원 이상 6,000원"),
        ("국내 정품 U-25093", "60,900", "접지형 · 국내 A/S"),
        ("유그린 공식몰", "57,671", "정품 · 국내 배송"),
        ("다른 셀러 Korean Plug", "53,200", "841 판매 · 평점 4.8"),
        ("Toocki 67W KR", "17,900", "67W · 3C1A · 하위 출력"),
    ]
    y = row_table(d, 286, ("판매처 · 구성", "값", "다른 점"), rows, (400, 180, 420), accent=CORAL, h=56, sz=20)

    y += 22
    d.rounded_rectangle([M, y, R, y + 250], radius=14, fill=WARN_BG, outline=WARN, width=2)
    text(d, (M + 26, y + 18), "옵션에서 갈리는 네 가지", 23, WARN, bold=True)
    ty = y + 58
    for line, tag in (
        ("① 플러그: US·EU·KR 세 가지가 섞여 있습니다. KC 인증(R-R-ugL-X757)은 한국형 표기에 붙은 것으로, EU·US 플러그를 고르면 대상이 아닙니다.", "o1"),
        ("② 케이블: '플러그' 옵션은 충전기만 옵니다(판매자 답변). 100W 케이블은 별도 구성입니다.", "o2"),
        ("③ 접지: 국내 정품 U-25093은 접지형, 이 상품 이미지는 2핀입니다.", "o3"),
        ("④ 상품 분류가 'Car Charger'로 잘못 달려 있고, 국내 A/S는 되지 않습니다.", "o4"),
    ):
        ty = para(d, (M + 26, ty), line, 21, INK, R - M - 52, 1.45, tag=tag) + 6

    y += 280
    stat_row(d, y, [("52,400원", "KR 플러그"), ("10,000+", "누적 판매"), ("4.9 / 2,292", "평점 / 후기")], CORAL)
    brand(d, H, "확인 2026-12-11", CORAL)
    img.save(os.path.join(IMG, "ugreen-compare.png"), optimize=True)
    print("ugreen-compare.png", img.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    photos()
    m7_price()
    m7_spec()
    m7_compare()
    ugreen_price()
    ugreen_ports()
    ugreen_compare()

    m7 = Image.open(os.path.join(IMG, "m7-package.jpg")).convert("RGB")
    thumb(
        "thumb-m7.png", m7,
        "쿠팡 · 삼성 스마트모니터 M7 32인치 + 이동식 스탠드",
        ["옮겨 다니는", "32인치 4K,", "59만 9천 원"],
        ["33% · 내일(토) 12/12 도착 · 무료배송", "4K 60Hz VA · USB-C 65W · 타이젠",
         ("900,000 → 599,000원", "스탠드 포함 · 33%"),
         ("M7 단품은 639,000원", "스탠드 없이 8% 할인"),
         ("상품평 119건", "단, 모델 코드는 확인 필요")],
        COBALT,
    )
    og(
        "og-m7.png", m7,
        "쿠팡 · 삼성 스마트모니터 M7 32인치 + 이동식 스탠드",
        ["옮겨 다니는 32인치 4K", "59만 9천 원"],
        "900,000 → 599,000원 (33%) · 내일 도착 · 무료배송",
        ["32인치 4K", "USB-C 65W", "타이젠", "이동식 스탠드"],
        COBALT,
    )

    ug = Image.open(os.path.join(IMG, "ugreen-100w.jpg")).convert("RGB")
    thumb(
        "thumb-ugreen.png", ug,
        "알리 · UGREEN Nexode Pro 100W (X757) · KR 플러그",
        ["유그린 100W", "충전기", "5만 2천 원"],
        ["30% · 12/13 23:59 종료 · 무료배송", "2C1A · C1 100W · KC 인증 R-R-ugL-X757",
         ("74,772 → 52,400원", "쿠폰 6,000원 → 46,400원"),
         ("국내 정품은 60,900원", "접지형 · 국내 A/S"),
         ("10,000+ 판매 · 4.9 (2,292)", "단, 케이블 미포함 · 2핀")],
        CORAL,
    )
    og(
        "og-ugreen.png", ug,
        "알리 · UGREEN Nexode Pro 100W (X757) KR 플러그",
        ["유그린 100W 충전기", "5만 2천 원"],
        "74,772 → 52,400원 (30%) · 12/13 23:59 종료",
        ["2C1A", "C1 100W", "KC 인증", "10,000+ 판매"],
        CORAL,
    )
