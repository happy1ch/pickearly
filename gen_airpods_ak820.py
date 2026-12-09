#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-09 두 편의 도해·썸네일·OG 카드.

1) Apple AirPods Pro 3 (MFHP4KH/A) — 쿠팡
2) AJAZZ AK820 유선 기계식 키보드 — 알리익스프레스
"""
import os

from PIL import Image

from gen_nabien_baseus import (
    BOLD, CARD, COBALT, COBALT_D, CORAL, CORAL_D, GOOD, GOOD_BG, INK, LINE, M, PAPER, R,
    SUB, TINT, WARN, WARN_BG, brand, canvas, f, og, para, stat_row, text, thumb, tw, wrap,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")
SHOTS = "/workspace/browser"
TMP = "/workspace/tmp_1209"


def photos():
    im = Image.open(os.path.join(SHOTS, "airpods-product-2026-12-09-101328.png")).convert("RGB")
    im.save(os.path.join(IMG, "airpods-pro3.jpg"), quality=94, optimize=True)
    print("airpods-pro3.jpg", im.size)

    im = Image.open(os.path.join(TMP, "S22b84400e497480ca7502ed3be67aa9aw.img")).convert("RGB")
    im.thumbnail((820, 820), Image.LANCZOS)
    im.save(os.path.join(IMG, "ak820.jpg"), quality=92, optimize=True)
    print("ak820.jpg", im.size)


def bullets(d, x, y, items, maxw, sz=19, lead=1.32, gap=12, tag="col"):
    for s in items:
        for line in wrap(d, "· " + s, sz, maxw):
            text(d, (x, y), line, sz, INK, x + maxw, tag=tag)
            y += int(sz * lead)
        y += gap
    return y


# ---------------------------------------------------------------- 1-A 에어팟 가격
def airpods_price():
    H = 1210
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · Apple AirPods Pro 3 (MFHP4KH/A)", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "36만 9천 원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "28만 원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 9일 오전, 쿠팡 상품 페이지(9024163013)에서 직접 확인", 23, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가 · 화이트 · MFHP4KH/A (A3063)", 22, SUB)
    sw = text(d, (M + 30, y + 56), "369,000원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "24% 할인 · 애플 공식가와 같음", 22, COBALT, bold=True)
    text(d, (M + 30, y + 148), "무료배송 · 무료반품 · 모레(금) 12/11 도착", 20, SUB)
    text(d, (M + 30, y + 182), "상품평 24,537건 · 한 달 2만 명 이상 구매", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "280,130원", font=f(60, True), fill=GOOD)
    text(d, (M + 472, y + 136), "−88,870원 (24%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 176), "와우쿠폰 + 5% 카테고리 쿠폰 적용", 19, SUB)

    text(d, (M, y + 268), "값을 만드는 조건 다섯 가지", 25, INK, R, bold=True)
    by = y + 310
    rows = [
        ("정가", "369,000원", "애플 스토어 판매가와 동일", SUB),
        ("5% 카테고리 쿠폰", "적용됨", "쿠팡이 상품에 걸어 둔 쿠폰", INK),
        ("와우쿠폰 · 와우회원", "적용됨", "표시가가 와우회원 기준", INK),
        ("카드 즉시할인", "1% · 최대 1,070원", "와우카드(KB)·KB국민·삼성·하나·BC", INK),
        ("최종 표시가", "280,130원", "12/9~12/31 카드 조건", GOOD),
    ]
    d.rounded_rectangle([M, by, R, by + 60 + 52 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = by + 20
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((R - 470, ry), b, font=f(22, True), fill=col, anchor="ra")
        text(d, (R - 440, ry + 2), c, 19, SUB, R - 24)
        ry += 52

    ty = by + 100 + 52 * len(rows)
    d.rounded_rectangle([M, ty, R, ty + 120], radius=12, fill=TINT)
    text(d, (M + 24, ty + 16), "확인한 것과 확인하지 못한 것", 21, COBALT_D, bold=True)
    para(d, (M + 24, ty + 50),
         "표시가는 와우회원 계정에서 280,130원이었습니다. 비회원·다른 카드의 값을 따로 표시하지 않아 그 값은 확인하지 못했습니다. 5개월 무이자 월 56,026원입니다.",
         19, INK, R - 48, 1.35, tag="warn")

    brand(d, H, "쿠팡 상품 페이지 · 쿠팡 파트너스 (2026-12-09)", COBALT)
    out = os.path.join(IMG, "airpods-pro3-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-B 에어팟 사양
def airpods_spec():
    H = 1360
    img, d = canvas(H)
    text(d, (M, 56), "Apple AirPods Pro 3 — 이 값에 들어온 것", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "전작보다 2배 조용하게,", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 152), "귀에 심박 센서까지", 46, INK, R + 40, bold=True)

    stat_row(d, 226, [("2배", "ANC (프로 2 대비)"), ("IP57", "이어폰·케이스 모두"), ("8시간", "ANC 켜고 1회 충전"), ("24시간", "케이스 합계")])

    cols = [
        ("이 값에 들어온 것", GOOD, GOOD_BG, [
            "H2 칩 · 새 멀티포트 어쿠스틱 구조",
            "ANC 최대 2배 · 초저소음 마이크",
            "운동 심박 센서 (피트니스 앱 50종)",
            "IP57 — 에어팟 최초, 케이스까지",
            "이어팁 5종 (XXS·XS·S·M·L)",
            "케이스 스피커 + 정밀 탐색 1.5배",
        ]),
        ("조건이 붙는 것", WARN, WARN_BG, [
            "실시간 번역: iOS 26 + 아이폰 15 Pro 이상, 베타",
            "심박 측정: iOS 26 아이폰의 피트니스 앱 기준",
            "USB-C 케이블 별매 · 어댑터 없음",
            "정밀 탐색: iOS 26 필요",
            "색상은 화이트 한 가지",
            "방수 IP57은 영구적이지 않음(마모 주의)",
        ]),
    ]
    cy = 382
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 386], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 26), head, 25, col, x + cw2 - 20, bold=True)
        iy = cy + 80
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 19, INK, cw2 - 74, 1.3, tag=it) + 12

    ty = cy + 412
    text(d, (M, ty), "숫자로만 보면 프로 2와 다른 것", 24, INK, R, bold=True)
    d.rounded_rectangle([M, ty + 42, R, ty + 42 + 210], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("노이즈 캔슬링", "프로 3 = 프로 2의 최대 2배", "애플 공식 표기"),
        ("1회 충전 청취(ANC)", "프로 3 8시간 / 프로 2 6시간", "+2시간"),
        ("방진·방수", "프로 3 IP57 / 프로 2 IP54", "케이스까지 상향"),
        ("이어팁", "프로 3 5종(XXS 추가) / 프로 2 4종", "작은 귀에 유리"),
    ]
    ry = ty + 60
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 21, INK, bold=True)
        text(d, (M + 330, ry + 1), b, 20, INK, 760)
        d.text((R - 24, ry + 1), c, font=f(19), fill=SUB, anchor="ra")
        ry += 48

    fy = ty + 42 + 234
    text(d, (M, fy), "무게·크기 — 이어폰 5.55g, 케이스 43.99g (세로 47.2mm)", 20, SUB, R)

    brand(d, H, "Apple 기술 사양 페이지 (support.apple.com/ko-kr/125135)", COBALT)
    out = os.path.join(IMG, "airpods-pro3-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-C 에어팟 비교
def airpods_compare():
    H = 1290
    img, d = canvas(H)
    text(d, (M, 56), "같은 28만 원대에서 무엇을 살 수 있나", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "이 값이면", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 152), "선택지가 이렇게 갈립니다", 46, INK, R + 40, bold=True)
    text(d, (M, 222), "2026년 12월 9일 쿠팡 화면에서 함께 본 값 (카드·쿠폰 조건은 상품마다 다름)", 21, SUB, R)

    rows = [
        ("Apple 에어팟 프로 3 (이 글)", "280,130", "ANC·심박·IP57·번역", GOOD),
        ("Apple 에어팟 5 (ANC)", "192,930", "오픈형 · ANC · 심박 없음", INK),
        ("Apple 에어팟 5 무선충전", "222,030", "오픈형 + 무선충전 케이스", INK),
        ("삼성 갤럭시 버즈4 프로", "311,900~334,050", "359,000원에서 13~6%", INK),
        ("삼성 갤럭시 버즈3 프로", "174,900", "아랍어 버전 · 194,340원에서 10%", SUB),
        ("보스 QC45 (헤드폰)", "199,500", "오버이어 · 262,500원에서 24%", INK),
        ("샥즈 오픈런 프로 2 미니", "236,550", "골전도 오픈형 · 운동용", INK),
        ("viaim 오픈노트 AI 통역", "279,600", "통역 특화 · 379,000원에서", INK),
        ("Apple 에어팟 맥스 2", "583,670", "헤드폰 · 이 글의 2배", SUB),
    ]
    y = 274
    d.rounded_rectangle([M, y, R, y + 56 + 62 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, y + 14), "제품", 19, SUB)
    d.text((R - 520, y + 14), "쿠팡 표시가", font=f(19), fill=SUB, anchor="ra")
    text(d, (R - 490, y + 14), "이 글과 비교", 19, SUB)
    ry = y + 56
    for name, price, note, col in rows:
        text(d, (M + 24, ry), name, 21, INK, 640, bold=True)
        d.text((R - 520, ry + 1), price + "원", font=f(21, col == GOOD), fill=col, anchor="ra")
        text(d, (R - 490, ry + 3), note, 18, SUB, R - 24)
        ry += 62

    fy = y + 76 + 62 * len(rows)
    d.rounded_rectangle([M, fy, R, fy + 128], radius=12, fill=TINT)
    text(d, (M + 24, fy + 16), "이 표에서 이 제품을 고르는 이유", 21, COBALT_D, bold=True)
    para(d, (M + 24, fy + 50),
         "28만 원에 ANC·심박·IP57·번역이 한 몸에 들어오는 모델은 이 표에 없습니다. 다만 번역이 목적이면 viaim이 500원 싸고, 운동이 목적이면 샥즈가 4만 원대 저렴합니다.",
         19, INK, R - 48, 1.35, tag="cmp")

    brand(d, H, "쿠팡 상품 페이지 '함께 본 상품' (2026-12-09)", COBALT)
    out = os.path.join(IMG, "airpods-pro3-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-A AK820 가격
def ak820_price():
    H = 1290
    img, d = canvas(H)
    text(d, (M, 56), "알리익스프레스 · AJAZZ AK820 (유선)", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "6만 1,663원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "2만 4,172원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 9일 오전, 알리익스프레스 상품 페이지(1005007539958713)에서 직접 확인", 22, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "AK820 · Black · Red Switch (유선)", 22, SUB)
    sw = text(d, (M + 30, y + 56), "61,663원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "Choice 한정딜 12/13 23:59 종료", 22, CORAL, bold=True)
    text(d, (M + 30, y + 148), "무료배송 · 12/14~20 도착 · 무료반품", 20, SUB)
    text(d, (M + 30, y + 182), "1인 최대 3개 · 지연 시 1,300원 쿠폰", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "24,172원", font=f(64, True), fill=GOOD)
    text(d, (M + 472, y + 140), "−37,491원 (61%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 180), "쿠폰 코드 없이 붙은 값", 20, SUB)

    text(d, (M, y + 268), "같은 모델, 어디서 사면 얼마인가", 25, INK, R, bold=True)
    by = y + 310
    rows = [
        ("알리 · 이 판매자 (AK820 유선)", "24,172원", "12/14~20 · 무료배송", GOOD),
        ("알리 · AJAZZ 공식 스토어", "31,600원", "5,000+ 판매 · 리뷰 1,200", INK),
        ("쿠팡 최저 · AK820 유선", "39,300원", "12/15 도착 · +15,128원", INK),
        ("쿠팡 · AJAZZ AK820 유선 TKL", "98,900원", "12/26 도착 · +74,728원", SUB),
        ("알리 · AK820 Pro", "68,400~80,800원", "3모드 + 스크린", WARN),
        ("쿠팡 · AK820 Pro 3모드", "54,100~57,000원", "Pro는 쿠팡이 더 싸다", WARN),
    ]
    d.rounded_rectangle([M, by, R, by + 60 + 54 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = by + 20
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 21, INK, 620, bold=True)
        d.text((R - 460, ry), b, font=f(21, True), fill=col, anchor="ra")
        text(d, (R - 430, ry + 2), c, 18, SUB, R - 24)
        ry += 54

    wy = by + 90 + 54 * len(rows)
    d.rounded_rectangle([M, wy, R, wy + 140], radius=12, fill=WARN_BG)
    text(d, (M + 24, wy + 16), "먼저 걸러야 하는 것 — 이름은 같은데 물건이 다릅니다", 21, WARN, bold=True)
    para(d, (M + 24, wy + 50),
         "이 페이지에서 2만 원대인 색상은 Black·Gray·Purple 세 가지, 곧 유선 AK820입니다. AK820Pro 색상은 품절로 표시됐습니다. 무선 3모드가 필요하면 값이 5만~8만 원대로 올라갑니다. 같은 유선을 5,000개 넘게 판 공식 스토어는 31,600원입니다.",
         19, INK, R - 48, 1.35, tag="warn")

    brand(d, H, "알리익스프레스 상품 페이지 · 쿠팡 검색 (2026-12-09)", CORAL)
    out = os.path.join(IMG, "ak820-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-B AK820 사양
def ak820_spec():
    H = 1330
    img, d = canvas(H)
    text(d, (M, 56), "AJAZZ AK820 — 2만 4,172원에 들어온 것", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "가스켓·핫스왑·PBT를", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 152), "2만 원대에 넣었습니다", 46, INK, R + 40, bold=True)

    stat_row(d, 226, [("75%", "82키 텐키리스"), ("PBT", "키캡 재질"), ("핫스왑", "스위치 교체 가능"), ("노브", "볼륨 다이얼")], accent=CORAL)

    cols = [
        ("이 값에 들어온 것", GOOD, GOOD_BG, [
            "가스켓 구조(상품명 표기)",
            "스위치 핫스왑 — 뽑아서 교체",
            "PBT 키캡 (알리 속성 표기)",
            "75% 배열 + 우측 노브",
            "단색 백라이트",
            "Type-C 유선 연결",
        ]),
        ("확인해야 하는 것", WARN, WARN_BG, [
            "KC 인증정보: 판매자 미제공",
            "한글 각인 없음 (영어 배열)",
            "3모드 무선 아님 — 유선 전용",
            "축은 Red(적축) 한 가지로 표시",
            "국내 A/S 없음 · 무료반품으로 대응",
            "12/14~20 도착 (약 1~2주)",
        ]),
    ]
    cy = 382
    cw2 = (R - M - 28) // 2
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, cy, x + cw2, cy + 380], radius=16, fill=bg)
        d.rectangle([x, cy, x + cw2, cy + 8], fill=col)
        text(d, (x + 24, cy + 26), head, 25, col, x + cw2 - 20, bold=True)
        iy = cy + 80
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 19, INK, cw2 - 74, 1.3, tag=it) + 12

    ty = cy + 406
    text(d, (M, ty), "구매평 4,496건의 안쪽 — 단, 알리 '유사 상품' 합산입니다", 23, INK, R, bold=True)
    d.rounded_rectangle([M, ty + 42, R, ty + 42 + 236], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 24, ty + 58), "5★ 4,100 · 4★ 304 · 3★ 92 · 2★ 0 · 1★ 0", 22, INK, bold=True)
    text(d, (M + 24, ty + 96), "만족 표시: very good 150 · excellent quality 93 · 도착이 빠름 62", 19, SUB, R - 24)
    para(d, (M + 24, ty + 138),
         "알리 페이지는 이 판매자(39판매·리뷰 1건)와 유사 상품 판매자들의 리뷰·판매량을 합쳐 보여준다고 스스로 밝힙니다. 그래서 4,496건은 '이 상품'이 아니라 '이 모델 계열'의 값으로 읽어야 합니다.",
         19, INK, R - 48, 1.35, tag="rev")

    fy = ty + 42 + 258
    para(d, (M, fy),
         "무게·크기·보증기간은 판매자 페이지에 표기되지 않았습니다. 같은 모델의 쿠팡 상품명은 '75% 유선 TKL 핫스왑'으로 적혀 있습니다.",
         19, SUB, R, 1.35, tag="lim")

    brand(d, H, "알리익스프레스 상품 페이지 · 쿠팡 상품명 (2026-12-09)", CORAL)
    out = os.path.join(IMG, "ak820-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-C AK820 옵션 지도
def ak820_variants():
    H = 1240
    img, d = canvas(H)
    text(d, (M, 56), "'AK820'으로 검색하면 나오는 다섯 가지", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "같은 이름,", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 152), "다른 키보드", 46, INK, R + 40, bold=True)
    text(d, (M, 222), "2026년 12월 9일 알리·쿠팡 검색 화면에서 확인한 값", 21, SUB, R)

    rows = [
        ("AK820 (유선)", "24,172원", "이 글 · 2.4만 원대의 정체", GOOD),
        ("AK820 (쿠팡 유통)", "39,300원", "같은 유선, 국내 도착 12/15", INK),
        ("AK820 Pro (3모드)", "68,400~80,800원", "무선 + 스크린, 알리", WARN),
        ("AK820 Pro (쿠팡)", "54,100~57,000원", "무선인데 쿠팡이 더 쌈", WARN),
        ("AK820 MAX V2 (자석축)", "50,500~55,500원", "RT 자석축 · 유선", SUB),
    ]
    y = 274
    d.rounded_rectangle([M, y, R, y + 60 + 74 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = y + 22
    for name, price, note, col in rows:
        d.ellipse([M + 26, ry + 11, M + 40, ry + 25], fill=col)
        text(d, (M + 54, ry), name, 23, INK, 520, bold=True)
        d.text((R - 430, ry), price, font=f(23, True), fill=col, anchor="ra")
        text(d, (R - 400, ry + 2), note, 19, SUB, R - 24)
        ry += 74

    by = y + 96 + 74 * len(rows)
    text(d, (M, by), "값이 갈리는 지점은 세 가지입니다", 24, INK, R, bold=True)
    d.rounded_rectangle([M, by + 42, R, by + 42 + 190], radius=14, fill=TINT)
    items = [
        "무선이냐 — Pro는 2.4GHz·블루투스까지, 기본형은 Type-C 유선",
        "스크린이냐 — Pro에는 상태 표시용 작은 화면이 붙습니다",
        "축이냐 — MAX V2는 자석축(RT), 기본형은 기계축 Red 표시",
    ]
    iy = by + 58
    for it in items:
        d.ellipse([M + 30, iy + 10, M + 40, iy + 20], fill=CORAL)
        iy = para(d, (M + 52, iy), it, 20, INK, R - M - 100, 1.3, tag="v") + 14

    fy = by + 42 + 214
    para(d, (M, fy),
         "정리하면 이렇습니다. 2만 원대에 산다는 것은 '유선 AK820'이고, 무선·스크린이 필요하면 값이 두 배를 넘습니다. 그 두 배 구간에서는 쿠팡이 알리보다 1만~2만 원 쌉니다.",
         20, INK, R, 1.4, tag="sum")

    brand(d, H, "알리익스프레스 · 쿠팡 검색 결과 (2026-12-09)", CORAL)
    out = os.path.join(IMG, "ak820-variants.png")
    img.save(out, optimize=True)
    print(out, img.size)


def cards():
    p1 = Image.open(os.path.join(IMG, "airpods-pro3.jpg"))
    thumb("thumb-airpods-pro3.png", p1, "쿠팡 · 에어팟 프로 3",
          ["28만 원에", "ANC 2배·심박까지"],
          ["정가 369,000원 → 280,130원 (와우·카드 조건)",
           "무료배송 · 모레(12/11) 도착 · 상품평 24,537건",
           ("ANC 2배 · IP57", "에어팟 최초 방진·방수, 케이스까지"),
           ("심박 센서 · 8시간", "워치 없이 운동 기록, ANC 기준 1회 8시간"),
           ("케이블은 별매", "iOS 26·아이폰 15 Pro 이상에서 번역")],
          COBALT)
    og("og-airpods-pro3.png", p1, "쿠팡 · AirPods Pro 3",
       ["에어팟 프로 3", "280,130원"], "369,000원 → 24% · 상품평 24,537건",
       ["ANC 2배", "IP57", "심박", "8시간"], COBALT)

    p2 = Image.open(os.path.join(IMG, "ak820.jpg"))
    thumb("thumb-ak820.png", p2, "알리 · AJAZZ AK820",
          ["2만 4천 원에", "PBT·핫스왑·가스켓"],
          ["61,663원 → 24,172원 (61%)",
           "무료배송 · 12/14~20 도착 · 무료반품",
           ("AK820 vs AK820 Pro", "2만 원대는 유선, Pro는 6.8만~8만"),
           ("쿠팡 최저 39,300원", "같은 유선, 알리가 15,128원 쌈"),
           ("KC 인증 미제공", "한글 각인 없음 · 국내 A/S 없음")],
          CORAL)
    og("og-ak820.png", p2, "알리 · AJAZZ AK820",
       ["AK820", "2만 4,172원"], "61,663원 → 61% · Choice 한정딜 12/13",
       ["PBT", "핫스왑", "가스켓", "75%"], CORAL)


if __name__ == "__main__":
    photos()
    airpods_price()
    airpods_spec()
    airpods_compare()
    ak820_price()
    ak820_spec()
    ak820_variants()
    cards()
