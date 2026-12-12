#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""픽얼리 2026-12-12 두 편의 도해·썸네일·OG 카드.

1) LG전자 듀얼 인버터 히트펌프 트롬 건조기 10kg RH10WTA — 쿠팡
2) Lenovo 5MP 실내 PTZ 카메라 (Cam720) — 알리익스프레스
"""
import os

from PIL import Image, ImageChops

from gen_nabien_baseus import (
    BOLD, CARD, COBALT, COBALT_D, CORAL, CORAL_D, CORAL_TINT, GOOD, GOOD_BG, INK, LINE,
    M, PAPER, R, SUB, TINT, WARN, WARN_BG, brand, canvas, f, og, para, stat_row, text,
    thumb, tw, wrap,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")
SRC = "/workspace/tmp_1212"


def trim_white(im, pad=16):
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg).convert("L").point(lambda v: 255 if v > 12 else 0)
    box = diff.getbbox()
    if not box:
        return im
    box = (max(0, box[0] - pad), max(0, box[1] - pad),
           min(im.width, box[2] + pad), min(im.height, box[3] + pad))
    return im.crop(box)


def photos():
    im = Image.open(os.path.join(SRC, "c747efdf070a19293877.jpg")).convert("RGB")
    im = trim_white(im, 24)
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(IMG, "dryer-lg-10kg.jpg"), quality=92, optimize=True)
    print("dryer-lg-10kg.jpg", im.size)

    im = Image.open(os.path.join(SRC, "ali2_Sb283627116c5439db01faaf5cf5f1298n.jpg")).convert("RGB")
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(IMG, "lenovo-cam-5mp.jpg"), quality=92, optimize=True)
    print("lenovo-cam-5mp.jpg", im.size)


def table(d, y, head, rows, widths, accent=INK, h=52, sz=21):
    x = M
    d.rounded_rectangle([M, y, R, y + h], radius=8,
                        fill=TINT if accent == INK else (255, 236, 232))
    for i, c in enumerate(head):
        text(d, (x + 14, y + 14), c, 19, SUB, x + widths[i] - 8, bold=True)
        x += widths[i]
    y += h
    for k, row in enumerate(rows):
        if k % 2 == 0:
            d.rectangle([M, y, R, y + h - 4], fill=(255, 255, 255))
        x = M
        for i, c in enumerate(row):
            bold = i == 0
            col = INK if i == 0 else SUB
            if accent == CORAL and i == 1 and row[0].startswith("이 글"):
                col = CORAL_D
            text(d, (x + 14, y + 13), str(c), sz, col, x + widths[i] - 10, bold=bold)
            x += widths[i]
        y += h - 4
    return y


# ------------------------------------------------------------ 1-A 건조기 가격
def dryer_price():
    H = 1000
    img, d = canvas(H)
    text(d, (M, 52), "쿠팡 · LG전자 트롬 건조기 10kg (RH10WTA)", 25, COBALT, R, bold=True)
    text(d, (M - 2, 92), "119만 원이", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "85만 1,740원이 된 계산", 50, INK, R + 40, bold=True)
    text(d, (M, 226), "2026년 12월 12일 오전, 쿠팡 상품 페이지(8120198251)에서 직접 확인", 22, SUB, R)

    y = 282
    d.rounded_rectangle([M, y, R, y + 250], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 20), "RH10WTA · 10kg · 히트펌프 · 화이트", 21, SUB, M + 460)
    sw = text(d, (M + 30, y + 54), "1,190,000원", 42, SUB, bold=True)
    d.line([(M + 28, y + 88), (M + 28 + sw + 4, y + 88)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 110), "쿠팡 판매를 위한 할인 적용 이전 가격", 20, SUB)
    text(d, (M + 30, y + 150), "쿠팡 판매가 869,130원", 24, INK, bold=True)
    text(d, (M + 30, y + 190), "로켓설치 · 무료배송 · 무료 기본설치", 20, SUB)

    text(d, (M + 480, y + 14), "와우 기준 표시가", 22, GOOD, bold=True)
    d.text((M + 478, y + 48), "851,740원", font=f(62, True), fill=GOOD)
    text(d, (M + 482, y + 134), "−338,260원 (28%)", 26, GOOD, bold=True)
    text(d, (M + 482, y + 174), "상품평 598건 · 한 달 400명 이상 구매", 20, SUB)

    text(d, (M, y + 288), "값이 어디서 내려왔는지 세 단계로 보면", 25, INK, R, bold=True)
    by = y + 332
    boxes = [
        ("① 정가", "1,190,000원", "판매자가 쿠팡에 적은 희망소매가"),
        ("② 쿠팡 판매가", "869,130원", "경쟁사 최종가를 고려해 정한 가격"),
        ("③ 와우 할인가", "851,740원", "쿠팡 와우 회원에게 붙는 17,390원"),
    ]
    bw = (R - M - 32) // 3
    for i, (head, big, note) in enumerate(boxes):
        x = M + i * (bw + 16)
        d.rounded_rectangle([x, by, x + bw, by + 132], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (x + 18, by + 16), head, 20, SUB, x + bw - 12, bold=True)
        text(d, (x + 18, by + 50), big, 27, INK, x + bw - 12, bold=True)
        text(d, (x + 18, by + 96), note, 17, SUB, x + bw - 12)

    cy = by + 160
    d.rounded_rectangle([M, cy, R, cy + 96], radius=12, fill=GOOD_BG, outline=(196, 222, 205), width=2)
    text(d, (M + 22, cy + 16), "여기에 카드 즉시할인 3%까지 (신한·삼성, 와우 전용) → 826,188원", 22, GOOD, R - 20, bold=True)
    text(d, (M + 22, cy + 54), "쿠페이 머니 결제 시 최대 8,517원 적립 · 월 170,348원 × 5개월 무이자", 20, SUB, R - 20)

    text(d, (M, cy + 124), "정가가 삼성전자 권장가가 아니라 판매자가 적은 값이라는 점은 감안하십시오.", 20, SUB, R)

    brand(d, H, "pickearly.com · 2026-12-12")
    img.save(os.path.join(IMG, "dryer-price.png"), optimize=True)
    print("dryer-price.png", img.size)


# ------------------------------------------------------------ 1-B 건조기 제원
def dryer_spec():
    H = 1190
    img, d = canvas(H)
    text(d, (M, 52), "LG 트롬 건조기 10kg — 85만 원에 들어온 것", 25, COBALT, R, bold=True)
    text(d, (M - 2, 92), "10kg, 히트펌프,", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 148), "600×850×660mm", 46, INK, R + 40, bold=True)
    text(d, (M, 218), "LG전자 공식 스펙 표기와 사용설명서(RH10*T*) 기준", 22, SUB, R)

    y = 272
    left_w = 470
    d.rounded_rectangle([M, y, M + left_w, y + 520], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 22, y + 18), "제품 제원", 22, COBALT, bold=True)
    rows = [
        ("건조 방식", "듀얼 인버터 히트펌프"),
        ("용량", "10kg"),
        ("크기(W×H×D)", "600×850×660mm"),
        ("무게", "56kg"),
        ("소비전력", "1,000W (220V/60Hz)"),
        ("필터", "2중 안심필터 (200메쉬)"),
        ("살균", "통살균 12포인트"),
        ("앱", "LG ThinQ (원격·진단)"),
    ]
    ry = y + 62
    for k, v in rows:
        text(d, (M + 22, ry), k, 19, SUB)
        text(d, (M + 168, ry), v, 20, INK, M + left_w - 16, bold=True)
        ry += 56

    rx = M + left_w + 26
    rw = R - rx
    d.rounded_rectangle([rx, y, R, y + 520], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (rx + 22, y + 18), "한 번에 말릴 수 있는 양", 22, COBALT, bold=True)
    rows2 = [
        ("표준", "10kg"),
        ("타월", "4.5kg"),
        ("살균", "4.5kg"),
        ("셔츠", "3.5kg"),
        ("침구털기", "3kg"),
        ("이불", "2.5kg"),
        ("패딩리프레쉬", "2kg"),
        ("소량급속", "1.5kg"),
        ("울/섬세", "1kg"),
    ]
    ry = y + 62
    for k, v in rows2:
        text(d, (rx + 22, ry), k, 19, SUB)
        text(d, (rx + 190, ry), v, 20, INK, R - 16, bold=True)
        d.line([(rx + 22, ry + 40), (R - 22, ry + 40)], fill=(238, 236, 231), width=1)
        ry += 50

    cy = y + 552
    d.rounded_rectangle([M, cy, R, cy + 128], radius=14, fill=TINT, outline=(205, 216, 240), width=2)
    text(d, (M + 22, cy + 16), "겨울에는 시간이 더 걸립니다 — 설명서에 적힌 그대로", 22, COBALT_D, R - 20, bold=True)
    para(d, (M + 22, cy + 52),
         "제품 주변 온도가 낮으면 표시되는 평균 건조 시간이 늘어나고, 표준 코스 기준 최대 6시간까지 길어질 수 있습니다. "
         "실내에 두고 쓰는 기기라 난방이 약한 방에서는 평소보다 오래 걸린다고 보십시오.",
         19, SUB, R - 110, lead=1.5)

    text(d, (M, cy + 160), "코스는 15가지, 앱에서 5가지 더 내려받습니다", 23, INK, R, bold=True)
    para(d, (M, cy + 200),
         "표준 · 셔츠 · 이불 · 살균 · 울/섬세 · 송풍 · 패딩리프레쉬 · 침구털기 · 소량급속 · 기능성의류 · 타월 · 선반건조 · "
         "통살균 · 콘덴서케어 · 시간건조. LG ThinQ로 다림질용건조·운동복·장마철건조·강력건조·구김완화를 받을 수 있습니다.",
         19, SUB, R - 10, lead=1.55)

    brand(d, H, "pickearly.com · 2026-12-12")
    img.save(os.path.join(IMG, "dryer-spec.png"), optimize=True)
    print("dryer-spec.png", img.size)


# ------------------------------------------------------------ 1-C 건조기 비교
def dryer_compare():
    H = 1200
    img, d = canvas(H)
    text(d, (M, 52), "같은 값대의 건조기 — 쿠팡 파트너스 표시가", 25, COBALT, R, bold=True)
    text(d, (M - 2, 92), "85만 원대에서", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 148), "무엇을 고를 수 있나", 46, INK, R + 40, bold=True)
    text(d, (M, 218), "2026년 12월 12일 쿠팡 파트너스 상품 검색 '건조기' 60개, 쿠팡랭킹순", 21, SUB, R)

    rows = [
        ("이 글 LG 트롬 10kg (RH10WTA)", "851,740원", "28%"),
        ("삼성 BESPOKE 그랑데 AI 슬림 10kg", "930,000원", "할인 없음"),
        ("삼성 AI 건조기 21kg (DV21DG8200BV)", "992,580원", "37%"),
        ("LG 오브제컬렉션 19kg", "1,172,680원", "32%"),
        ("LG 트롬 20kg (RD20WNA)", "1,214,720원", "28%"),
        ("마이디어 10kg (MD200H100B)", "664,050원", "51%"),
        ("삼성 9kg (DV90TA040TE)", "630,170원", "3%"),
        ("쿠오레 히트펌프 10kg", "475,570원", "26%"),
        ("마이디어 히트펌프 8kg", "455,050원", "13%"),
        ("미닉스 미니건조기 5kg", "334,000원", "33%"),
        ("위닉스 인버터 4kg", "309,000원", "22%"),
        ("에스틸로 미니건조기 5kg", "280,260원", "43%"),
    ]
    widths = [470, 220, 200]
    y = table(d, 258, ("제품", "표시가", "할인"), rows, widths, h=54, sz=20)

    ny = y + 18
    d.rounded_rectangle([M, ny, R, ny + 132], radius=12, fill=WARN_BG, outline=(232, 205, 190), width=2)
    text(d, (M + 22, ny + 14), "값만 보면 마이디어·쿠오레가 쌉니다. 다른 점은 세 가지입니다.", 21, WARN, R - 20, bold=True)
    para(d, (M + 22, ny + 48),
         "① A/S 창구(중소 브랜드는 판매처를 거쳐야 함) ② 로켓설치·폐가전 수거 같은 설치 서비스 ③ 히트펌프·살균·앱 연동 같은 기능 구성. "
         "10kg·히트펌프·방문설치를 같은 조건으로 맞추면 LG와 삼성 사이에서 고르게 됩니다.",
         18, SUB, R - 110, lead=1.5)

    brand(d, H, "pickearly.com · 2026-12-12")
    img.save(os.path.join(IMG, "dryer-compare.png"), optimize=True)
    print("dryer-compare.png", img.size)


# ------------------------------------------------------------ 2-A 카메라 옵션
def camera_price():
    H = 1060
    img, d = canvas(H)
    text(d, (M, 52), "알리 · Lenovo 5MP 실내 PTZ 카메라 (Cam720)", 25, CORAL, R, bold=True)
    text(d, (M - 2, 92), "제목은 5MP,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "목록 최저가는 3MP입니다", 50, INK, R + 40, bold=True)
    text(d, (M, 226), "2026년 12월 12일 오전, 알리익스프레스 상품 페이지(1005007575302849)에서 옵션별 확인", 20, SUB, R)

    y = 280
    cols = [
        ("3MP", "24,331원", "32,531원", "목록에 뜨는 최저가", False),
        ("5MP", "26,519원", "32,380원", "제목에 적힌 그 화소 · EU 플러그", True),
        ("5MP + 32GB", "34,535원", "45,132원", "메모리카드 포함 구성", False),
    ]
    bw = (R - M - 32) // 3
    for i, (name, price, before, note, hot) in enumerate(cols):
        x = M + i * (bw + 16)
        top = y if not hot else y - 12
        d.rounded_rectangle([x, top, x + bw, top + 250], radius=14,
                            fill=CARD if not hot else (255, 246, 243),
                            outline=CORAL if hot else LINE, width=3 if hot else 2)
        text(d, (x + 20, top + 18), name, 24, CORAL_D if hot else INK, x + bw - 14, bold=True)
        text(d, (x + 20, top + 60), before + " →", 19, SUB, x + bw - 14)
        text(d, (x + 20, top + 90), price, 34, CORAL_D if hot else INK, x + bw - 12, bold=True)
        para(d, (x + 20, top + 152), note, 18, SUB, bw - 36, lead=1.45)

    cy = y + 276
    text(d, (M, cy), "결제 전에 확인할 세 가지", 24, INK, R, bold=True)
    bullets = [
        ("① 3MP를 고르면 제목의 5MP가 아닙니다",
         "목록·광고에 뜨는 24,331원은 3MP 구성입니다. 5MP를 고르면 26,519원으로 2,188원 올라갑니다."),
        ("② 플러그를 EU로 바꾸면 정가 표시가 달라집니다",
         "US 플러그는 35,331→26,491원, EU 플러그는 32,380→26,519원입니다. 한국 콘센트에는 EU가 맞습니다."),
        ("③ 할인은 12월 13일 23:59에 끝납니다",
         "배송은 무료, 같은 상품 5MP 구성의 도착 예정일은 12월 17~22일(CJ대한통운·코리아ePOST 등)로 표시됐습니다."),
    ]
    by = cy + 44
    for head, note in bullets:
        d.rounded_rectangle([M, by, R, by + 108], radius=12, fill=CARD, outline=LINE, width=2)
        text(d, (M + 20, by + 14), head, 21, CORAL_D, R - 18, bold=True)
        text(d, (M + 20, by + 52), note, 18, SUB, R - 18)
        by += 118

    brand(d, H, "pickearly.com · 2026-12-12")
    img.save(os.path.join(IMG, "camera-price.png"), optimize=True)
    print("camera-price.png", img.size)


# ------------------------------------------------------------ 2-B 카메라 비교
def camera_compare():
    H = 1200
    img, d = canvas(H)
    text(d, (M, 52), "5MP 회전형 홈캠 — 국내 표시가와 나란히", 25, CORAL, R, bold=True)
    text(d, (M - 2, 92), "국내 8만 원대를", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 148), "2만 6,519원에", 46, INK, R + 40, bold=True)
    text(d, (M, 218), "왼쪽이 이 글, 오른쪽은 같은 날 쿠팡 파트너스 '가정용 홈카메라 실내' 표시가", 21, SUB, R)

    rows = [
        ("이 글 Lenovo 5MP PTZ (알리)", "26,519원", "5MP · 회전 · KC 미표기"),
        ("헤이홈 스마트 G2 5MP Pro+", "91,900원", "5MP · 국내 A/S"),
        ("헤이홈 5MP Pro G2", "80,900원", "5MP · 국내 A/S"),
        ("티피링크 4K 800만 회전형", "78,700원", "800만 · 회전"),
        ("타포 C225 (2K 회전)", "78,310원", "2K · 회전"),
        ("씨앤케어 A+ 500만 홈캠", "74,600원", "5MP"),
        ("타포 360도 회전 2K", "45,900원", "2K · 회전"),
        ("ipTIME 육아캠 500만", "41,500원", "5MP · 국내 A/S"),
        ("코콤 KTC-Z30 (3MP AI)", "40,140원", "3MP · 국산 서버"),
        ("타포 C200 (2MP 고정)", "38,800원", "2MP · 고정"),
        ("샤오미 C301 (2K 고정)", "35,820원", "2K · 고정"),
        ("타포 360도 회전 FHD", "34,900원", "FHD · 회전"),
    ]
    widths = [430, 190, 280]
    y = table(d, 258, ("제품", "표시가", "구성·비고"), rows, widths, accent=CORAL, h=54, sz=20)

    ny = y + 16
    d.rounded_rectangle([M, ny, R, ny + 138], radius=12, fill=WARN_BG, outline=(232, 205, 190), width=2)
    text(d, (M + 22, ny + 14), "값 차이 5만 원이 사는 것", 21, WARN, R - 20, bold=True)
    para(d, (M + 22, ny + 48),
         "국내 제품은 KC 인증을 받고 국내 A/S 창구가 있으며, 코콤·솔리티·ieGeek처럼 국내 서버를 쓰는 모델도 있습니다. "
         "이 알리 상품은 그 세 가지가 페이지에 적혀 있지 않습니다. 값이 3분의 1인 이유가 여기에 있습니다.",
         18, SUB, R - 110, lead=1.5)

    brand(d, H, "pickearly.com · 2026-12-12")
    img.save(os.path.join(IMG, "camera-compare.png"), optimize=True)
    print("camera-compare.png", img.size)


# ------------------------------------------------------------ 2-C 카메라 확인
def camera_spec():
    H = 1140
    img, d = canvas(H)
    text(d, (M, 52), "Lenovo 5MP PTZ 카메라 — 무엇이 들어 있나", 25, CORAL, R, bold=True)
    text(d, (M - 2, 92), "5MP · 355도 회전 ·", 46, INK, R + 40, bold=True)
    text(d, (M - 2, 148), "양방향 통화", 46, INK, R + 40, bold=True)
    text(d, (M, 218), "상품 설명·사양 표기(2026-12-12)와 구매자 문답 55건에서 확인", 21, SUB, R)

    y = 262
    left_w = 470
    d.rounded_rectangle([M, y, M + left_w, y + 470], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 22, y + 18), "제품 제원", 22, CORAL, bold=True)
    rows = [
        ("화소", "5MP (3MP 선택 가능)"),
        ("줌", "디지털 4배"),
        ("회전", "좌우 355° · 상하 90°"),
        ("야간", "IR 12개 + 백색 LED 2개"),
        ("무선", "2.4GHz · 5GHz 둘 다"),
        ("앱", "Cam720 (공유 5명)"),
        ("저장", "TF카드 최대 256GB"),
        ("전원", "상시 전원 (배터리 없음)"),
    ]
    ry = y + 62
    for k, v in rows:
        text(d, (M + 22, ry), k, 19, SUB)
        text(d, (M + 150, ry), v, 19, INK, M + left_w - 16, bold=True)
        ry += 50

    rx = M + left_w + 26
    d.rounded_rectangle([rx, y, R, y + 470], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (rx + 22, y + 18), "이 값에 붙는 기능", 22, CORAL, bold=True)
    feats = [
        "움직임 감지 + 자동 추적, 휴대폰 알림",
        "양방향 오디오(마이크·스피커)",
        "카메라 버튼 한 번으로 호출(아이·어르신)",
        "한 화면에 4대 분할 보기",
        "적외선 / 컬러 야간 모드 자동 전환",
        "설치 나사 동봉(벽·천장 고정)",
    ]
    fy = y + 64
    for ft in feats:
        d.ellipse([rx + 22, fy + 7, rx + 32, fy + 17], fill=CORAL)
        para(d, (rx + 44, fy), ft, 19, INK, R - rx - 60, lead=1.4)
        fy += 66

    cy = y + 502
    d.rounded_rectangle([M, cy, R, cy + 252], radius=14, fill=CORAL_TINT, outline=(240, 205, 197), width=2)
    text(d, (M + 22, cy + 16), "페이지에 없어서 확인이 필요한 것", 22, CORAL_D, R - 20, bold=True)
    items = [
        ("KC 인증(전파적합성) 번호", "상품 페이지 어디에도 R-R-… 형태의 인증번호가 없습니다. 국내 인증을 받은 기기인지 확인할 수 없습니다."),
        ("국내 A/S·정품 여부", "판매처는 Lenovo Security Speciality Store(트레이더)입니다. 레노버 코리아 A/S 대상인지는 적혀 있지 않습니다."),
        ("클라우드 요금", "저장은 TF카드, 클라우드는 유료라고만 적혀 있습니다. 요금표는 앱에서 확인해야 합니다."),
    ]
    iy = cy + 56
    for head, note in items:
        text(d, (M + 22, iy), "· " + head, 19, CORAL_D, R - 20, bold=True)
        text(d, (M + 38, iy + 28), note, 17, SUB, R - 30)
        iy += 64

    brand(d, H, "pickearly.com · 2026-12-12")
    img.save(os.path.join(IMG, "camera-spec.png"), optimize=True)
    print("camera-spec.png", img.size)


def cards():
    dryer = Image.open(os.path.join(IMG, "dryer-lg-10kg.jpg"))
    cam = Image.open(os.path.join(IMG, "lenovo-cam-5mp.jpg"))

    thumb("thumb-dryer-lg.png", dryer, "쿠팡 · LG 트롬 건조기 10kg",
          ["트롬 건조기 10kg", "85만 1,740원"],
          ["정가 1,190,000원 → 851,740원 (28%) · 로켓설치",
           "상품평 598건 · 한 달 400명 이상 구매",
           ("10kg · 히트펌프", "이불 2.5kg · 1,000W · 56kg"),
           ("설치일 지정", "12/14~1/12 · 무료 기본설치"),
           ("600×850×660mm", "배수통 내장 · 콘덴서 자동세척")],
          COBALT)

    og("og-dryer-lg.png", dryer, "쿠팡 · LG 트롬 건조기 10kg (RH10WTA)",
       ["트롬 건조기 10kg", "85만 1,740원"],
       "정가 1,190,000원 → 851,740원(28%) · 로켓설치 · 상품평 598건",
       ["10kg 히트펌프", "1,000W", "설치일 지정"], COBALT)

    thumb("thumb-lenovo-cam.png", cam, "알리 · Lenovo 5MP PTZ 카메라",
          ["5MP 홈캠", "2만 6,519원"],
          ["국내 5MP 회전형 7만~9만 원대 · 후기 1,395건 4.7",
           "무료배송 · 12/13 23:59 종료",
           ("5MP · 355° 회전", "자동 추적 · 양방향 통화"),
           ("후기 1,395건", "5,000+ 판매 · 4.7점"),
           ("확인할 것", "KC 미표기 · TF카드 별매")],
          CORAL)

    og("og-lenovo-cam.png", cam, "알리 · Lenovo 5MP 실내 PTZ 카메라",
       ["5MP 홈캠", "2만 6,519원"],
       "국내 5MP 회전형 7만~9만 원대 · 후기 1,395건 4.7 · 무료배송",
       ["5MP", "355° 회전", "Cam720"], CORAL)


if __name__ == "__main__":
    photos()
    dryer_price()
    dryer_spec()
    dryer_compare()
    camera_price()
    camera_compare()
    camera_spec()
    cards()
