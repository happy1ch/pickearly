#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-10 두 편의 도해·썸네일·OG 카드.

1) Tuya/GIRIER 24GHz mmWave 재실감지 센서 — 알리익스프레스
2) LG 코드제로 오브제컬렉션 A9S + 올인원타워 AX920BWE — 쿠팡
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
SRC = "/workspace/tmp_1210"


def photos():
    im = Image.open(os.path.join(SRC, "S8b555a9aea284bf19e1c9e9d99ac6f1dT.jpg")).convert("RGB")
    im.thumbnail((1000, 1000), Image.LANCZOS)
    im.save(os.path.join(IMG, "presence-sensor.jpg"), quality=92, optimize=True)
    print("presence-sensor.jpg", im.size)

    im = Image.open(os.path.join(SRC, "a9s_800x800ex.jpg")).convert("RGB")
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(IMG, "lg-a9s.jpg"), quality=94, optimize=True)
    print("lg-a9s.jpg", im.size)


def row_table(d, y, head, rows, widths, accent=INK, h=52, sz=21):
    """간단한 3열 표. widths = (w1, w2, w3)."""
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
            text(d, (x + 14, y + 14), str(c), sz, col, x + widths[i] - 8)
            x += widths[i]
        y += h - 4
    return y


# ------------------------------------------------------------------ 알리 1-A
def presence_price():
    H = 1230
    img, d = canvas(H)
    text(d, (M, 56), "알리 · Tuya GIRIER 24GHz 재실감지 센서", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "1만 2,840원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "5,940원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 10일 오전, 알리익스프레스 상품 페이지(1005011692713548)에서 직접 확인", 22, SUB, R)

    y = 286
    d.rounded_rectangle([M, y, R, y + 244], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "Zigbee 24G mmWave · TYPE4(Tuya Zigbee) 기준", 22, SUB)
    sw = text(d, (M + 30, y + 58), "12,840원", 40, SUB, bold=True)
    d.line([(M + 28, y + 92), (M + 28 + sw + 4, y + 92)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 114), "54% 할인 · Choice 한정딜", 23, CORAL, bold=True)
    text(d, (M + 30, y + 152), "12/13 23:59 종료 · 19개 남음", 20, SUB)
    text(d, (M + 30, y + 186), "배송 12/15~20 · 1만 원 이상 무료배송", 20, SUB)

    text(d, (M + 470, y + 18), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 54), "5,940원", font=f(66, True), fill=GOOD)
    text(d, (M + 472, y + 144), "−6,900원 (54%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 184), "10,000+ 판매 · 평점 4.9 (957)", 20, SUB)

    text(d, (M, y + 276), "값을 만드는 조건", 25, INK, R, bold=True)
    by = y + 318
    rows = [
        ("정가", "12,840원", "할인 전 표시가"),
        ("Choice 한정딜", "−6,900원", "12/13 23:59까지"),
        ("최종 상품가", "5,940원", "옵션·색상 따라 다름"),
        ("배송비", "1만 원 미만이면 별도", "장바구니에서 확인"),
        ("관부가세", "없음(1만 원대)", "목록가에 포함"),
    ]
    d.rounded_rectangle([M, by, R, by + 60 + 56 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = by + 22
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 330, ry), b, font=f(22, True), fill=GOOD if "5,940" in b or "−6,900" in b else INK)
        text(d, (M + 640, ry), c, 20, SUB)
        ry += 56
    brand(d, H, "확인 2026-12-10", CORAL)
    img.save(os.path.join(IMG, "presence-price.png"), optimize=True)
    print("presence-price.png", img.size)


def presence_versions():
    H = 1210
    img, d = canvas(H)
    text(d, (M, 56), "알리 · 같은 상품, 6가지 버전", 27, CORAL, R, bold=True)
    text(d, (M - 2, 98), "사는 사람이 가장 많이", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "헷갈리는 지점", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "상품 페이지의 6가지 옵션을 한국어로 옮긴 표", 22, SUB, R)

    rows = [
        ("TYPE1", "PIR(적외선)", "Z2M", "Zigbee2MQTT", "필요", "없음"),
        ("TYPE2", "PIR(적외선)", "Tuya", "Smart Life", "필요", "없음"),
        ("TYPE3", "24G 레이더", "Z2M", "Zigbee2MQTT", "필요", "없음"),
        ("TYPE4", "24G 레이더", "Tuya", "Smart Life", "필요", "없음"),
        ("TYPE5", "24G 레이더", "Z2M", "Zigbee2MQTT", "필요", "포함"),
        ("TYPE6", "24G 레이더", "Tuya", "Smart Life", "필요", "포함"),
    ]
    y = 288
    widths = (120, 200, 120, 250, 130, 180)
    y = row_table(
        d, y, ("옵션", "센서", "규격", "쓰는 앱", "허브", "브래킷"), rows, widths, h=56, sz=21
    )

    y += 26
    d.rounded_rectangle([M, y, R, y + 210], radius=14, fill=WARN_BG, outline=WARN, width=2)
    text(d, (M + 26, y + 22), "구매 전 확인 — 표 아래 경고문 그대로", 23, WARN, bold=True)
    para(d, (M + 26, y + 62), "① 모든 버전은 Zigbee 허브가 필요하고, 허브는 들어 있지 않습니다.", 22, INK, R - M - 52, 1.5, tag="v1")
    para(d, (M + 26, y + 108), "② Z2M 버전은 Smart Life·Tuya 앱에서 아예 보이지 않습니다(허브 필요).", 22, INK, R - M - 52, 1.5, tag="v2")
    para(d, (M + 26, y + 154), "③ Tuya Zigbee 버전은 Tuya 계열 허브에서만 동작합니다.", 22, INK, R - M - 52, 1.5, tag="v3")

    y += 240
    stat_row(d, y, [("5,940원", "TYPE4(레이더·Tuya)"), ("10,000+", "누적 판매"), ("4.9 / 957", "평점 / 후기")], CORAL)
    brand(d, H, "확인 2026-12-10", CORAL)
    img.save(os.path.join(IMG, "presence-versions.png"), optimize=True)
    print("presence-versions.png", img.size)


def presence_range():
    H = 1120
    img, d = canvas(H)
    text(d, (M, 56), "알리 · 무엇을 얼마나 보는가", 27, CORAL, R, bold=True)
    text(d, (M - 2, 98), "움직임만 보는 센서와", 44, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "사람이 있는지를 보는 센서", 44, INK, R + 40, bold=True)
    text(d, (M, 224), "제조사 표기 스펙과 상품 이미지에 적힌 값을 그대로 옮김", 22, SUB, R)

    y = 280
    d.rounded_rectangle([M, y, R, y + 250], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 28, y + 22), "24GHz 레이더 (이 글의 제품)", 23, CORAL, bold=True)
    para(d, (M + 28, y + 62), "움직임 3.5~5m · 정지 1.5~3m · 감지각 110°(상품 이미지는 120°로 표기)", 22, INK, R - M - 56, 1.45, tag="r1")
    para(d, (M + 28, y + 118), "숨만 쉬고 앉아 있어도 '있음'으로 잡는 것이 목적. 벽·문 너머는 보지 못합니다.", 21, SUB, R - M - 56, 1.45, tag="r2")
    text(d, (M + 28, y + 196), "표기값은 판매 페이지 스펙 표 기준 · 실제 거리는 설치 높이·각도에 따라 달라집니다", 19, SUB, R - M - 56)

    y += 286
    text(d, (M, y), "같은 날 알리에서 본 값", 25, INK, R, bold=True)
    y += 44
    rows = [
        ("Aqara FP2", "140,580원", "Wi-Fi · 구역 4개 · 홈킷"),
        ("Aqara FP1", "52,500원", "Zigbee · 24G 레이더"),
        ("이 제품 24G", "5,940원", "Zigbee · 조도 센서 포함"),
        ("PIR 센서(TYPE1)", "4,650원", "움직임만 · 정지 감지 없음"),
    ]
    d.rounded_rectangle([M, y, R, y + 60 + 62 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = y + 20
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 300, ry), b, font=f(22, True), fill=GOOD if "5,940" in b else INK)
        text(d, (M + 470, ry), c, 20, SUB)
        ry += 62
    brand(d, H, "확인 2026-12-10", CORAL)
    img.save(os.path.join(IMG, "presence-range.png"), optimize=True)
    print("presence-range.png", img.size)


# ------------------------------------------------------------------ 쿠팡 2-A
def a9s_price():
    H = 1240
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · LG 코드제로 오브제컬렉션 A9S + 올인원타워 AX920BWE", 25, COBALT, R, bold=True)
    text(d, (M - 2, 96), "118만 원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "70만 원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 10일 오전, 쿠팡 파트너스 상품 정보와 쿠팡 상품 페이지에서 직접 확인", 22, SUB, R)

    y = 286
    d.rounded_rectangle([M, y, R, y + 244], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "본체 O920BWE + 올인원타워 4.0 T-ST4WL · 카밍베이지", 21, SUB)
    sw = text(d, (M + 30, y + 58), "1,180,000원", 38, SUB, bold=True)
    d.line([(M + 28, y + 92), (M + 28 + sw + 4, y + 92)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 114), "43% 할인 · 카드 결제 시", 24, COBALT, bold=True)
    text(d, (M + 30, y + 152), "무료배송·무료반품 · 모레(토) 12/12 도착", 20, SUB)
    text(d, (M + 30, y + 186), "상품평 2,054건 · 한 달 1,000명 이상 구매", 20, SUB)

    text(d, (M + 470, y + 18), "카드 결제가", 22, GOOD, bold=True)
    d.text((M + 468, y + 54), "661,790원", font=f(58, True), fill=GOOD)
    text(d, (M + 472, y + 138), "−518,210원 (43%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 178), "표시가 700,420원(40%)", 20, SUB)

    text(d, (M, y + 276), "값을 만드는 조건", 25, INK, R, bold=True)
    by = y + 318
    rows = [
        ("정가", "1,180,000원", "LG전자 권장 판매가"),
        ("표시가", "700,420원", "카드 조건 전(40%)"),
        ("카드 결제가", "661,790원", "KB·신한·BC·농협·하나·삼성"),
        ("적립", "최대 7,004원", "쿠페이 머니 결제 시"),
        ("도착", "모레(토) 12/12", "13시간 34분 내 주문"),
    ]
    d.rounded_rectangle([M, by, R, by + 60 + 56 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = by + 22
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((M + 330, ry), b, font=f(22, True), fill=GOOD if "661,790" in b else INK)
        text(d, (M + 660, ry), c, 20, SUB)
        ry += 56
    brand(d, H, "확인 2026-12-10", COBALT)
    img.save(os.path.join(IMG, "a9s-price.png"), optimize=True)
    print("a9s-price.png", img.size)


def a9s_spec():
    H = 1080
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · LG 코드제로 A9S AX920BWE", 27, COBALT, R, bold=True)
    text(d, (M - 2, 98), "70만 원에 들어온", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "숫자 일곱 개", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "LG전자 사양 표기와 다나와 제품 정보에서 확인", 22, SUB, R)

    y = 288
    boxes = [
        ("280W", "최대 흡입력"),
        ("2.49kg", "본체 무게"),
        ("30분", "표준 모드(배터리 1개)"),
        ("240분", "완충 시간"),
        ("30초", "먼지통 비우기"),
        ("2.5L", "먼지봉투"),
        ("5단계", "미세먼지 차단"),
    ]
    bw = (R - M - 2 * 18) // 3
    for i, (big, small) in enumerate(boxes):
        cx = M + (i % 3) * (bw + 18)
        cy = y + (i // 3) * 150
        d.rounded_rectangle([cx, cy, cx + bw, cy + 128], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (cx + 20, cy + 26), big, 34, INK, cx + bw - 14, bold=True)
        text(d, (cx + 20, cy + 82), small, 20, SUB, cx + bw - 14)

    y += 3 * 150 + 14
    d.rounded_rectangle([M, y, R, y + 168], radius=14, fill=WARN_BG, outline=WARN, width=2)
    text(d, (M + 26, y + 22), "여기서 갈립니다 — 배터리 한 개", 23, WARN, bold=True)
    para(d, (M + 26, y + 62), "터보 6분 · 강 10분 · 표준 30분(흡입구 미장착 기준). 파워 드라이브 흡입구를 끼우면 표준 20분으로 줄고, 완충에 4시간이 걸립니다.", 21, INK, R - M - 52, 1.5, tag="s1")
    para(d, (M + 26, y + 118), "집 전체를 한 번에 돌리는 집이라면 배터리 추가 구매 값을 함께 계산하십시오.", 21, WARN, R - M - 52, 1.5, tag="s2")
    brand(d, H, "확인 2026-12-10", COBALT)
    img.save(os.path.join(IMG, "a9s-spec.png"), optimize=True)
    print("a9s-spec.png", img.size)


def a9s_compare():
    H = 1010
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · 같은 날 함께 본 무선청소기", 27, COBALT, R, bold=True)
    text(d, (M - 2, 98), "70만 원대에서", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "무엇과 견줘야 하나", 46, INK, R + 40, bold=True)
    text(d, (M, 226), "쿠팡 파트너스 상품 검색에 표시된 값(2026-12-10 오전)", 22, SUB, R)

    rows = [
        ("LG 코드제로 A9S 세트", "661,790", "이 글 · 카드가 · 타워 포함"),
        ("샤크 에보파워 부스트+", "672,990", "타워 없음"),
        ("LG 코드제로 A7 Core", "653,600", "하위 모델"),
        ("샤크 파워클린", "590,520", "스틱 단품"),
        ("LG 코드제로 AI A9 세트", "933,990", "AI 먼지감지"),
    ]
    y = 288
    d.rounded_rectangle([M, y, R, y + 62 + 66 * len(rows)], radius=14, fill=CARD, outline=LINE, width=2)
    ry = y + 20
    for a, b, c in rows:
        text(d, (M + 24, ry), a, 23, INK, bold=True)
        d.text((M + 470, ry), b + "원", font=f(23, True), fill=GOOD if "661,790" in b else INK)
        text(d, (M + 700, ry), c, 20, SUB)
        ry += 66

    y += 62 + 66 * len(rows) + 26
    para(d, (M, y), "같은 값대에서 A9S 세트의 자리는 '올인원타워(먼지 비움·충전·보관)를 포함한 유일한 70만 원대'입니다. 타워가 필요 없으면 스틱 단품이 10만 원 이상 싸고, AI 먼지감지를 원하면 20만 원을 더 내야 합니다.", 22, INK, R - M, 1.5, tag="c1")
    brand(d, H, "확인 2026-12-10", COBALT)
    img.save(os.path.join(IMG, "a9s-compare.png"), optimize=True)
    print("a9s-compare.png", img.size)


def mks():
    sp = Image.open(os.path.join(SRC, "S8b555a9aea284bf19e1c9e9d99ac6f1dT.jpg")).convert("RGB")
    lp = Image.open(os.path.join(SRC, "a9s_800x800ex.jpg")).convert("RGB")

    thumb("thumb-presence.png", sp, "ALI · 24GHz 재실감지 센서",
          ["재실감지 센서", "5,940원"],
          ["Aqara FP2 14만 원 대신 · Zigbee 허브 필요",
           "10,000+ 판매 · 평점 4.9 (957건)",
           ("24GHz 레이더", "숨만 쉬어도 잡는 정지 감지"),
           ("6가지 버전", "Z2M인지 Tuya인지 먼저 확인")],
          CORAL)

    thumb("thumb-a9s.png", lp, "COUPANG · LG 코드제로 A9S",
          ["A9S 세트", "66만 원"],
          ["올인원타워 포함 · 1,180,000 → 661,790원(43%)",
           "상품평 2,054 · 280W · 배터리 1개",
           ("타워 포함", "먼지 비움 30초 · 2.5L 봉투"),
           ("단종 표시", "재고 소진 전에 판단")],
          COBALT)

    og("og-presence.png", sp, "알리 · Tuya 24GHz 재실감지 센서",
       ["재실감지 센서", "5,940원"], "Aqara 14만 원 대신 · 허브 필요 · 4.9(957)",
       ["10,000+ 판매", "CHOICE 한정딜", "12/13 종료"], CORAL)

    og("og-a9s.png", lp, "쿠팡 · LG 코드제로 A9S AX920BWE",
       ["A9S 세트 66만 원", "타워까지 포함"], "1,180,000 → 661,790원(43%) · 상품평 2,054",
       ["올인원타워 4.0", "먼지 비움 30초", "단종 표시"], COBALT)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    photos()
    presence_price()
    presence_versions()
    presence_range()
    a9s_price()
    a9s_spec()
    a9s_compare()
    mks()
