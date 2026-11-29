#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LG 그램 AI 16(16ZB90S-GA5PK) 글의 도해 2장 + 썸네일 + OG 카드 + 대표 사진.

도해는 모바일에서도 읽히도록 캔버스를 좁게(840px) 잡고 글자를 크게 쓴다.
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
ACCENT = (196, 40, 62)
SUB = (116, 118, 124)
LINE = (204, 198, 186)
CARD = (255, 255, 255)
WARN = (146, 56, 28)
WARN_BG = (247, 233, 226)
BLUE = (40, 72, 112)
BLUE_BG = (232, 237, 244)
GREEN = (32, 92, 70)
GREEN_BG = (231, 240, 235)

W = 840
M = 56
R = W - M

HAVE_BOLD = os.path.exists(BOLD)
_fc = {}


def f(sz, bold=False):
    key = (sz, bold and HAVE_BOLD)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(BOLD if (bold and HAVE_BOLD) else REG, sz)
    return _fc[key]


def tw(d, s, sz, bold=False):
    b = d.textbbox((0, 0), s, font=f(sz, bold))
    return b[2] - b[0]


def text(d, xy, s, sz, fill, limit=None, bold=False, tag=""):
    w = tw(d, s, sz, bold)
    if limit is not None and xy[0] + w > limit:
        print(f"  ! OVERFLOW {tag or s[:18]!r}: {xy[0] + w:.0f} > {limit}")
    kw = {}
    if bold and not HAVE_BOLD:
        kw = {"stroke_width": max(1, sz // 26), "stroke_fill": fill}
    d.text(xy, s, font=f(sz, bold), fill=fill, **kw)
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


def para(d, xy, s, sz, fill, maxw, lead=1.42, bold=False, tag=""):
    x, y = xy
    for line in wrap(d, s, sz, maxw, bold):
        text(d, (x, y), line, sz, fill, x + maxw, bold, tag)
        y += int(sz * lead)
    return y


def para_h(d, s, sz, maxw, lead=1.42, bold=False):
    return len(wrap(d, s, sz, maxw, bold)) * int(sz * lead)


def texture(d, w, h, alpha=7):
    for x in range(-h, w, 26):
        d.line([(x, h), (x + h, 0)], fill=(21, 23, 27, alpha), width=1)


def brand(d, h, note):
    d.line([(M, h - 62), (M + 44, h - 62)], fill=ACCENT, width=4)
    wm = text(d, (M + 54, h - 78), "PickEarly", 26, INK, bold=True)
    text(d, (M + 54 + wm + 14, h - 74), "얼리어답터 연구소", 20, SUB)
    d.text((R, h - 74), note, font=f(18), fill=SUB, anchor="ra")


# ---------------------------------------------------------------- 도해 1
def figure_balance():
    H = 1600
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 48), "LG 그램 AI 16 · 16ZB90S-GA5PK", 24, ACCENT, R, bold=True)
    text(d, (M - 2, 84), "16형 1.2kg의 값 —", 44, INK, R + 30, bold=True)
    text(d, (M - 2, 136), "받는 것과 내주는 것", 44, INK, R + 30, bold=True)
    text(d, (M, 200), "같은 크기로 놓고 보십시오. 이 표에서 걸리는 칸이 있으면 사지 않는 편이 낫습니다", 21, SUB, R,
         tag="lead")

    # ---- 받는 것
    y = 244
    d.rounded_rectangle([M, y, R, y + 386], radius=14, fill=GREEN_BG)
    d.rounded_rectangle([M, y, M + 8, y + 386], radius=4, fill=GREEN)
    text(d, (M + 30, y + 20), "받는 것", 30, GREEN, R - 28, bold=True)
    d.text((R - 26, y + 32), "2026년 기준으로도 상위", font=f(18), fill=GREEN, anchor="ra")
    rows_have = [
        ("16형 WQXGA 안티글레어", "2560×1600 · IPS · 350nit · 16:10"),
        ("본체 1,199g", "어댑터 제외 무게 · 두께 15.7~16.8mm"),
        ("77Wh 배터리", "65W USB-C PD · 30분에 35.2%(잔량 2%, 전원 끈 상태)"),
        ("포트 구성", "썬더볼트4×2 · USB-A×2 · HDMI · 마이크로SD · 헤드폰"),
        ("97키 백라이트 · 얼굴인식", "3열 숫자 키패드 · FHD IR 웹캠 · Wi-Fi 6E"),
    ]
    ry = y + 68
    for head, note in rows_have:
        text(d, (M + 30, ry), head, 22, INK, R - 26, bold=True, tag=head)
        text(d, (M + 30, ry + 28), note, 18, (74, 78, 74), R - 26, tag=head + "n")
        ry += 62

    # ---- 내주는 것
    y += 404
    d.rounded_rectangle([M, y, R, y + 386], radius=14, fill=WARN_BG)
    d.rounded_rectangle([M, y, M + 8, y + 386], radius=4, fill=ACCENT)
    text(d, (M + 30, y + 20), "내주는 것", 30, ACCENT, R - 28, bold=True)
    d.text((R - 26, y + 32), "나중에 되돌릴 수 없는 것부터", font=f(18), fill=WARN, anchor="ra")
    rows_give = [
        ("램 16GB 온보드", "LPDDR5x · 슬롯 없음 → 8년 뒤에도 16GB입니다"),
        ("인텔 내장그래픽", "Arc 아님 · 3D 렌더링·고사양 게임은 무리"),
        ("NPU 11 TOPS", "코파일럿+ 기준 40 TOPS에 못 미칩니다(다음 항목 참고)"),
        ("SSD 512GB", "PCIe 4.0 슬롯 1개 남음 · 1TB·2TB는 유상 옵션"),
        ("스피커 5W×2", "Dolby Atmos지만 저음은 얇은 편"),
    ]
    ry = y + 68
    for head, note in rows_give:
        text(d, (M + 30, ry), head, 22, INK, R - 26, bold=True, tag=head)
        text(d, (M + 30, ry + 28), note, 18, (96, 72, 62), R - 26, tag=head + "n")
        ry += 62

    # ---- CPU 각주 (문장 높이를 재서 카드 크기를 잡는다)
    y += 404
    t1 = "CPU는 인텔 코어 Ultra 5 115U — 메테오레이크 세대, 8코어(2P+4E+2LE) 10스레드, 터보 4.2GHz입니다."
    t2 = ("쿠팡 상품명의 ‘2026’은 판매 연도 표기로 보입니다. 다나와는 이 모델을 ‘2024 그램16’으로 등록했고, "
          "LG전자 제품 페이지(16ZB90S-GA5WK)도 같은 115U로 적습니다.")
    t3 = "화면·무게·배터리는 최신, 두뇌는 2년 전 — 이것이 180만 원의 정체입니다"
    inner = R - M - 52
    h1 = para_h(d, t1, 20, inner, 1.36)
    h2 = para_h(d, t2, 20, inner, 1.36)
    card_h = 60 + h1 + 6 + h2 + 14 + 30 + 22
    d.rounded_rectangle([M, y, R, y + card_h], radius=14, fill=CARD, outline=LINE, width=2)
    text(d, (M + 26, y + 20), "프로세서는 ‘2026년산’이 아닙니다", 25, INK, R - 26, bold=True)
    yy = para(d, (M + 26, y + 60), t1, 20, (72, 74, 80), inner, 1.36, tag="cpu1")
    yy = para(d, (M + 26, yy + 6), t2, 20, (72, 74, 80), inner, 1.36, tag="cpu2")
    text(d, (M + 26, yy + 14), t3, 19, WARN, R - 26, bold=True, tag="cpu3")
    H = y + card_h + 96
    img = img.crop((0, 0, W, H))
    d = ImageDraw.Draw(img, "RGBA")

    brand(d, H, "LG전자 · 다나와 · 에누리 · 쿠팡(2026-11-29)")
    out = os.path.join(IMG, "lg-gram-ai-16-balance.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 도해 2
def figure_checklist():
    H = 1648
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    texture(d, W, H)

    text(d, (M, 48), "LG 그램 AI 16 · 사기 전 확인", 24, ACCENT, R, bold=True)
    text(d, (M - 2, 84), "값을 내기 전에", 44, INK, R + 30, bold=True)
    text(d, (M - 2, 136), "다섯 가지만 보십시오", 44, INK, R + 30, bold=True)
    text(d, (M, 200), "이 다섯 개에서 갈리면, 이 노트북은 맞지 않습니다", 21, SUB, R, tag="lead2")

    items = [
        ("01", "쿠폰 650,000원이 붙었는지", "결제 화면이 1,800,000원이어야 합니다. 2,450,000원이 보이면 ‘쿠폰받기’를 아직 누르지 않은 것입니다.", ACCENT, WARN_BG),
        ("02", "램 16GB로 끝나는지", "LPDDR5x 온보드라 증설이 안 됩니다. 영상 편집·가상머신·대형 모델 구동이 업무라면 이 모델이 아닙니다.", BLUE, BLUE_BG),
        ("03", "512GB로 충분한지", "SSD 슬롯이 1개 남아 있습니다. 1TB·2TB 옵션의 값 차이와 직접 교체 비용을 견주십시오.", GREEN, GREEN_BG),
        ("04", "Free DOS(−80,000원)를 고를지", "윈도우를 직접 설치할 사람에게만 이득입니다. 오피스는 30일 체험판뿐입니다.", INK, (238, 236, 232)),
        ("05", "‘AI’가 코파일럿+인지", "아닙니다. NPU 11 TOPS로는 리콜·코크리에이터가 안 됩니다. 되는 것과 안 되는 것은 본문 3장에 적었습니다.", WARN, WARN_BG),
    ]
    y = 246
    for num, head, body, col, bg in items:
        d.rounded_rectangle([M, y, R, y + 164], radius=12, fill=bg)
        d.text((M + 26, y + 26), num, font=f(30, True), fill=col)
        text(d, (M + 88, y + 26), head, 26, INK, R - 26, bold=True, tag=head)
        para(d, (M + 88, y + 72), body, 20, (72, 74, 80), R - M - 114, 1.36, tag=head + "b")
        y += 178

    # 가격 카드
    py = y + 10
    d.rounded_rectangle([M, py, R, py + 392], radius=12, fill=CARD, outline=LINE, width=2)
    text(d, (M + 26, py + 20), "가격과 조건, 이 넷만 확인하십시오", 25, INK, R - 26, bold=True)
    rows = [
        ("쿠팡 표시가", "1,800,000원", "정가 2,450,000원 · 26% · 쿠폰 650,000원 적용"),
        ("캐시적립", "38,400원", "최대 48,400원 표기"),
        ("배송", "12/1(화) 도착", "로켓배송 · 무료배송 · 와우 무료반품"),
        ("옵션", "−80,000 / +699,000", "Free DOS / 2TB·16GB"),
    ]
    ry = py + 66
    for k, v, note in rows:
        text(d, (M + 26, ry), k, 19, SUB, M + 250)
        d.text((R - 26, ry - 6), v, font=f(25, True),
               fill=ACCENT if v == "1,800,000원" else (58, 60, 66), anchor="ra")
        text(d, (M + 26, ry + 30), note, 18, SUB, R - 26, tag=k + " note")
        ry += 66
    text(d, (M + 26, py + 352), "2026년 11월 29일 오후 쿠팡 상품 페이지 기준입니다. 쿠폰·판매자에 따라 달라집니다.", 16, SUB, R - 26,
         tag="pnote")

    brand(d, H, "쿠팡 · LG전자 · Microsoft(2026-11-29)")
    out = os.path.join(IMG, "lg-gram-ai-16-checklist.png")
    img.save(out, optimize=True)
    print(out, img.size)


# ---------------------------------------------------------------- 대표 사진
def product_photo():
    src = os.path.join(ROOT, "..", "downloads", "cand-cp-3.jpg")
    im = Image.open(src).convert("RGB")
    out = os.path.join(IMG, "lg-gram-ai-16-16zb90s.jpg")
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

    text(d, (72, 78), "NOTEBOOK · 16형 · 1.2kg · 1,800,000원", 26, ACCENT, bold=True)
    text(d, (70, 150), "16형 1.2kg은 진짜,", 88, PAPER, bold=True)
    text(d, (70, 258), "‘AI’는 11 TOPS", 88, PAPER, bold=True)
    text(d, (72, 392), "LG전자 2026 그램 AI 16 · 16ZB90S-GA5PK · 후기 186건", 28, SUB, 900)

    # 왼쪽 아래: 세 줄 요약
    lines = [
        ("램 16GB 온보드", "증설 불가 — 이 한 줄이 가장 큰 값"),
        ("NPU 11 TOPS", "코파일럿+(40 TOPS) 아님. 리콜 안 됩니다"),
        ("512GB · 77Wh · 썬더볼트4×2", "확장 슬롯 1개, 배터리·포트는 넉넉"),
    ]
    cy = 462
    for head, note in lines:
        d.rounded_rectangle([72, cy, 96, cy + 24], radius=6, fill=ACCENT)
        text(d, (112, cy - 3), head, 28, PAPER, 960, bold=True)
        text(d, (112, cy + 34), note, 23, (168, 166, 160), 960)
        cy += 90

    # 오른쪽: 제품 사진 카드
    card = (1100, 150, 1536, 700)
    d.rounded_rectangle(card, radius=18, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    pic = photo.copy()
    pic.thumbnail((400, 400), Image.LANCZOS)
    img.paste(pic, (card[0] + (card[2] - card[0] - pic.width) // 2,
                    card[1] + (card[3] - card[1] - pic.height) // 2))

    d.line([(72, h - 108), (128, h - 108)], fill=ACCENT, width=4)
    text(d, (142, h - 128), "PickEarly", 32, PAPER, bold=True)
    text(d, (312, h - 124), "얼리어답터 연구소", 26, SUB)

    out = os.path.join(IMG, "thumb-lg-gram-ai-16.png")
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

    text(d, (64, 58), "쿠팡 · 노트북", 22, ACCENT, bold=True)
    text(d, (62, 104), "16형 1.2kg은 진짜,", 58, PAPER, 780, bold=True)
    text(d, (62, 176), "‘AI’는 11 TOPS", 58, PAPER, 780, bold=True)
    text(d, (64, 268), "LG 그램 AI 16 · 16ZB90S-GA5PK · 1,800,000원 · 후기 186건", 21, SUB, 800)

    chips = ["램 16GB 온보드", "코파일럿+ 아님", "썬더볼트4×2 · 77Wh"]
    cy = 288
    for c in chips:
        wd = tw(d, c, 22)
        d.rounded_rectangle([64, cy, 64 + wd + 44, cy + 48], radius=24, outline=(255, 255, 255, 55), width=2)
        d.text((64 + 22, cy + 12), c, font=f(22), fill=(228, 224, 216))
        cy += 58

    pic = photo.copy()
    pic.thumbnail((330, 330), Image.LANCZOS)
    d.rounded_rectangle([w - 400, 120, w - 40, 500], radius=16, fill=(255, 255, 255), outline=(58, 60, 66), width=2)
    img.paste(pic, (w - 400 + (360 - pic.width) // 2, 120 + (380 - pic.height) // 2))

    d.line([(64, h - 128), (116, h - 128)], fill=ACCENT, width=4)
    text(d, (130, h - 146), "PickEarly", 30, PAPER, bold=True)
    text(d, (282, h - 142), "얼리어답터 연구소", 24, SUB)
    d.text((w - 64, h - 140), "pickearly.com", font=f(22), fill=SUB, anchor="ra")

    out = os.path.join(OG, "og-lg-gram-ai-16.png")
    img.save(out, optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(OG, exist_ok=True)
    photo = product_photo()
    figure_balance()
    figure_checklist()
    thumb_card(photo)
    og_card(photo)
