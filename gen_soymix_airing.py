#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""소이믹스 에어링 SOBTR1 글의 도해 1장 + 썸네일 + OG 카드 + 대표 사진/버튼표 정리.

본문 figure 는 폭 600px 로 표시되므로 1080px 캔버스에 글자를 크게 잡았다.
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


# ---------------------------------------------------------------- 도해 · 모드와 한계
def figure_modes():
    H = 1660
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "소이믹스 에어링 · SOBTR1", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "버튼 세 개로 되는 일,", 54, INK, R + 40, bold=True)
    text(d, (M - 2, 160), "안 되는 일", 54, INK, R + 40, bold=True)
    text(d, (M, 238), "판매 상세의 두 가지 모드와, 후기·상품문의에서 확인된 한계 (2026-11-29)", 22, SUB, R)

    def mode_block(y, name, subtitle, rows, tint):
        d.rounded_rectangle([M, y, R, y + 66], radius=12, fill=INK)
        text(d, (M + 24, y + 14), name, 27, PAPER, M + 260, bold=True)
        d.text((R - 22, y + 22), subtitle, font=f(20), fill=(206, 201, 192), anchor="ra")
        hy = y + 80
        cols = [(M + 20, "버튼", None), (M + 116, "1회 클릭", M + 392),
                (M + 400, "2회 클릭", M + 688), (M + 696, "길게 누르기", R - 16)]
        for x, label, lim in cols:
            text(d, (x, hy), label, 19, SUB, lim, bold=True)
        ry = hy + 34
        for btn, c1, c2, c3 in rows:
            d.rounded_rectangle([M, ry - 8, R, ry + 60], radius=10, fill=tint)
            text(d, (M + 20, ry + 2), btn, 23, INK, M + 110, bold=True)
            text(d, (M + 116, ry + 2), c1, 21, INK, M + 392)
            text(d, (M + 400, ry + 2), c2, 21, INK, M + 688)
            text(d, (M + 696, ry + 2), c3, 21, INK, R - 16)
            ry += 74
        return ry

    y = 292
    y = mode_block(
        y,
        "기본 모드",
        "숏폼 · 이북 · 촬영 · 웹툰/웹소설",
        [
            ("상단", "상단 스와이프 · 이전 페이지", "오른쪽 스와이프 · 페이지 넘김", "볼륨 내리기 · 촬영"),
            ("중앙", "일시 정지", "좋아요", "슬립 모드"),
            ("하단", "하단 스와이프 · 다음 페이지", "왼쪽 스와이프 · 페이지 넘김", "볼륨 올리기 · 촬영"),
        ],
        CARD,
    )

    y += 26
    y = mode_block(
        y,
        "미디어 모드",
        "영상 · 음악 재생 제어 · 통화 수신",
        [
            ("상단", "이전 곡 · 영상", "슬립 모드", "볼륨 내리기 · 촬영"),
            ("중앙", "재생 · 정지", "통화 수신 · 종료", "전화 걸기(마지막 통화)"),
            ("하단", "다음 곡 · 영상", "홈 화면", "볼륨 올리기 · 촬영"),
        ],
        CARD,
    )

    # 되는 일 / 안 되는 일
    y += 30
    colw = (R - M - 24) // 2
    cards = [
        (M, GOOD_BG, GOOD, "되는 일", [
            "이북·웹소설 페이지 넘김",
            "세로 쇼츠·릴스 다음 영상",
            "셀카·단체사진 셔터",
            "음악 재생·볼륨·통화 수신",
            "앱 설치 없이 블루투스 연결",
            "케이스에 넣으면 충전",
            "손가락에 끼워 쥘 필요 없음",
            "가죽 파우치에 넣어 보관",
        ]),
        (M + colw + 24, WARN_BG, WARN, "안 되는 일", [
            "안드로이드 스크롤 감도 조절 (한 번에 약 2페이지)",
            "웹페이지·PDF 미세 스크롤",
            "갤럭시탭 가로모드 쇼츠 넘김(후기)",
            "버튼 동작을 반대로 바꾸기",
            "배터리 사용 시간 확인(표기 없음)",
            "아이폰은 '보조 터치' 설정 필요",
        ]),
    ]
    ch = 404
    for x, bg, col, head, items in cards:
        d.rounded_rectangle([x, y, x + colw, y + ch], radius=16, fill=bg)
        text(d, (x + 26, y + 22), head, 26, col, x + colw - 20, bold=True)
        yy = y + 74
        mark = "✓" if head == "되는 일" else "×"
        for it in items:
            lines = wrap(d, it, 20, colw - 80)
            text(d, (x + 26, yy), mark, 20, col, x + 60, bold=True)
            ty = yy
            for ln in lines:
                text(d, (x + 56, ty), ln, 20, col, x + colw - 18)
                ty += 29
            yy = ty + 10

    # 각주
    y += ch + 22
    d.rounded_rectangle([M, y, R, y + 96], radius=14, fill=TINT)
    text(d, (M + 26, y + 16), "모드 전환은 상단+하단 동시 클릭 · 표시등 보라색 3회", 21, INK, R - 20, bold=True)
    text(d, (M + 26, y + 54), "27,500원(쿠폰 8%) · KC R-R-ERZ-SOBTR1 · 평점 4.0 · 후기 42건", 20, SUB, R - 20)

    brand(d, H, "쿠팡 상품 상세·후기·상품문의 (2026-11-29)")
    out = os.path.join(IMG, "soymix-airing-modes.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/ring-remote-1.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "soymix-airing-sobtr1.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)
    return im


# ---------------------------------------------------------------- 버튼표
def buttons_table():
    src = "/workspace/downloads/ring-remote-4.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "soymix-airing-buttons.jpg")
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

    text(d, (72, 78), "링형 블루투스 리모컨 · 27,500원 · 후기 42건", 26, ACCENT, bold=True)
    text(d, (70, 150), "이북은 넘어가고", 86, PAPER, bold=True)
    text(d, (70, 254), "웹 스크롤은 두 페이지", 86, PAPER, 1010, bold=True)
    text(d, (72, 386), "소이믹스 에어링 SOBTR1 · 25×27mm·4g · 버튼 3개", 28, SUB, 1000)

    lines = [
        ("페이지 넘김·쇼츠·셀카 셔터는 됩니다", "세로 숏폼과 이북은 그대로 쓸 만합니다"),
        ("안드로이드 스크롤 감도는 못 바꿉니다", "한 번 누르면 약 두 페이지가 넘어갑니다"),
        ("같은 외형이 7,600원부터 보입니다", "값에 붙는 것은 로켓배송·KC·반품입니다"),
    ]
    cy = 462
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 28, PAPER, 1010, bold=True)
        text(d, (112, cy + 34), note, 23, (168, 166, 160), 1010)
        cy += 90

    card = (1100, 150, 1536, 700)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((400, 400), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-soymix-airing.png")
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

    text(d, (64, 58), "쿠팡 · 링형 블루투스 리모컨", 23, ACCENT, bold=True)
    text(d, (62, 104), "27,500원 소이믹스 에어링", 52, PAPER, 760, bold=True)
    text(d, (62, 172), "이북은 되고, 웹 스크롤은", 52, PAPER, 760, bold=True)
    text(d, (62, 240), "두 페이지씩 넘어갑니다", 52, PAPER, 760, bold=True)
    text(d, (64, 322), "SOBTR1 · 25×27mm·4g · 버튼 3개 · KC 인증 · 로켓배송", 23, SUB, 720)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["쿠폰 8% 적용", "평점 4.0 · 후기 42", "스크롤 감도 조절 불가"]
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

    out = os.path.join(OG, "og-soymix-airing.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    photo = product_photo()
    buttons_table()
    figure_modes()
    thumb_card(photo)
    og_card(photo)
