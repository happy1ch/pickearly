#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FoCase Rec CR1 글의 자체 제작 도해 2장 + OG 카드 + 대표 사진 정리.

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


# ---------------------------------------------------------------- 도해 1: 무료 한도
def figure_minutes():
    H = 1390
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "FoCase Rec CR1 · 무료 AI 전사 한도", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "1,800분인가,", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "600분인가", 52, INK, R + 40, bold=True)
    text(d, (M, 232), "같은 상품의 상품 페이지와 동봉 설명서가 서로 다른 숫자를 적고 있습니다", 23, SUB, R)

    # 두 개의 큰 카드
    y = 292
    d.rounded_rectangle([M, y, W // 2 - 14, y + 236], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 28, y + 22), "상품 페이지 · 상품 이미지", 23, SUB, W // 2 - 40)
    d.text((M + 28, y + 58), "1,800분", font=f(66, True), fill=ACCENT)
    text(d, (M + 30, y + 142), "월 · 평생 무료 (AI 전사 + 요약)", 22, INK, W // 2 - 40)
    text(d, (M + 30, y + 180), "\"free limit of 1800 minutes per month\"", 19, SUB, W // 2 - 40)

    x2 = W // 2 + 14
    d.rounded_rectangle([x2, y, R, y + 236], radius=16, fill=WARN_BG, outline=(214, 176, 156), width=2)
    text(d, (x2 + 28, y + 22), "동봉 설명서 (14개 언어 모두)", 23, WARN, R - 20)
    d.text((x2 + 28, y + 58), "600분", font=f(66, True), fill=WARN)
    text(d, (x2 + 30, y + 142), "월 · 평생 무료 (필사 + 요약)", 22, WARN, R - 20)
    text(d, (x2 + 30, y + 180), "\"월간 사용 시간은 600분으로 제한됩니다\"", 19, WARN, R - 20)

    para(d, (M, y + 266), "월 1,200분, 세 배 차이입니다. 어느 쪽이 실제인지는 페이지에도 설명서에도 적혀 있지 않습니다.", 24, INK, R - M, 1.4, True, "summary")

    # 막대 비교
    ty = y + 370
    text(d, (M, ty), "월 무료 전사 한도 비교 (분)", 26, INK, R, bold=True)
    rows = [
        ("CR1 · 페이지 표기", 1800, ACCENT, "1,800분"),
        ("CR1 · 설명서 표기", 600, WARN, "600분"),
        ("BOYA Notra Neo", 320, BLUE, "320분"),
        ("PLAUD Note (Starter)", 300, BLUE, "300분"),
    ]
    bar_x = M + 330
    bar_max = R - bar_x - 150
    by = ty + 58
    for label, val, col, tag in rows:
        text(d, (M, by + 6), label, 22, INK, bar_x - 16)
        bw = int(bar_max * val / 1800)
        d.rounded_rectangle([bar_x, by, bar_x + bw, by + 40], radius=8, fill=col)
        d.text((bar_x + bw + 16, by + 4), tag, font=f(24, True), fill=col)
        by += 66

    fy = para(d, (M, by + 8), "타사 수치는 각사 공식 안내 기준(2026-11-29)입니다. BOYA는 새 기기 등록 시 12개월간 600분으로 올려 준다는 안내가 따로 있습니다.", 20, SUB, R - M, 1.45, False, "foot1")
    fy = para(d, (M, fy + 4), "CR1의 두 숫자는 이 글에서 직접 대조한 값입니다 — 판매자에게 어느 쪽이 맞는지 물어보고 사십시오.", 20, WARN, R - M, 1.45, False, "foot2")

    # 계산
    cy = fy + 26
    d.rounded_rectangle([M, cy, R, cy + 130], radius=16, fill=TINT)
    text(d, (M + 30, cy + 18), "회의 시간으로 환산하면", 23, SUB, R - 30)
    text(d, (M + 30, cy + 56), "600분 = 10시간   ·   1,800분 = 30시간 (한 달 기준)", 30, INK, R - 30, bold=True)

    brand(d, H, "상품 페이지 · 동봉 설명서 대조 (2026-11-29)")
    out = os.path.join(IMG, "focase-rec-cr1-minutes.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2: 기기와 앱
def figure_roles():
    H = 1245
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "FoCase Rec CR1 · 역할 분담", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "기기에서 끝나는 일,", 50, INK, R + 40, bold=True)
    text(d, (M - 2, 156), "폰을 거치는 일", 50, INK, R + 40, bold=True)
    text(d, (M, 228), "이 기기에는 스피커가 없습니다. 녹음은 혼자 하고, 듣기와 AI는 앱이 합니다", 23, SUB, R)

    cols = [
        ("기기 (28g · 7mm · 64GB)", INK, [
            "버튼 2초 길게 — 녹음 시작·저장",
            "폰 없이 단독 녹음 (블루투스 불필요)",
            "폰 뒤에 붙여 통화 양쪽 녹음",
            "비밀번호 잠금 (기본 888888)",
            "파일 보관 · 이름은 녹음 시각",
        ]),
        ("앱 (FoCase Rec)", BLUE, [
            "파일 내려받기 (한 번에 1개)",
            "AI 전사 — 102개 언어",
            "AI 요약 — GPT-4o",
            "번역 · 마인드맵 · 공유",
            "이메일 계정 가입 필요",
        ]),
    ]
    y = 292
    cw = (R - M - 28) // 2
    for i, (head, col, items) in enumerate(cols):
        x = M + i * (cw + 28)
        d.rounded_rectangle([x, y, x + cw, y + 400], radius=16, fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + cw, y + 8], fill=col)
        text(d, (x + 26, y + 30), head, 25, col, x + cw - 20, bold=True)
        d.line([(x + 26, y + 76), (x + cw - 26, y + 76)], fill=LINE, width=2)
        iy = y + 94
        for it in items:
            d.ellipse([x + 28, iy + 10, x + 38, iy + 20], fill=col)
            text(d, (x + 52, iy), it, 21, INK, x + cw - 24, tag=it)
            iy += 58

    # 경고 스트립
    wy = y + 424
    d.rounded_rectangle([M, wy, R, wy + 210], radius=16, fill=WARN_BG)
    text(d, (M + 30, wy + 20), "설명서가 콕 집어 말하는 세 가지", 25, WARN, R - 30, bold=True)
    warns = [
        "통화 녹음 때 이어폰(유선·블루투스)을 끼면 녹음이 되지 않습니다 — 수화부 진동을 감지하는 방식입니다.",
        "케이스가 두꺼우면 통화 녹음이 약해집니다. 일반 녹음은 뒷면(마이크 구멍)을 위로 두십시오.",
        "MagSafe가 없는 폰은 동봉 자석판을 붙입니다. 다만 그 폰은 무선충전을 쓰지 못합니다.",
    ]
    for i, s in enumerate(warns):
        text(d, (M + 30, wy + 64 + i * 46), "·", 22, WARN, M + 50)
        text(d, (M + 50, wy + 62 + i * 46), s, 20, WARN, R - 30, tag=f"w{i}")

    # 유선 전송 표기 충돌
    dy = wy + 236
    d.rounded_rectangle([M, dy, R, dy + 180], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, dy + 20), "PC로 파일을 옮길 수 있는가 — 여기서도 두 문서가 다릅니다", 24, INK, R - 30, bold=True)
    text(d, (M + 30, dy + 62), "상세 설명: \"유선으로 컴퓨터 연결은 더 이상 지원하지 않습니다. 모든 파일은 앱으로 전송·관리합니다\"", 20, SUB, R - 30)
    text(d, (M + 30, dy + 100), "동봉 설명서: \"PC에 연결하면 각 파일이 .WAV와 .OPUS 두 형식이 됩니다. PC에서는 .WAV만 재생됩니다\"", 20, SUB, R - 30)
    text(d, (M + 30, dy + 140), "→ 지금 파는 물량의 실제 동작은 판매자에게 확인하는 편이 안전합니다.", 20, WARN, R - 30, bold=True)

    brand(d, H, "동봉 설명서(14개 언어) · 상세 설명 대조 (2026-11-29)")
    out = os.path.join(IMG, "focase-rec-cr1-roles.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/rec-4.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "focase-rec-cr1.jpg")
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
    text(d, (62, 112), "1,800분이라던", 58, PAPER, bold=True)
    text(d, (62, 186), "AI 녹음기", 58, PAPER, bold=True)
    text(d, (64, 290), "FoCase Rec CR1 · ₩49,300 · 64GB · 28g · 102개 언어(한국어 포함)", 24, SUB)

    chips = ["설명서는 600분", "KC 표기 없음", "배터리 시간 미표기"]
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

    out = os.path.join(OG, "og-focase-rec-cr1.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    for p in (IMG, OG, TIMG):
        os.makedirs(p, exist_ok=True)
    product_photo()
    figure_minutes()
    figure_roles()
    og_card()
