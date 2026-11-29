#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PLAUD 노트 Pro(PN0300) 글의 도해 2장 + 썸네일 + OG 카드 + 대표 사진.

본문 figure 는 폭 600px 로 표시되므로 1080px 캔버스에 글자를 크게 잡았다
(표시 배율 0.55 → 본문 26px 는 화면에서 약 14px).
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


# ---------------------------------------------------------------- 도해 1 · 요금 구조
def figure_plans():
    H = 1560
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "PLAUD 노트 Pro · 요금의 구조", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "‘월 300분 무료’는", 54, INK, R + 40, bold=True)
    text(d, (M - 2, 160), "녹음이 아니라 전사입니다", 54, INK, R + 40, bold=True)
    text(d, (M, 238), "녹음·청취는 시간 제한 없이 되고, 글로 바꾸는 양만 월 300분입니다", 23, SUB, R)

    # 표 머리
    y = 300
    d.rounded_rectangle([M, y, R, y + 56], radius=10, fill=INK)
    text(d, (M + 26, y + 14), "플랜", 22, PAPER, M + 200, bold=True)
    text(d, (M + 210, y + 14), "값", 22, PAPER, M + 560, bold=True)
    text(d, (M + 590, y + 14), "전사", 22, PAPER, R - 20, bold=True)

    rows = [
        ("Starter", "무료", "월 300분", SUB, CARD),
        ("Pro", "월 27,500원\n연 165,000원", "월 1,200분", INK, CARD),
        ("Unlimited", "월 45,000원\n연 349,000원", "하루 최대 24시간", INK, CARD),
    ]
    y += 66
    for name, price, mins, col, bg in rows:
        d.rounded_rectangle([M, y, R, y + 106], radius=12, fill=bg, outline=LINE, width=2)
        text(d, (M + 26, y + 36), name, 30, col, M + 200, bold=True)
        pl = price.split("\n")
        text(d, (M + 210, y + 20), pl[0], 26, col, M + 600, bold=True, tag=name)
        if len(pl) > 1:
            text(d, (M + 210, y + 58), pl[1], 26, col, M + 600, bold=True, tag=name)
        text(d, (M + 620, y + 36), mins, 26, col, R - 24, bold=True, tag=name)
        y += 116

    # 첫해 합계
    text(d, (M + 26, y + 8), "기기 298,000원 + 첫해 구독 → Starter 298,000원 · Pro 463,000원 · Unlimited 647,000원", 20, SUB, R - 20)

    # 추가 분
    y += 48
    d.rounded_rectangle([M, y, R, y + 214], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 26, y + 20), "구독 없이 그때만 사는 ‘추가 분’", 26, ACCENT, R - 26, bold=True)
    packs = [("120분", "4,400원"), ("600분", "19,000원"), ("3,000분", "88,000원"), ("6,000분", "149,000원")]
    px = M + 26
    for label, price in packs:
        text(d, (px, y + 72), label, 22, SUB, px + 200)
        text(d, (px, y + 104), price, 30, INK, px + 240, bold=True)
        px += 240
    text(d, (M + 26, y + 164), "120분 4,400원 = 분당 36.66원 · 가장 비싼 단가, 6,000분은 분당 24.83원", 20, SUB, R - 26)

    # 손익분기
    y += 234
    d.rounded_rectangle([M, y, R, y + 176], radius=16, fill=GOOD_BG)
    text(d, (M + 30, y + 22), "그래서 언제 Pro가 이득인가", 27, GOOD, R - 30, bold=True)
    para(
        d,
        (M + 30, y + 66),
        "월 300분을 넘는 양이 매달 675분(11시간 15분)을 넘으면, 120분 추가 분(4,400원)을 사는 것보다 "
        "연간 Pro 165,000원이 쌉니다. 월 1,200분을 꽉 채워 쓰면 추가 분으로는 월 33,000원이 들어 "
        "연 396,000원이 됩니다.",
        21,
        GOOD,
        R - M - 64,
        1.5,
    )

    # 주의
    y += 196
    d.rounded_rectangle([M, y, R, y + 214], radius=16, fill=WARN_BG)
    text(d, (M + 30, y + 22), "요금 페이지마다 숫자가 다릅니다", 26, ACCENT, R - 30, bold=True)
    yy = y + 66
    for ln in [
        "요금제 안내 페이지: 연간 Pro 165,000원(월 13,750원 환산) · Unlimited 349,000원.",
        "스토어 첫 화면: 연간 Pro 16,500원/월(연 198,000원 환산) · Unlimited 29,083.4원/월.",
        "결제 화면에 찍히는 금액이 기준입니다. 분은 다음 달로 넘어가지 않고, 기기를 계정에 연결해야 Starter 300분이 열립니다.",
    ]:
        yy = para(d, (M + 30, yy), "· " + ln, 20, WARN, R - M - 64, 1.45)

    brand(d, H, "plaud.kr 요금제 안내 · 쿠팡 상품 페이지 (2026-11-29)")
    out = os.path.join(IMG, "plaud-note-pro-plans.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2 · 확인 5가지
def figure_check():
    H = 1580
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "PLAUD 노트 Pro · 결제 전 확인", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "통화 녹음은 버튼을", 54, INK, R + 40, bold=True)
    text(d, (M - 2, 160), "눌러야 시작됩니다", 54, INK, R + 40, bold=True)
    text(d, (M, 238), "공식 사용설명서 FAQ와 쿠팡 상품 페이지에서 확인한 조건입니다", 23, SUB, R)

    cards = [
        (
            "01  통화 녹음은 수동입니다",
            "폰 뒷면에 붙인 뒤 기기의 녹음 버튼을 직접 눌러야 시작·종료됩니다. 노트 Pro는 통화 진동을 감지해 모드만 바꿉니다. 블루투스 이어폰을 쓰면 녹음이 안 되고, 통화 볼륨 70% 이상·얇은 케이스가 조건입니다.",
        ),
        (
            "02  충전은 전용 케이블뿐입니다",
            "USB-C 단자가 아니라 구매 시 들어 있는 전용 포고핀 마그네틱 케이블로만 충전됩니다. 잃어버리면 고객센터로 재구매해야 하고, 5V 일반 어댑터를 권장합니다(고출력 고속 충전기 제외).",
        ),
        (
            "03  번역 전사는 공식이 아닙니다",
            "외국어 음성을 한국어로 바로 번역해 전사하는 기능은 공식 지원하지 않습니다. 전사는 원어로 하고, AI 요약본을 만들 때 템플릿 언어만 바꿀 수 있습니다.",
        ),
        (
            "04  이번 주는 공식 스토어가 쌉니다",
            "plaud.kr은 11/30 23:55까지 268,000원(정가 329,000원)에 배송비 3,000원 — 합계 271,000원. 쿠팡은 298,000원 무료배송이라 27,000원 차이입니다.",
        ),
        (
            "05  후기 408건의 ‘음질’ 한 줄",
            "최고 평가가 82%지만, 가장 많이 눌린 후기(도움 132)는 “스마트폰 녹음 품질의 절반도 안 된다”입니다. 조용한 회의실·근거리 대화는 무난하고, 강의장·소음이 많은 곳은 실물로 확인하십시오.",
        ),
    ]
    y = 292
    for head, body in cards:
        lines = wrap(d, body, 21, R - M - 110)
        h = 96 + int(len(lines) * 21 * 1.45)
        d.rounded_rectangle([M, y, R, y + h], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 24, y + 22), head, 27, INK, R - 24, bold=True, tag=head)
        para(d, (M + 24, y + 68), body, 21, SUB, R - M - 60, 1.45)
        y += h + 18

    y += 8
    d.rounded_rectangle([M, y, R, y + 158], radius=16, fill=WARN_BG)
    text(d, (M + 30, y + 20), "이름만 같은 92,900원 상품", 26, ACCENT, R - 30, bold=True)
    para(
        d,
        (M + 30, y + 62),
        "같은 페이지에 ‘플라우드 노트 프로’라는 이름의 8GB 상품이 92,900원에 뜹니다. PN0300은 64GB이고 "
        "KC 번호가 R-R-J5Z-PN0300입니다. 상품번호 9217048870, 품번 PN0300, 64GB를 확인하십시오.",
        20,
        WARN,
        R - M - 64,
        1.5,
    )

    brand(d, H, "plaud.kr 사용설명서 FAQ · 공식 스토어 · 쿠팡 (2026-11-29)")
    out = os.path.join(IMG, "plaud-note-pro-checklist.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/rec-1.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "plaud-note-pro-pn0300.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)
    return im


# ---------------------------------------------------------------- 썸네일
def thumb_card(photo):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=ACCENT)

    text(d, (72, 78), "AI 녹음기 · 298,000원 · 후기 408건", 26, ACCENT, bold=True)
    text(d, (70, 150), "‘월 300분 무료’는", 86, PAPER, bold=True)
    text(d, (70, 254), "녹음이 아닙니다", 86, PAPER, bold=True)
    text(d, (72, 386), "PLAUD 노트 Pro · PN0300 · 64GB · 월 300분은 전사 한도", 28, SUB, 1000)

    lines = [
        ("녹음은 무제한, 전사만 월 300분", "넘기면 Pro 월 1,200분 또는 120분 4,400원"),
        ("통화 녹음은 버튼을 눌러야", "블루투스 이어폰 금지 · 볼륨 70% 이상"),
        ("충전은 전용 포고핀 케이블", "USB-C 아님 · 분실하면 재구매"),
    ]
    cy = 462
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 28, PAPER, 980, bold=True)
        text(d, (112, cy + 34), note, 23, (168, 166, 160), 980)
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

    out = os.path.join(IMG, "thumb-plaud-note-pro.png")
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

    text(d, (64, 58), "쿠팡 · AI 녹음기", 23, ACCENT, bold=True)
    text(d, (62, 104), "298,000원 PLAUD 노트 Pro", 52, PAPER, bold=True)
    text(d, (62, 172), "‘월 300분’은 녹음이 아닙니다", 52, PAPER, bold=True)
    text(d, (64, 262), "PN0300 · 64GB · 30g · 통화 녹음 수동 · 전용 충전 케이블", 24, SUB, 700)

    chips = ["전사 300분 무료", "Pro 연 165,000원", "공식 271,000원"]
    cy = 300
    for c in chips:
        wd = tw(d, c, 23)
        x1 = w - 64
        x0 = x1 - wd - 44
        d.rounded_rectangle([x0, cy, x1, cy + 52], radius=26, outline=(255, 255, 255, 55), width=2)
        d.text((x0 + 22, cy + 13), c, font=f(23), fill=(228, 224, 216))
        cy += 66

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-plaud-note-pro.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    photo = product_photo()
    figure_plans()
    figure_check()
    thumb_card(photo)
    og_card(photo)
