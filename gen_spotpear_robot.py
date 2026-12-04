#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SpotPear 딥시크 AI 로봇볼 글의 실사 1장 + 도해 3장 + 썸네일 + OG."""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/workspace/handoffs/📖-복음적-예배-성서공회-저작권-표기-반영-재빌드/work/fonts/NotoSansCJKkr-Bold.otf"
ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "docs", "assets", "images")
OG = os.path.join(ROOT, "docs", "assets", "og")

INK = (21, 23, 27)
PAPER = (251, 249, 245)
ACCENT = (198, 62, 32)
SUB = (122, 124, 130)
LINE = (206, 200, 188)
CARD = (255, 255, 255)
WARN = (150, 60, 30)
WARN_BG = (247, 233, 226)
TINT = (241, 237, 229)
GOOD = (32, 92, 70)
GOOD_BG = (231, 240, 235)
COBALT = (37, 71, 216)
COBALT_BG = (232, 236, 248)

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


def texture(d, w, h, alpha=7):
    for x in range(-h, w, 26):
        d.line([(x, h), (x + h, 0)], fill=(21, 23, 27, alpha), width=1)


def brand(d, h, note):
    d.line([(M, h - 66), (M + 52, h - 66)], fill=ACCENT, width=4)
    wm = text(d, (M + 64, h - 84), "PickEarly", 28, INK, bold=True)
    text(d, (M + 64 + wm + 18, h - 80), "얼리어답터 연구소", 22, SUB)
    d.text((R, h - 80), note, font=f(20), fill=SUB, anchor="ra")


# ---------------------------------------------------------------- 실사
def product_photo():
    src = "/workspace/downloads/pickearly-2/ESP32-S3-1.28inch-AI-legs-02.jpg"
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "spotpear-robot.jpg")
    im.save(out, quality=92, optimize=True)
    print(out, im.size)
    return im


# ---------------------------------------------------------------- 도해 1 · 옵션과 값
def figure_options():
    H = 1030
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "알리익스프레스 · 2026-12-04 확인", 23, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "옵션 5개,", 54, INK, R + 40, bold=True)
    text(d, (M - 2, 160), "값은 19,950~41,900원", 50, INK, R + 40, bold=True)
    text(d, (M, 240), "같은 기기가 두 페이지로 올라와 있습니다 · 무료배송", 20, SUB, R)

    half = (R - M - 28) // 2
    cards = [
        ("로봇볼 페이지 (이 글)", "평점 4.8 · 후기 18건 · 127대 판매", ACCENT,
         [("배터리 + 터치", "33,200원", "추천 · 5개 남음", GOOD),
          ("배터리만", "30,600원", "", INK),
          ("배터리·터치 없음", "28,000원", "", INK)]),
        ("1,000대 판매 페이지", "평점 4.6 · 후기 114건 · 1,000대+", (90, 88, 84),
         [("배터리 + 터치", "34,800원", "6개 남음", INK),
          ("배터리만", "29,750원", "4개 남음", INK),
          ("배터리·터치 없음", "27,100원", "9개 남음", INK),
          ("다리 + 5MP 카메라", "41,900원", "2개 남음", INK),
          ("ESP32-S3-1.28inch-AI", "19,950원", "품절 · 배송 불가", ACCENT)]),
    ]
    y = 290
    for idx, (title, sub, col, rows) in enumerate(cards):
        x0 = M + idx * (half + 28)
        x1 = x0 + half
        rh = 62
        ch = 96 + rh * len(rows) + 16
        d.rounded_rectangle([x0, y, x1, y + ch], radius=16,
                            fill=CARD if idx == 0 else (247, 244, 238),
                            outline=col if idx == 0 else LINE, width=3 if idx == 0 else 2)
        text(d, (x0 + 22, y + 18), title, 21, col, x1 - 16, bold=True)
        text(d, (x0 + 22, y + 50), sub, 18, SUB, x1 - 16)
        yy = y + 88
        for name, price, note, ncol in rows:
            if note.startswith("추천"):
                d.rounded_rectangle([x0 + 12, yy - 6, x1 - 12, yy + rh - 12], radius=10, fill=GOOD_BG)
            strike = note.startswith("품절")
            text(d, (x0 + 22, yy + 6), name, 18, (150, 146, 138) if strike else INK, x1 - 130, bold=True)
            if strike:
                wtxt = tw(d, name, 18, True)
                d.line([(x0 + 22, yy + 20), (x0 + 22 + wtxt, yy + 20)], fill=(150, 146, 138), width=2)
            d.text((x1 - 24, yy + 4), price, font=f(23, True),
                   fill=(150, 146, 138) if strike else INK, anchor="ra")
            if note:
                text(d, (x0 + 22, yy + 34), note, 15, ncol, x1 - 20)
            yy += rh

    y += max(96 + 62 * 3 + 16, 96 + 62 * 5 + 16) + 30
    d.rounded_rectangle([M, y, R, y + 172], radius=16, fill=WARN_BG)
    text(d, (M + 24, y + 18), "광고의 19,950원은 살 수 없습니다", 23, WARN, R - 20, bold=True)
    for i, ln in enumerate(wrap(d, "그 옵션은 품절에 한국 배송까지 막혀 있습니다. 지금 살 수 있는 최저는 27,100원(배터리·터치 없음)이고, 들고 다니려면 33,200원 구성이 맞습니다. 같은 구성이 페이지에 따라 1,600원 차이납니다.", 20, R - M - 48)):
        text(d, (M + 24, y + 60 + i * 28), ln, 20, WARN, R - 20)

    brand(d, H, "알리 상품 1005009140535524 · 1005008821384965")
    out = os.path.join(IMG, "spotpear-options.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2 · 기능과 설정
def figure_how():
    H = 1010
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "SpotPear ESP32-S3 1.28인치 · 펌웨어로 세 가지", 22, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "AI 장난감인데,", 52, INK, R + 40, bold=True)
    text(d, (M - 2, 158), "속은 개발 보드입니다", 52, INK, R + 40, bold=True)
    text(d, (M, 240), "기본 펌웨어는 AI 대화 · 제조사가 시계·ESPHome 펌웨어를 따로 제공", 20, SUB, R)

    feats = [
        ("① AI 대화", "부르면 깨어나 말을 알아듣고, 화면에 표정과 답이 뜹니다.",
         "모델: 딥시크 V3 · Qwen2.5 · Doubao · QwenMax2.5(클라우드 처리)"),
        ("② 시계·날씨", "웨더 클록 펌웨어를 올리면 시간·날씨를 띄우는 책상 위 오브제.",
         "화면 1.28형 240×240 원형 LCD"),
        ("③ ESPHome", "홈어시스턴트 노드로. 온도 표시·알림·음성 비서로 쓰는 사용기.",
         "ESP32-S3 N16R8(16MB 플래시 · 8MB PSRAM)"),
    ]
    y = 300
    for head, body, note in feats:
        d.rounded_rectangle([M, y, R, y + 110], radius=14, fill=CARD, outline=LINE, width=2)
        text(d, (M + 24, y + 16), head, 26, INK, R - 20, bold=True)
        text(d, (M + 24, y + 54), body, 19, (80, 78, 74), R - 20)
        text(d, (M + 24, y + 82), note, 17, SUB, R - 20)
        y += 126

    y += 8
    d.rounded_rectangle([M, y, R, y + 90], radius=14, fill=TINT)
    text(d, (M + 24, y + 14), "몸값은 여기까지", 19, SUB, R, bold=True)
    text(d, (M + 24, y + 44), "터치(선택) · 배터리(선택) · 마이크·스피커 · 분리형 다리 · SD 슬롯 · USB-C", 19, INK, R - 20, bold=True)

    y += 116
    d.rounded_rectangle([M, y, R, y + 122], radius=14, fill=COBALT_BG)
    text(d, (M + 24, y + 14), "값이 갈리는 이유", 19, COBALT, R, bold=True)
    for i, ln in enumerate(wrap(d, "28,000원은 배터리·터치가 빠진 '책상 고정형'입니다. 충전해서 들고 다니려면 33,200원 구성이 필요합니다.", 19, R - M - 48)):
        text(d, (M + 24, y + 46 + i * 26), ln, 19, (34, 48, 92), R - 20)

    brand(d, H, "SpotPear 공식 위키 · 알리 상품 설명")
    out = os.path.join(IMG, "spotpear-how.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 3 · 설정과 한계
def figure_limits():
    H = 1000
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 54), "사기 전에 알아야 할 것 · 2026-12-04", 22, ACCENT, R, bold=True)
    text(d, (M - 2, 96), "앱이 아니라 웹 콘솔,", 48, INK, R + 40, bold=True)
    text(d, (M - 2, 154), "한국어 보장은 없습니다", 48, INK, R + 40, bold=True)
    text(d, (M, 232), "제조사 위키의 설정 순서 그대로", 20, SUB, R)

    steps = [
        ("1", "전원을 켜면 기기가 Xiaozhi-xxxx 핫스팟을 만듭니다. 휴대폰을 붙입니다."),
        ("2", "설정 페이지에서 집 와이파이(2.4GHz 전용)와 비밀번호를 넣습니다."),
        ("3", "화면에 뜨는 기기 코드를 확인합니다."),
        ("4", "샤오즈 콘솔(xiaozhi.me)에서 휴대폰 번호로 가입하고 기기 코드를 등록합니다."),
        ("5", "재부팅 후 부팅 버튼을 눌러 대화를 시작합니다. 음성 호출은 성문 등록이 필요합니다."),
    ]
    y = 288
    for num, body in steps:
        d.ellipse([M, y + 4, M + 38, y + 42], fill=INK)
        d.text((M + 19, y + 10), num, font=f(21, True), fill=PAPER, anchor="ma")
        text(d, (M + 56, y + 8), body, 19, INK, R - 10)
        y += 58

    y += 8
    d.rounded_rectangle([M, y, R, y + 96], radius=14, fill=WARN_BG)
    text(d, (M + 24, y + 14), "반드시 — 콘솔에서 OTA 자동 업데이트를 끄십시오", 21, WARN, R - 20, bold=True)
    for i, ln in enumerate(wrap(d, "켜 두면 이후 업데이트에서 화면이 꺼질 수 있고, 그때는 펌웨어를 다시 구워야 합니다.", 19, R - M - 48)):
        text(d, (M + 24, y + 50 + i * 26), ln, 19, WARN, R - 20)

    y += 124
    cols = [
        ("한국어 대화", "보장되지 않음", "후기에 러시아어·영어 사례는 있지만 한국어 사용기는 확인하지 못했습니다."),
        ("콘솔·화면 문구", "중국어·영어", "기본 화면에 중국어 '대기' 표시가 뜹니다."),
        ("마이크·배터리", "감도 아쉬움 · 하루", "상품평 태그 'poor microphone sensitivity'(3건)."),
    ]
    cw = (R - M - 24) // 3
    for i, (k, v, note) in enumerate(cols):
        x0 = M + i * (cw + 12)
        d.rounded_rectangle([x0, y, x0 + cw, y + 176], radius=14, fill=(247, 244, 238), outline=LINE, width=2)
        text(d, (x0 + 18, y + 16), k, 18, SUB, x0 + cw - 12, bold=True)
        text(d, (x0 + 18, y + 44), v, 22, INK, x0 + cw - 12, bold=True)
        for j, ln in enumerate(wrap(d, note, 15, cw - 36)):
            text(d, (x0 + 18, y + 82 + j * 22), ln, 15, (96, 94, 90), x0 + cw - 12)

    brand(d, H, "SpotPear 공식 위키 · 알리 상품평")
    out = os.path.join(IMG, "spotpear-limits.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 썸네일
def thumb_card(photo):
    w, h = 1600, 900
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-h, w, 22):
        d.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 10), width=1)
    d.rectangle([w - 360, 0, w, 10], fill=ACCENT)

    text(d, (72, 74), "알리 · SpotPear 딥시크 AI 로봇볼 · ESP32-S3", 25, (240, 140, 100), bold=True)
    text(d, (70, 132), "3만 3,200원", 80, PAPER, 1010, bold=True)
    text(d, (70, 232), "딥시크 AI 로봇,", 66, PAPER, 1010, bold=True)
    text(d, (70, 318), "말 걸면 대답한다", 66, PAPER, 1010, bold=True)
    text(d, (72, 412), "터치·배터리 구성 · 1.28형 원형 LCD · 무료배송", 25, SUB, 1000)

    lines = [
        ("배터리·터치 33,200원", "기본 28,000원은 배터리·터치 없음"),
        ("광고 19,950원은 품절", "실제 최저는 27,100원 · 같은 기기 34,800원도"),
        ("후기 4.8 · 4.6", "'설정이 쉽다' 반복 · 판매처 97.4%"),
    ]
    cy = 484
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 27, PAPER, 1010, bold=True)
        text(d, (112, cy + 33), note, 21, (168, 166, 160), 1010)
        cy += 84

    card = (1100, 150, 1536, 640)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((380, 420), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-spotpear-robot.png")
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

    text(d, (64, 58), "알리 · SpotPear 딥시크 AI 로봇볼 (ESP32-S3)", 21, (240, 140, 100), bold=True)
    text(d, (62, 104), "3만 3,200원", 50, PAPER, 760, bold=True)
    text(d, (62, 166), "딥시크 AI 로봇,", 44, PAPER, 760, bold=True)
    text(d, (62, 224), "말 걸면 대답한다", 44, PAPER, 780, bold=True)
    text(d, (64, 306), "터치·배터리 구성 · 1.28형 LCD · 후기 4.8/4.6", 20, SUB, 720)

    card = (876, 92, 1140, 356)
    d.rounded_rectangle(card, radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((232, 232), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    chips = ["광고가 품절", "실사용 3만 3,200", "한국어 한계 정리"]
    cx = 64
    for c in chips:
        wd = tw(d, c, 21)
        d.rounded_rectangle([cx, 384, cx + wd + 44, 432], radius=24, outline=(255, 255, 255, 55), width=2)
        d.text((cx + 22, 396), c, font=f(21), fill=(228, 224, 216))
        cx += wd + 60

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-spotpear-robot.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    pic = product_photo()
    figure_options()
    figure_how()
    figure_limits()
    thumb_card(pic)
    og_card(pic)
