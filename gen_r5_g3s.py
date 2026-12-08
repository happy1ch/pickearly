#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-08 두 편의 도해·썸네일·OG 카드.

1) LG 코드제로 R5 로봇청소기 R585WKA (쿠팡)
2) GMKtec G3S N95 미니PC (알리)
"""
import os

from PIL import Image

from gen_nabien_baseus import (
    BOLD, CARD, COBALT, COBALT_D, CORAL, CORAL_D, GOOD, GOOD_BG, INK, LINE, M, PAPER, R,
    SUB, TINT, WARN, WARN_BG, brand, canvas, f, para, stat_row, text, thumb, og, wrap,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")
SHOTS = "/workspace/browser"
TMP = "/workspace/tmp_g3s"


def bullets(d, x, y, items, maxw, sz=19, lead=1.32, gap=12, tag="col"):
    """두 칸 목록 — 넘치면 줄바꿈해서 다음 항목을 아래로 내린다."""
    for s in items:
        for line in wrap(d, "· " + s, sz, maxw):
            text(d, (x, y), line, sz, INK, x + maxw, tag=tag)
            y += int(sz * lead)
        y += gap
    return y


def photos():
    im = Image.open(os.path.join(SHOTS, "lg-r5-coupang-2026-12-08-101222.png")).convert("RGB")
    im.save(os.path.join(IMG, "lg-r5.jpg"), quality=94, optimize=True)
    print("lg-r5.jpg", im.size)
    im = Image.open(os.path.join(TMP, "S175f3092bc0d4fdaa3b6a469c2b0ca40z.jpg")).convert("RGB")
    im.thumbnail((820, 820), Image.LANCZOS)
    im.save(os.path.join(IMG, "g3s-minipc.jpg"), quality=92, optimize=True)
    print("g3s-minipc.jpg", im.size)


# ---------------------------------------------------------------- 1-A R5 가격
def r5_price():
    H = 1460
    img, d = canvas(H)
    text(d, (M, 56), "쿠팡 · LG 코드제로 R5 로봇청소기 R585WKA1", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "90만 원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "49만 원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 8일 오전, 쿠팡 상품 페이지(7708730430)에서 직접 확인", 23, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "정가 · 카밍베이지 · R585WKA1", 22, SUB)
    sw = text(d, (M + 30, y + 56), "900,000원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "43% 할인", 24, COBALT, bold=True)
    text(d, (M + 30, y + 150), "무료배송 · 무료반품 · 모레(목) 12/10 도착", 20, SUB)
    text(d, (M + 30, y + 184), "상품평 1,633건 · 한 달 800명 이상 구매", 20, SUB)

    text(d, (M + 470, y + 16), "카드에 따라", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "490,000원", font=f(62, True), fill=GOOD)
    text(d, (M + 472, y + 140), "최고 1,215,000원의 2.39배 차이", 24, GOOD, bold=True)
    text(d, (M + 472, y + 180), "같은 모델, 판매자 15곳 (쿠팡이 최저)", 20, SUB)

    text(d, (M, y + 268), "결제 카드 한 장으로 1만 7,780원이 갈립니다", 25, INK, R, bold=True)
    by = y + 310
    d.rounded_rectangle([M, by, R, by + 236], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("BC · 농협 · 하나 · 삼성카드", "490,000원", "가장 낮은 값", GOOD),
        ("신한카드", "504,760원", "+14,760원", INK),
        ("KB국민카드 · 와우카드", "507,780원", "+17,780원", INK),
        ("카드 할인 없이", "513,000원", "+23,000원", SUB),
    ]
    ry = by + 20
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 22, INK, bold=True)
        d.text((R - 320, ry), b, font=f(23, True), fill=col, anchor="ra")
        text(d, (R - 296, ry + 3), c, 19, SUB, R - 24)
        ry += 44
    text(d, (M + 6, by + 200), "표시가 507,780원은 KB국민카드 기준입니다 — 결제 전 카드사를 한 번 보십시오", 19, COBALT_D, R - 24)

    sy = by + 250
    text(d, (M, sy), "판매자 15곳 — 쿠팡이 가장 싸고 가장 빠릅니다", 25, INK, R, bold=True)
    d.rounded_rectangle([M, sy + 42, R, sy + 42 + 288], radius=14, fill=TINT)
    sellers = [
        ("쿠팡 (로켓배송) · 모레(목) 도착 · 평가 98%", "507,780원", GOOD),
        ("올유원트 · 무료배송", "516,000원", INK),
        ("인피니홈 · 투시즌", "519,840 · 532,500원", INK),
        ("로켓가전 · 컴퓨존", "555,000 · 556,850원", INK),
        ("케이블랙 · 우정", "698,530 · 790,000원", INK),
        ("시티바이트 · 같은 모델", "1,215,000원", WARN),
    ]
    ry = sy + 58
    for name, price, col in sellers:
        text(d, (M + 24, ry), name, 21, INK, 600)
        d.text((R - 24, ry), price, font=f(22, True), fill=col, anchor="ra")
        ry += 44

    cy = sy + 352
    d.rounded_rectangle([M, cy, R, cy + 118], radius=12, fill=GOOD_BG)
    text(d, (M + 24, cy + 16), "쿠팡 안심케어 — 5년 연장이 6,700원", 21, GOOD, bold=True)
    para(d, (M + 24, cy + 50), "3년 30만 원 한도 5,000원 / 3년 50만 원 5,800원 / 5년 30만 원 6,000원 / 5년 50만 원 6,700원. 기본 보증 1년에 얹는 값입니다.", 19, INK, R - 48, 1.35, tag="care")

    brand(d, H, "쿠팡 상품 페이지 · 쿠팡 파트너스 (2026-12-08)", COBALT)
    out = os.path.join(IMG, "lg-r5-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-B R5 사양
def r5_spec():
    H = 1250
    img, d = canvas(H)
    text(d, (M, 56), "LG 코드제로 R5 R585WKA1 — 49만 원에 들어온 것", 27, COBALT, R, bold=True)
    text(d, (M - 2, 96), "흡입·물걸레·먼지비움을", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "타워 하나에 묶은 값", 50, INK, R + 40, bold=True)

    stat_row(d, 236, [("2,700Pa", "최대 흡입력 · 4단계"), ("140분", "약 모드 (터보 60분)"),
                      ("0.4L + 0.28L", "먼지통 · 물통"), ("3.1kg", "본체 (타워 5.4kg)")])

    cols_y = 400
    d.rounded_rectangle([M, cols_y, R, cols_y + 336], radius=14, fill=CARD, outline=LINE, width=2)
    left = [
        "LiDAR + 자이로 + 적외선 + 범퍼",
        "2D 지도 · 구역 지정 · 금지구역",
        "물걸레 직진형 (회전판 없음)",
        "전자식 펌프로 물 4단계 자동 공급",
        "카펫 감지 · 스마트 터보",
        "LG ThinQ 앱 · 예약 · 원격 수동주행",
    ]
    right = [
        "올인원타워 자동 먼지비움 (2L 봉투)",
        "먼지봉투 UVC LED 살균 (12시간 주기)",
        "청소 후 스스로 복귀·충전 (300분)",
        "본체 342×342×94.5mm · 통과높이 10cm",
        "KC R-R-LGE-R5VCW / 타워 R-R-LGE-TRB5",
        "출시 2023년 11월 · 본체 중국, 타워 한국",
    ]
    text(d, (M + 24, cols_y + 20), "주행·청소", 23, INK, bold=True)
    text(d, (M + 520, cols_y + 20), "타워·인증", 23, INK, bold=True)
    bullets(d, M + 24, cols_y + 68, left, 440, 19, gap=14)
    bullets(d, M + 520, cols_y + 68, right, 440, 19, gap=14)

    ny = cols_y + 366
    d.rounded_rectangle([M, ny, R, ny + 190], radius=12, fill=WARN_BG)
    text(d, (M + 24, ny + 18), "이 값에 없는 것 — 100만 원대 모델과 갈리는 지점", 21, WARN, bold=True)
    para(d, (M + 24, ny + 54), "물걸레 자동 세척·건조 없음(직접 빨아 말려야 함) · 물걸레 패드가 도는 회전 방식 아님 · 카메라/AI 객체인식 없음(장애물은 범퍼·적외선으로 피함) · 물걸레 자동 리프팅 없음(카펫에서는 걸레를 떼야 함).", 19, INK, R - 48, 1.4, tag="gaps")

    fy = ny + 220
    para(d, (M, fy), "흡입력 2,700Pa는 다나와·에누리 표기값입니다. LG전자 제품 페이지는 R5의 Pa 수치를 공개하지 않고 30W 소비전력만 적습니다. 물걸레 세척·건조 미지원은 LG전자 로봇청소기 안내 페이지에서 확인했습니다.", 19, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "LG전자 제품 페이지 · 다나와 · 쿠팡 (2026-12-08)", COBALT)
    out = os.path.join(IMG, "lg-r5-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 1-C R5 비교
def r5_compare():
    H = 1240
    img, d = canvas(H)
    text(d, (M, 56), "2026년 12월 8일 쿠팡 '함께 비교하면 좋을 상품'에서 함께 본 값", 24, COBALT, R, bold=True)
    text(d, (M - 2, 96), "같은 50만 원대,", 48, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "무엇을 고를 수 있나", 48, INK, R + 40, bold=True)

    rows = [
        ("LG 코드제로 R5 (이 글)", "507,780", "흡입+물걸레 · 먼지비움 · LG A/S", GOOD),
        ("로보락 S8 Pro Plus", "479,000", "흡입 전용 · 먼지비움 · 후기 391건", INK),
        ("샤오미 H50 Pro", "498,800", "흡입+물걸레 · 후기 85건", INK),
        ("에브리봇 Q7 PLUS", "543,510", "국내 브랜드 · 후기 38건", INK),
        ("드리미 L40s Pro Ultra", "629,100", "물걸레 세척·건조까지 자동", INK),
        ("LG 로보킹 AI B94AHB", "954,810", "AI 객체인식 · 물걸레 세척·건조", INK),
        ("삼성 Bespoke AI 스팀 VR70F00AGG", "1,056,650", "스팀 물걸레 · 자동 먼지비움", INK),
        ("틴도우 BR151", "124,060", "가장 싼 축 · 후기 3,786건", SUB),
    ]
    y = 236
    d.rounded_rectangle([M, y, R, y + 40 + len(rows) * 66], radius=14, fill=CARD, outline=LINE, width=2)
    ry = y + 34
    for name, price, note, col in rows:
        text(d, (M + 24, ry), name, 20, INK, 460, bold=True)
        d.text((R - 24, ry), price, font=f(24, True), fill=col, anchor="ra")
        text(d, (M + 478, ry + 4), note, 18, SUB, R - 190)
        ry += 66

    cy = y + 40 + len(rows) * 66 + 26
    d.rounded_rectangle([M, cy, R, cy + 200], radius=12, fill=TINT)
    text(d, (M + 24, cy + 18), "49만 원의 자리", 22, COBALT_D, bold=True)
    para(d, (M + 24, cy + 54), "물걸레 '세척·건조까지 자동'을 포기하면 49만 원, 그 자동화를 사려면 62만~106만 원입니다. 12만 원대(틴도우)는 A/S 창구가 국내에 없고, 47만~50만 원대(로보락·샤오미)는 브랜드는 있지만 물걸레 관리 편의가 다릅니다.", 19, INK, R - 48, 1.42, tag="pos")

    fy = cy + 232
    para(d, (M, fy), "값은 2026년 12월 8일 오전 쿠팡 화면의 카드 할인가입니다. 로보락·에브리봇·드리미·삼성은 KB국민카드가, 나머지는 표시가 기준이며 조건에 따라 달라집니다.", 18, SUB, R - M, 1.5, tag="foot2")

    brand(d, H, "쿠팡 상품 페이지 · 같은 날 함께 본 상품 (2026-12-08)", COBALT)
    out = os.path.join(IMG, "lg-r5-compare.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-A G3S 가격
def g3s_price():
    H = 1300
    img, d = canvas(H)
    text(d, (M, 56), "알리 · GMKtec G3S 미니PC (N95 · 8GB)", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "25만 9,114원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "20만 4,271원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 230), "2026년 12월 8일 오전, 알리 한국 사이트 상품 페이지(1005009999376748)에서 확인", 22, SUB, R)

    y = 288
    d.rounded_rectangle([M, y, R, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "8GB RAM · 128GB SSD · EU 플러그", 22, SUB)
    sw = text(d, (M + 30, y + 56), "259,114원", 42, SUB, bold=True)
    d.line([(M + 28, y + 90), (M + 28 + sw + 4, y + 90)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 112), "21% 할인", 24, CORAL, bold=True)
    text(d, (M + 30, y + 150), "무료배송 · 무료반품 · 12/13~17 도착", 20, SUB)
    text(d, (M + 30, y + 184), "5,000+ 판매 · 4.8 (459건) · 판매자 98.3%", 20, SUB)

    text(d, (M + 470, y + 16), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "204,271원", font=f(62, True), fill=GOOD)
    text(d, (M + 472, y + 140), "−54,843원 (21%)", 26, GOOD, bold=True)
    text(d, (M + 472, y + 180), "6,000원 쿠폰(5만 원 이상) 적용 시 198,271원", 19, SUB)

    text(d, (M, y + 268), "저장장치만 바꾼 값 — 1만 820원의 차이", 25, INK, R, bold=True)
    by = y + 310
    d.rounded_rectangle([M, by, R, by + 200], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("8GB / 128GB", "204,271원", "259,114원 → 21% · 가장 싼 구성", GOOD),
        ("8GB / 256GB", "215,091원", "261,923원 → 18% · +10,820원", INK),
    ]
    ry = by + 24
    for a, b, c, col in rows:
        text(d, (M + 24, ry), a, 23, INK, bold=True)
        d.text((R - 330, ry), b, font=f(26, True), fill=col, anchor="ra")
        text(d, (R - 306, ry + 5), c, 18, SUB, R - 24)
        ry += 62
    text(d, (M + 6, by + 152), "128GB는 윈도 11과 프로그램을 깔면 40~60GB가 남습니다 — 256GB가 1만 원 차이면 그쪽", 19, COBALT_D, R - 24)

    cy = by + 232
    d.rounded_rectangle([M, cy, R, cy + 150], radius=12, fill=TINT)
    text(d, (M + 24, cy + 18), "같은 GMKtec, 다른 페이지 — 여기서 값이 갈립니다", 21, COBALT_D, bold=True)
    para(d, (M + 24, cy + 54), "G3 Plus(N150)는 목록에 217,200원으로 뜨지만, 그 값은 RAM·SSD·운영체제가 빠진 '베어본'입니다. 같은 8GB/128GB를 고르면 321,600원이 됩니다. G3S(204,271원)와 117,329원 차이입니다.", 19, INK, R - 48, 1.42, tag="bait")

    fy = cy + 180
    para(d, (M, fy), "환율에 따라 원화 표시가 달라집니다. 204,271원은 결제 화면 기준이며, 쿠폰은 조건(5만 원 이상)이 붙습니다.", 18, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "알리익스프레스 상품 페이지 (2026-12-08)", CORAL)
    out = os.path.join(IMG, "g3s-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-B G3S 사양
def g3s_spec():
    H = 1330
    img, d = canvas(H)
    text(d, (M, 56), "GMKtec G3S N95 — 20만 원에 들어온 것", 27, CORAL, R, bold=True)
    text(d, (M - 2, 96), "책상 한 뼘에", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "윈도 11 프로를 넣은 상자", 50, INK, R + 40, bold=True)

    stat_row(d, 236, [("N95 4코어", "3.4GHz · 6W TDP"), ("8GB DDR4", "SODIMM 1슬롯"),
                      ("M.2 2280", "PCIe Gen3 · 8TB까지"), ("Win 11 Pro", "정품 사전 설치")], accent=CORAL)

    cols_y = 400
    d.rounded_rectangle([M, cols_y, R, cols_y + 400], radius=14, fill=CARD, outline=LINE, width=2)
    left = [
        "저장장치 2개: M.2 2280(NVMe) + M.2 2242(SATA)",
        "메모리 SODIMM 1슬롯 — 8GB 하나, 교체로 16GB",
        "WiFi5 · 블루투스 5.0 · 유선 랜 포트",
        "USB 3.0 2개 · HDMI 출력 (판매자 도해)",
        "팬 쿨링 · 측면 통풍구",
        "220V · EU형 플러그 (둥근 2핀)",
    ]
    right = [
        "운영체제: Windows 11 Pro 사전 설치",
        "운영체제 초기화 후 드라이버 직접 설치",
        "인증: FCC ID 2AXUD-G3S · KC 표기 없음",
        "배송: 무료 · 12/13~17 · CJ대한통운/ePOST",
        "반품: 무료 · 분실·파손 환불 · 30일 미도착 환불",
        "판매자: GMKtec Global Choice Store 98.3%",
    ]
    text(d, (M + 24, cols_y + 20), "안쪽", 23, INK, bold=True)
    text(d, (M + 520, cols_y + 20), "사는 조건", 23, INK, bold=True)
    bullets(d, M + 24, cols_y + 68, left, 440, 19, gap=14)
    bullets(d, M + 520, cols_y + 68, right, 440, 19, gap=14)

    ny = cols_y + 430
    d.rounded_rectangle([M, ny, R, ny + 176], radius=12, fill=WARN_BG)
    text(d, (M + 24, ny + 18), "이 값에 없는 것 — 30만 원대와 갈리는 지점", 21, WARN, bold=True)
    para(d, (M + 24, ny + 54), "램 8GB 고정(1슬롯) · 그래픽은 내장 UHD(게임·4K 편집 불가) · KC 인증 표기 없음 · 국내 A/S 창구 없음 · 윈도는 '사전 설치'이며 초기화 후 드라이버를 직접 잡아야 함.", 19, INK, R - 48, 1.42, tag="gaps")

    fy = ny + 206
    para(d, (M, fy), "스펙은 알리 판매 페이지 표기와 판매자 도해(분해도)에서 확인했습니다. 후기 중에는 8GB/256GB 구성이 '180,000원대 초반'에 팔렸다는 기록도 있어, 지금 값이 역대 최저가는 아닙니다.", 19, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "알리익스프레스 상품 페이지 · 판매자 도해 (2026-12-08)", CORAL)
    out = os.path.join(IMG, "g3s-spec.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 2-C G3S 함정
def g3s_bait():
    H = 1180
    img, d = canvas(H)
    text(d, (M, 56), "알리에서 같은 이름이 20만 원과 32만 원으로 보이는 이유", 24, CORAL, R, bold=True)
    text(d, (M - 2, 96), "217,200원은", 48, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "껍데기값입니다", 48, INK, R + 40, bold=True)

    y = 236
    d.rounded_rectangle([M, y, R, y + 384], radius=14, fill=CARD, outline=LINE, width=2)
    rows = [
        ("G3 Plus (N150) 목록 표시가", "217,200원", "RAM·SSD·OS 없음 (베어본)", WARN),
        ("G3 Plus (N150) 8GB/128GB 선택 시", "321,600원", "실제로 쓸 수 있는 구성", INK),
        ("G3S (N95) 8GB/128GB", "204,271원", "RAM·SSD·윈도 11 프로 포함", GOOD),
    ]
    ry = y + 30
    for a, b, c, col in rows:
        text(d, (M + 28, ry), a, 21, INK, 560, bold=True)
        d.text((R - 28, ry - 4), b, font=f(28, True), fill=col, anchor="ra")
        text(d, (M + 28, ry + 30), c, 18, SUB, 640)
        ry += 88
    d.line([(M + 28, y + 276), (R - 28, y + 276)], fill=LINE, width=2)
    text(d, (M + 28, y + 294), "G3 Plus 8GB/128GB − G3S 8GB/128GB", 21, INK, bold=True)
    d.text((R - 28, y + 288), "117,329원", font=f(34, True), fill=CORAL_D, anchor="ra")
    text(d, (M + 28, y + 340), "N150이 N95보다 나은 폭은 실사용에서 한 자릿수~10% 수준입니다", 18, SUB, R - 56)

    cy = y + 412
    d.rounded_rectangle([M, cy, R, cy + 230], radius=12, fill=TINT)
    text(d, (M + 24, cy + 18), "목록에서 값을 볼 때 지킬 것 세 가지", 21, COBALT_D, bold=True)
    items = [
        "① 옵션을 'NO RAM NO SSD' 그대로 두고 본 금액인지 본다 — 알리는 기본 옵션이 베어본인 경우가 있습니다.",
        "② 결제 화면에서 Color(플러그)와 Bundle(램·SSD)을 다시 확인한다. 선택을 바꾸면 금액이 즉시 오릅니다.",
        "③ 같은 브랜드 안에서도 G3S·G3 Plus·G10이 다른 CPU입니다. N95(6W) / N150(6W) / 라이젠 5 3500U(15W).",
    ]
    yy = cy + 58
    for s in items:
        yy = para(d, (M + 24, yy), s, 19, INK, R - 48, 1.35, tag="item") + 6

    fy = cy + 262
    para(d, (M, fy), "값은 2026년 12월 8일 알리 한국 사이트에서 옵션을 직접 바꿔 확인한 값입니다. 세일·쿠폰은 기간이 정해져 있습니다.", 18, SUB, R - M, 1.5, tag="foot")

    brand(d, H, "알리익스프레스 상품 페이지 · G3 Plus 옵션 (2026-12-08)", CORAL)
    out = os.path.join(IMG, "g3s-bait.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    photos()
    for fn in (r5_price, r5_spec, r5_compare, g3s_price, g3s_spec, g3s_bait):
        fn()

    r5 = Image.open(os.path.join(IMG, "lg-r5.jpg")).convert("RGB")
    thumb(
        "thumb-lg-r5-robot-vacuum.png", r5,
        "쿠팡 · LG 코드제로 R5 · 49만 원",
        ["49만 원에", "흡입·물걸레", "먼지비움까지"],
        ["2,700Pa · 140분 · 자동 먼지비움 2L · 무료배송",
         "900,000 → 490,000원 (BC·농협·하나·삼성) · 1,633건 4.5",
         ("카드 한 장에 1만 7,780원", "판매자 15곳은 최고 121만 원"),
         ("물걸레는 빨아야 한다", "세척·건조 자동 없음 · 2023년 모델"),
         ("맞는 집, 맞지 않는 집", "거실 넓이·카펫·소음 먼저 확인")],
        COBALT,
    )
    og(
        "og-lg-r5-robot-vacuum.png", r5,
        "쿠팡 · LG 코드제로 R5 로봇청소기 R585WKA1",
        ["49만 원에 흡입·물걸레", "먼지비움까지"],
        "900,000 → 490,000원 (BC·농협·하나·삼성) · 무료배송 · 12/10 도착",
        ["2,700Pa", "140분", "자동 먼지비움", "4.5 (1,633)"],
        COBALT,
    )

    g3 = Image.open(os.path.join(IMG, "g3s-minipc.jpg")).convert("RGB")
    thumb(
        "thumb-g3s-minipc.png", g3,
        "알리 · GMKtec G3S N95 · 20만 4,271원",
        ["20만 원 미니PC", "윈도11 프로", "SSD 128GB"],
        ["N95 · 8GB DDR4 · M.2 2280 · 무료배송",
         "259,114 → 204,271원 (21%) · 5,000+ 판매 · 4.8 (459)",
         ("217,200원은 베어본", "같은 구성은 321,600원 — 이쪽이 117,329원 싸다"),
         ("8GB/256GB는 215,091원", "1만 820원에 저장장치 두 배"),
         ("게임·4K 편집은 안 됩니다", "KC 표기 없음 · EU 플러그")],
        CORAL,
    )
    og(
        "og-g3s-minipc.png", g3,
        "알리 · GMKtec G3S 미니PC (N95 · 8GB)",
        ["20만 원 미니PC", "윈도 11 프로까지"],
        "259,114 → 204,271원 (21%) · 무료배송 · 12/13~17 도착",
        ["N95", "8GB", "M.2 2280", "4.8 (459)"],
        CORAL,
    )
