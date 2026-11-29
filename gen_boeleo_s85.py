#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""boeleo S85 글의 자체 제작 도해 2장 + OG 카드 + 대표 사진 정리.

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

W = 1080
M = 72          # 좌우 여백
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
    """공백 기준 줄바꿈 (한국어 문장)."""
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
def figure_layers():
    H = 1424
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "BOELEO S85 · 언어의 층", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "'138개 언어'는", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "온라인 숫자입니다", 52, INK, R + 40, bold=True)
    text(d, (M, 232), "음성은 10개, 오프라인은 17개, 사진은 74개 — 층마다 범위가 다릅니다", 24, SUB, R)

    rows = [
        ("음성 입·출력", "10개 언어", "한국어 포함 · 아랍·중국·영어·프랑스·이탈리아·일본·포르투갈·러시아·스페인", ACCENT),
        ("온라인 번역", "138개", "Wi-Fi 또는 휴대폰 핫스폿이 있어야 동작", INK),
        ("오프라인 번역", "17개", "목록이 공개되지 않음 · 한국어 포함 여부 미확인", WARN),
        ("사진 번역", "74 / 40", "온라인 74개 · 오프라인 40개 (5MP 카메라)", INK),
        ("그룹 통역", "117명", "같은 기기를 쓰는 사람끼리 QR·ID로 한 방에", INK),
        ("ChatGPT 음성비서", "범위 미기재", "계정·구독·사용료 조건이 페이지와 설명서에 없음", WARN),
    ]
    y = 296
    rh = 118
    for i, (k, v, note, col) in enumerate(rows):
        d.rounded_rectangle([M, y, R, y + rh - 14], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 26, y + 20), k, 25, SUB, M + 320)
        text(d, (M + 272, y + 14), v, 34, col, R - 30, bold=True, tag=k)
        text(d, (M + 26, y + 62), note, 21, SUB, R - 40, tag=k + " note")
        y += rh

    # 짧은 요약 띠
    by = y + 18
    d.rounded_rectangle([M, by, R, by + 108], radius=16, fill=TINT)
    text(d, (M + 30, by + 20), "정리하면", 24, ACCENT, R - 30, bold=True)
    text(d, (M + 30, by + 56), "여행지에서 말로 주고받는 통역은 10개 언어 안에서, 그 밖의 언어는 화면 속 텍스트로.", 22, INK, R - 30)

    wy = by + 132
    d.rounded_rectangle([M, wy, R, wy + 168], radius=16, fill=WARN_BG)
    text(d, (M + 30, wy + 22), "설명서와 상세 페이지에 끝내 없던 것", 26, ACCENT, R - 30, bold=True)
    yy = wy + 64
    for ln in [
        "17개 오프라인 언어의 목록, ChatGPT의 무료 사용 범위, 기기의 무게(그램).",
        "이 셋은 판매자에게 문의해야 확인되는 항목입니다. 추측으로 채우지 않았습니다.",
    ]:
        yy = para(d, (M + 30, yy), "· " + ln, 21, WARN, R - 60, 1.5)

    brand(d, H, "판매 페이지 상세 · 동봉 설명서(PDF) 대조 (2026-11-29)")
    out = os.path.join(IMG, "boeleo-s85-languages.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2
def figure_check():
    H = 1432
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 56), "BOELEO S85 · 결제 전 확인 순서", 27, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "58,400원이", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "63,426원이 됩니다", 52, INK, R + 40, bold=True)
    text(d, (M, 232), "값·인증·AI 사용료·후기 — 이 순서로 확인하십시오", 24, SUB, R)

    # 가격 계산
    y = 298
    d.rounded_rectangle([M, y, R, y + 272], radius=16, fill=CARD, outline=LINE, width=2)
    text(d, (M + 30, y + 24), "01  배송비가 따로 붙습니다", 28, INK, R - 30, bold=True)
    d.line([(M + 30, y + 76), (R - 30, y + 76)], fill=LINE, width=2)
    lines = [("상품가", "₩58,400", SUB), ("배송비(Standard)", "₩5,026", SUB), ("실결제 합계", "₩63,426", ACCENT)]
    ly = y + 90
    for label, val, col in lines:
        text(d, (M + 30, ly), label, 24, SUB, R - 200)
        d.text((R - 30, ly - 4), val, font=f(30, True), fill=col, anchor="ra")
        ly += 48
    d.line([(M + 30, y + 234), (R - 30, y + 234)], fill=(232, 227, 217), width=1)
    text(d, (M + 30, y + 242), "2개 이상 담으면 2% 추가 할인 · 도착 12월 5~10일 · 재고 48개", 20, SUB, R - 30)

    # 세 칸 카드
    y2 = y + 292
    cards = [
        ("02", "KC 인증 표기 없음", "규격란에는 미국 FCC ID(2BE3N-S85)만 있습니다. 개인 사용 직구는 통관되지만, 국내 재판매·양도는 안 됩니다."),
        ("03", "ChatGPT 사용료 불명", "설명서는 화면 조작만 설명합니다. 계정·구독·토큰 제한이 있는지 페이지에 적혀 있지 않습니다."),
        ("04", "후기 90건은 이 상품 것", "4.8점(90건)이 전부 이 판매자 상품의 인증 구매 후기입니다. 다만 한국어 사용 후기는 아직 없습니다."),
    ]
    for num, head, body in cards:
        d.rounded_rectangle([M, y2, R, y2 + 146], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 26, y2 + 22), num, 26, ACCENT, M + 84, bold=True)
        text(d, (M + 86, y2 + 18), head, 28, INK, R - 20, bold=True, tag=head)
        para(d, (M + 86, y2 + 64), body, 21, SUB, R - M - 120, 1.42)
        y2 += 164

    # 함정 상자
    wy = y2 + 12
    d.rounded_rectangle([M, wy, R, wy + 216], radius=16, fill=WARN_BG)
    text(d, (M + 30, wy + 22), "같은 이름의 'S85PRO'가 더 싸게 보일 때", 26, ACCENT, R - 30, bold=True)
    para(
        d,
        (M + 30, wy + 66),
        "이 상품 페이지 아래 관련 상품에 S85PRO가 ₩57,200·무료배송으로 뜹니다. 합계로는 6,226원 쌉니다. "
        "다만 그 페이지의 4.9점(178건)은 여러 판매자의 유사 상품 후기를 합친 값이고, 이 판매자 자체 후기는 "
        "16건·4.6점, 재고는 7개였습니다. 평점 숫자만으로 고르면 안 되는 이유입니다.",
        20,
        WARN,
        R - M - 64,
        1.5,
    )

    brand(d, H, "알리익스프레스 상품 페이지 · 관련 상품 대조 (2026-11-29)")
    out = os.path.join(IMG, "boeleo-s85-checklist.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = "/workspace/downloads/cand-ali-3.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "boeleo-s85.jpg")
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
    text(d, (62, 112), "6만 3천 원 138개 언어 통역기,", 58, PAPER, bold=True)
    text(d, (62, 186), "온라인과 오프라인의 경계", 58, PAPER, bold=True)
    text(d, (64, 290), "boeleo S85 · ₩58,400 + 배송 ₩5,026 = ₩63,426 · 3.54인치 터치스크린", 24, SUB)

    chips = ["온라인 138 · 오프라인 17", "한국어 음성 입·출력", "KC 인증 표기 없음"]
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

    out = os.path.join(OG, "og-boeleo-s85.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    product_photo()
    figure_layers()
    figure_check()
    og_card()
