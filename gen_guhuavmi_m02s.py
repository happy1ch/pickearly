#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI 스마트 안경(M02S) 글의 자체 제작 도해 2장 + OG 카드 + 대표 사진 정리.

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
TIMG = os.path.join(ROOT, "theme", "assets", "images")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (226, 80, 43)
SUB = (122, 124, 130)
LINE = (206, 200, 188)
CARD = (255, 255, 255)
WARN = (150, 60, 30)
WARN_BG = (247, 233, 226)
TINT = (241, 237, 229)
OK = (46, 92, 66)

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


# ---------------------------------------------------------------- 도해 1
def figure_claims():
    H = 1640
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "M02S AI 스마트 안경 · 제목과 규격", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "제목의 4K는", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "영상 해상도가 아닙니다", 52, INK, R + 40, bold=True)
    text(d, (M, 232), "같은 페이지 안에서 상품명과 규격란이 어긋나는 항목만 모았습니다", 24, SUB, R)

    rows = [
        ("해상도", "4K (상품명)", "사진·영상 1080P 30프레임 / High Definition 1080p", WARN),
        ("화면 규격란", "3840*2160", "Monitor Resolution 항목 — 촬영 해상도와 다른 값", WARN),
        ("Wi-Fi", "WIFI (상품명)", "WIFI Standard: NONE / 기기 자체는 인터넷에 붙지 않음", WARN),
        ("Wi-Fi의 쓰임", "폰으로 전송", "설명서: 촬영 파일을 앱으로 가져올 때만 Wi-Fi 사용", INK),
        ("번역 언어", "150+ (상품명)", "규격란 Language 목록은 18개(한국어 포함)", INK),
        ("카메라", "800만 화소", "Sony 219 센서 · AF · OIS · 소프트웨어 손떨림 보정", OK),
        ("저장 공간", "16GB", "RAM 16GB / Memory 2GB(16Gb) 표기가 함께 적혀 있음", INK),
        ("번역·AI 처리", "ChatGPT", "폰 앱이 전면에 떠 있어야 동작 · 웨이크워드 'Hey Cyan'", INK),
        ("앱 이름", "HeyCyan", "설명서는 'HeyYan' — 표기가 서로 다름", WARN),
    ]
    y = 296
    rh = 112
    for k, v, note, col in rows:
        d.rounded_rectangle([M, y, R, y + rh - 14], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 26, y + 20), k, 25, SUB, M + 300)
        text(d, (M + 292, y + 14), v, 32, col, R - 30, bold=True, tag=k)
        text(d, (M + 26, y + 62), note, 21, SUB, R - 34, tag=k + " note")
        y += rh

    by = y + 14
    d.rounded_rectangle([M, by, R, by + 128], radius=16, fill=TINT)
    text(d, (M + 30, by + 18), "정리하면", 24, ACCENT, R - 30, bold=True)
    para(
        d,
        (M + 30, by + 54),
        "이 안경은 800만 화소 카메라로 1080p 30프레임을 찍어 16GB에 저장하고, 그 파일을 폰 앱으로 넘겨 보는 기기입니다. "
        "번역과 ChatGPT는 안경이 아니라 폰 앱이 합니다.",
        21,
        INK,
        R - M - 60,
        1.45,
    )

    brand(d, H, "상품 페이지 규격란 · 동봉 설명서 대조 (2026-11-29)")
    out = os.path.join(IMG, "guhuavmi-m02s-spec-layers.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2
def figure_check():
    H = 1660
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "M02S AI 스마트 안경 · 결제 전 확인", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "56,500원에", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "딸려 오는 다섯 가지", 52, INK, R + 40, bold=True)
    text(d, (M, 232), "값·후기·인증·배터리·녹화 표시등 — 이 순서로 확인하십시오", 24, SUB, R)

    # 01 가격
    y = 296
    d.rounded_rectangle([M, y, R, y + 250], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 22), "01  값과 재고", 28, INK, R - 30, bold=True)
    d.line([(M + 30, y + 72), (R - 30, y + 72)], fill=LINE, width=2)
    lines = [("정가 표시", "₩122,146", SUB), ("블랙프라이데이 특가", "₩56,500", ACCENT)]
    ly = y + 88
    for label, val, col in lines:
        text(d, (M + 30, ly), label, 24, SUB, R - 240)
        d.text((R - 30, ly - 4), val, font=f(30, True), fill=col, anchor="ra")
        ly += 50
    text(d, (M + 30, y + 196), "무료배송 · 도착 12월 3~5일 표기 · 재고 7개(11/29 14:20) · 1인 수량 제한 표기 없음", 20, SUB, R - 30)

    # 02~05 카드
    y2 = y + 270
    cards = [
        ("02", "후기 792건은 이 셀러 것만이 아닙니다", "페이지가 '여러 판매자의 유사 상품 후기·판매량 합산'이라고 밝히고, 후기마다 'Review for similar item'이 붙습니다. 문장이 같은 5점 후기도 여러 건입니다."),
        ("03", "KC 인증 표기가 없습니다", "규격란에 미국 FCC ID(2A5HP-M02S)만 있습니다. 개인 사용 직구는 통관되지만 국내 재판매·양도는 안 되고, 국내 A/S도 없습니다."),
        ("04", "도수 렌즈는 넣을 수 없다고 적혀 있습니다", "Lenses Degree: No, Frame Replace Available: no. 기본 렌즈는 도수 없는 변색·선글라스 렌즈입니다."),
        ("05", "녹화 중에는 표시등이 꺼지지 않습니다", "설명서는 촬영 때 LED가 점멸·상시 점등한다고만 적고, 끄는 설정을 두지 않았습니다. 배터리 15% 아래로는 촬영이 막힙니다."),
    ]
    for num, head, body in cards:
        d.rounded_rectangle([M, y2, R, y2 + 170], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 26, y2 + 22), num, 26, ACCENT, M + 84, bold=True)
        text(d, (M + 86, y2 + 18), head, 26, INK, R - 20, bold=True, tag=head)
        para(d, (M + 86, y2 + 62), body, 20, SUB, R - M - 120, 1.45)
        y2 += 188

    wy = y2 + 6
    d.rounded_rectangle([M, wy, R, wy + 150], radius=16, fill=WARN_BG)
    text(d, (M + 30, wy + 20), "배터리는 '음악 7시간·통화 4시간'까지 적혀 있습니다", 24, ACCENT, R - 30, bold=True)
    para(
        d,
        (M + 30, wy + 62),
        "대신 녹화 시간은 페이지·설명서 어디에도 없습니다. 영상 촬영을 오래 할 목적이면 판매자에게 먼저 물으십시오.",
        20,
        WARN,
        R - M - 60,
        1.5,
    )

    brand(d, H, "상품 페이지 · 동봉 설명서 대조 (2026-11-29 14:20)")
    out = os.path.join(IMG, "guhuavmi-m02s-checklist.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/cand-ali-1.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "guhuavmi-m02s.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)


# ---------------------------------------------------------------- OG
def og_card():
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 300, 0, w, 8], fill=ACCENT)

    text(d, (64, 62), "알리 · AI 아이디어 기기", 23, ACCENT, bold=True)
    text(d, (62, 112), "4K라 적힌 5만 6천 원", 58, PAPER, bold=True)
    text(d, (62, 186), "AI 스마트 안경", 58, PAPER, bold=True)
    text(d, (64, 290), "M02S · 800만 화소 · 실제 촬영 1080P 30fps · 18개 언어", 24, SUB)

    chips = ["제목 4K · 규격 1080p", "후기 792건은 합산치", "KC 표기 없음"]
    cy = 236
    for c in chips:
        wd = tw(d, c, 24)
        x1 = w - 64
        x0 = x1 - wd - 48
        d.rounded_rectangle([x0, cy, x1, cy + 56], radius=28, outline=(255, 255, 255, 55), width=2)
        d.text((x0 + 24, cy + 14), c, font=f(24), fill=(228, 224, 216))
        cy += 72

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-guhuavmi-m02s.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG, TIMG):
        os.makedirs(p, exist_ok=True)
    product_photo()
    figure_claims()
    figure_check()
    og_card()
