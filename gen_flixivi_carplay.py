#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FLIXIVI 무선 카플레이 어댑터 글의 도해 2장 + 대표 사진 + 썸네일 + OG 카드.

본문 figure 는 폭 600px 로 표시되므로 1080px 캔버스에 글자를 크게 잡았다
(표시 배율 0.55 → 본문 28px 는 화면에서 약 15px).
"""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (226, 80, 43)
SUB = (122, 124, 130)
LINE = (206, 200, 188)
CARD = (255, 255, 255)
WARN = (150, 60, 30)
WARN_BG = (247, 233, 226)
TINT = (241, 237, 229)
GOOD = (32, 92, 70)
GOOD_BG = (231, 240, 235)
BLUE = (38, 74, 116)

W = 1080
M = 72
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
        print(f"  ! OVERFLOW {tag or s[:18]!r}: {xy[0] + w:.0f} > {limit}")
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


def para(d, xy, s, sz, fill, maxw, lead=1.45, bold=False, tag=""):
    x, y = xy
    for line in wrap(d, s, sz, maxw, bold):
        text(d, (x, y), line, sz, fill, x + maxw, bold, tag)
        y += int(sz * lead)
    return y


def texture(d, w, h, alpha=7):
    for x in range(-h, w, 26):
        d.line([(x, h), (x + h, 0)], fill=(21, 23, 27, alpha), width=1)


def brand(d, h, note):
    d.line([(M, h - 66), (M + 52, h - 66)], fill=ACCENT, width=4)
    wm = text(d, (M + 64, h - 84), "PickEarly", 28, INK, bold=True)
    text(d, (M + 64 + wm + 18, h - 80), "얼리어답터 연구소", 22, SUB)
    d.text((R, h - 80), note, font=f(20), fill=SUB, anchor="ra")


# ---------------------------------------------------------------- 도해 1: 19,000원의 구조
def figure_price():
    H = 1480
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "FLIXIVI 무선 카플레이 · 19,000원의 구조", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "할인은 진짜입니다.", 48, INK, R + 30, bold=True)
    text(d, (M - 2, 156), "후기 숫자는 아닙니다", 48, INK, R + 30, bold=True)
    text(d, (M, 226), "2026년 12월 1일 오전, 알리익스프레스 상품 페이지(1005009234409640)에서 직접 확인", 23, SUB, R)

    # 정가 → 판매가
    y = 282
    d.rounded_rectangle([M, y, R, y + 208], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 24), "정가", 22, SUB)
    strikew = text(d, (M + 30, y + 58), "₩40,860", 44, SUB, bold=True)
    d.line([(M + 28, y + 88), (M + 28 + strikew + 4, y + 88)], fill=(150, 148, 144), width=2)
    text(d, (M + 30, y + 126), "53% 할인 · Choice 한정딜", 21, SUB)

    text(d, (M + 470, y + 18), "지금 값", 22, GOOD, bold=True)
    d.text((M + 468, y + 52), "₩19,000", font=f(76, True), fill=GOOD)
    text(d, (M + 472, y + 148), "−₩21,860 · 배송비 0원", 26, GOOD, bold=True)

    rows = [
        ("상품 할인", "−₩21,860", "표시가 그대로 적용 · 코드 입력 불필요", GOOD, GOOD_BG),
        ("배송비", "₩0", "Free shipping · CJLogistics / Korea ePOST", GOOD, GOOD_BG),
        ("도착 예정", "12/5~7", "같은 화면의 다른 카드는 대부분 12/7~12", BLUE, TINT),
        ("재고", "11개", "블랙 단일 · 소진되면 이 가격은 사라짐", WARN, WARN_BG),
    ]
    y2 = y + 238
    text(d, (M, y2), "지금 실제로 되는 것", 26, INK, R, bold=True)
    ry = y2 + 50
    for label, val, note, col, bg in rows:
        d.rounded_rectangle([M, ry, R, ry + 92], radius=12, fill=bg)
        text(d, (M + 26, ry + 14), label, 24, INK, 420, bold=True)
        text(d, (M + 26, ry + 50), note, 19, col if bg != TINT else SUB, 660, tag=label)
        d.text((R - 26, ry + 16), val, font=f(30, True), fill=col, anchor="ra")
        ry += 106

    # 후기 숫자의 정체
    cy = ry + 10
    d.rounded_rectangle([M, cy, R, cy + 196], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 28, cy + 18), "평점 4.9 · 후기 1,277건의 정체", 23, SUB)
    text(d, (M + 28, cy + 54), "알리가 '유사 상품' 여러 판매자 후기를 합산한 수치입니다", 25, INK, R - 28, bold=True)
    text(d, (M + 28, cy + 96), "이 판매자(FLIXIVI CarPlay Direct Store) 자체: 후기 20건 · 판매 183건", 21, SUB, R - 28)
    text(d, (M + 28, cy + 134), "후기 카드마다 붙은 \"Review for similar item\" 표시가 그 근거입니다.", 21, SUB, R - 28)

    fy = cy + 222
    fy = para(d, (M, fy), "19,000원은 표시가 그대로 결제되는 값이고, 도착도 이번 주 안입니다. 다만 '후기 1,277건'을 이 판매자의 신뢰도로 읽으면 안 됩니다. 합산 후기는 '이 계열 제품이 어떤 차에서 어떻게 작동하는가'를 보는 자료로만 쓰십시오.", 20, SUB, R - M, 1.5, tag="foot1")
    para(d, (M, fy + 6), "행사(블랙프라이데이·사이버먼데이)가 12월 3일 23:59 종료로 표기되어 있어 금액·재고는 결제 화면에서 다시 확인해야 합니다.", 20, WARN, R - M, 1.5, tag="foot2")

    brand(d, H, "판매 페이지 확인 (2026-12-01)")
    out = os.path.join(IMG, "flixivi-carplay-price.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2: 되는 일 / 안 되는 일
def figure_limits():
    H = 1340
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "FLIXIVI 무선 카플레이 · 호환의 경계", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "유선이 있는 차만 됩니다.", 48, INK, R + 30, bold=True)
    text(d, (M - 2, 154), "이건 협상 대상이 아닙니다", 48, INK, R + 30, bold=True)
    text(d, (M, 224), "판매자 상세 설명의 'Important Tips' 11개 항목에서 확인한 내용", 23, SUB, R)

    specs = [("BT 5.4", "블루투스"), ("WiFi 6", "5.8GHz 대역"), ("USB-A·C", "두 가지 몸체"), ("iOS 10+", "아이폰"), ("AOS 11+", "안드로이드")]
    sy = 284
    cw = (R - M - 4 * 14) // 5
    for i, (v, k) in enumerate(specs):
        x = M + i * (cw + 14)
        d.rounded_rectangle([x, sy, x + cw, sy + 116], radius=12, fill=CARD, outline=LINE, width=2)
        d.text((x + 20, sy + 20), v, font=f(32, True), fill=INK)
        text(d, (x + 22, sy + 74), k, 19, SUB, x + cw - 12)

    y = sy + 148
    cw2 = (R - M - 28) // 2
    cols = [
        ("되는 일", GOOD, GOOD_BG, [
            "유선 카플레이 → 무선 카플레이",
            "유선 안드로이드오토 → 무선",
            "시동과 함께 자동 연결",
            "아이폰·안드로이드 번갈아 쓰기(10~15초)",
            "내비(티맵)·음악·통화",
        ]),
        ("안 되는 일", WARN, WARN_BG, [
            "유선 카플레이가 없는 차 (전부 안 됨)",
            "BMW·테슬라·스바루 (명시적 비지원)",
            "캐스카이·무라노·링컨·로위 RX8",
            "사제(비순정) 화면 — 될 수도, 안 될 수도",
            "화웨이·아너·샤오미·레드미",
            "영상 재생 (넷플릭스·유튜브 불가)",
        ]),
    ]
    for i, (head, col, bg, items) in enumerate(cols):
        x = M + i * (cw2 + 28)
        d.rounded_rectangle([x, y, x + cw2, y + 340], radius=16, fill=bg)
        d.rectangle([x, y, x + cw2, y + 8], fill=col)
        text(d, (x + 24, y + 28), head, 26, col, x + cw2 - 20, bold=True)
        iy = y + 82
        for it in items:
            d.ellipse([x + 26, iy + 10, x + 36, iy + 20], fill=col)
            iy = para(d, (x + 48, iy), it, 21, INK, cw2 - 74, 1.32, tag=it) + 10
        _ = iy

    # 영상이 갈리는 지점
    vy = y + 368
    text(d, (M, vy), "영상이 갈리는 지점", 25, INK, R, bold=True)
    by = vy + 48
    d.rounded_rectangle([M, by, R, by + 150], radius=14, fill=CARD, outline=LINE, width=2)
    d.line([(M + 470, by + 16), (M + 470, by + 134)], fill=LINE, width=2)
    text(d, (M + 26, by + 14), "이 제품  ₩19,000", 22, INK, bold=True)
    para(d, (M + 26, by + 52), "화면을 무선으로 옮기는 동글 — 영상 재생 기능이 없습니다", 20, SUB, 410, 1.4, tag="v1")
    text(d, (M + 496, by + 14), "OTTOCAST Play2Video  ₩40,678", 22, BLUE, bold=True)
    para(d, (M + 496, by + 52), "안드로이드 박스를 품은 다른 급 — 유튜브·넷플릭스 재생", 20, SUB, 410, 1.4, tag="v2")

    # 안드로이드오토 차의 '조용한 정상'
    ay = by + 172
    d.rounded_rectangle([M, ay, R, ay + 78], radius=12, fill=WARN_BG)
    text(d, (M + 24, ay + 12), "안드로이드오토 차는 동글을 꽂아도 화면에 아무 표시가 없습니다 — 고장이 아니라 정상입니다", 22, WARN, R - 24, bold=True)
    text(d, (M + 24, ay + 46), "매뉴얼 4쪽이 대문자로 강조합니다. 폰에서 'WirelessDongle-xxxx'에 페어링해야 시작됩니다.", 19, SUB, R - 24)

    fy = by + 272
    fy = para(d, (M, fy), "\"2016년형 올 뉴 카니발에서 아주 잘 됩니다. 티맵·음악 동기화 잘 되고, 넷플릭스는 안 됩니다\" — 한국어 후기(2026-02-26)가 이 경계를 그대로 말합니다.", 20, SUB, R - M, 1.5, tag="foot1")
    para(d, (M, fy + 6), "값만 보면 ₩10,250(Pionray)·₩11,900(2in1)이 더 쌉니다. 이 제품의 차이는 12/5~7 도착, 지연·분실·파손·30일 미도착 환불과 무료 반품 표기입니다.", 20, WARN, R - M, 1.5, tag="foot2")

    brand(d, H, "상품 페이지 안내문 · 한국어 후기 (2026-12-01)")
    out = os.path.join(IMG, "flixivi-carplay-limits.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/ali-1201-1.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "flixivi-carplay.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)


# ---------------------------------------------------------------- 썸네일
def thumb_card(photo):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=ACCENT)

    text(d, (72, 78), "알리 · 무선 카플레이 어댑터 · 19,000원", 26, ACCENT, bold=True)
    text(d, (70, 146), "1만 9,000원에", 78, PAPER, 1010, bold=True)
    text(d, (70, 234), "유선 카플레이가", 78, PAPER, 1010, bold=True)
    text(d, (70, 322), "무선으로 바뀝니다", 78, PAPER, 1010, bold=True)
    text(d, (72, 428), "BT 5.4 · WiFi6 · 5.8GHz · USB-A/C · 자동 연결", 27, SUB, 1010)

    lines = [
        ("정가 40,860 → 19,000원, 배송비 0원", "12월 5~7일 도착 · 재고 11개"),
        ("카니발·G80 후기 확인", "영상은 안 됩니다 (티맵·음악·통화만)"),
        ("후기 1,277건은 유사 상품 합산", "이 판매자 자체는 후기 20건"),
    ]
    cy = 496
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 32), note, 22, (168, 166, 160), 1010)
        cy += 86

    card = (1100, 150, 1536, 700)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((400, 400), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-flixivi-carplay.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- OG
def og_card(photo):
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 300, 0, w, 8], fill=ACCENT)

    text(d, (64, 58), "알리 · 무선 카플레이 어댑터", 23, ACCENT, bold=True)
    text(d, (62, 104), "1만 9,000원에", 52, PAPER, 760, bold=True)
    text(d, (62, 168), "유선 카플레이가 무선으로", 52, PAPER, 760, bold=True)
    text(d, (64, 244), "FLIXIVI · 19,000원 · BT 5.4·WiFi6·5.8GHz·USB-A/C", 23, SUB, 740)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["12/5~7 도착", "유선 카플레이 차량만", "후기 합산 1,277건"]
    cx = 64
    for c in chips:
        wd = tw(d, c, 22)
        d.rounded_rectangle([cx, 404, cx + wd + 44, 454], radius=25, outline=(255, 255, 255, 55), width=2)
        d.text((cx + 22, 416), c, font=f(22), fill=(228, 224, 216))
        cx += wd + 60

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-flixivi-carplay.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG):
        os.makedirs(p, exist_ok=True)
    product_photo()
    figure_price()
    figure_limits()
    photo = Image.open(os.path.join(IMG, "flixivi-carplay.jpg")).convert("RGB")
    thumb_card(photo)
    og_card(photo)
