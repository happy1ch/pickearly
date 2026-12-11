#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PickEarly · 픽얼리 — 얼리어답터 연구소  (static site builder)

원고(content/*.md)를 읽어 docs/ 아래에 정적 사이트를 만든다.
  python3 build.py            # 사이트 빌드
  python3 build.py --domain https://pickearly.com   # 커스텀 도메인 기준으로 빌드

원고 파일 하나가 곧 글 하나다. 파일 맨 위 YAML 프런트매터(slug·cat·title·date …)와
본문(Markdown)으로 이루어지며, build.py 는 content/*.md 를 전부 스캔해
발행일 내림차순으로 사이트를 만든다. 목록을 코드에 적어 두지 않는다.
"""

import argparse
import datetime as dt
import html
import json
import math
import os
from urllib.parse import quote
import re
import shutil
import sys

import frontmatter

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
THEME = os.path.join(ROOT, "theme")
OUT = os.path.join(ROOT, "docs")

# --------------------------------------------------------------------------
# 사이트 설정
# --------------------------------------------------------------------------
SITE = {
    "url": "https://pickearly.com",
    "name": "PickEarly",
    "name_ko": "픽얼리",
    "sub": "얼리어답터 연구소",
    "desc": "쿠팡·알리에서 진짜 쓸 만한 것만 골라, 사기 전에 알아야 할 것부터 정리하는 얼리어답터 리뷰 연구소.",
    "author": "픽얼리 편집부",
    "lang": "ko",
    "email": "",
    # 네이버 서치어드바이저 소유확인 태그(content 값만). 비어 있으면 태그를 넣지 않는다.
    "naver_verify": "62c134f9f35274486d6aafe568e36546e251930f",
}

CATS = {
    "coupang": {"label": "AI 스마트 가전", "vendor": "쿠팡", "class": "cat-coupang"},
    "ali": {"label": "AI 아이디어 기기", "vendor": "알리", "class": "cat-ali"},
    # 제휴 링크 없는 순수 정보성 가이드(2026-12-11). quick_* 값이 없으면 제품 카드와
    # 구매 버튼이 그려지지 않고, 고지 문구는 프런트매터 notice 로 대신한다.
    "guide": {"label": "구매 가이드", "vendor": "픽얼리", "class": "cat-guide"},
}

# Google AdSense (iloveyou0191@gmail.com 계정, 2026-11-30 사이트 추가)
ADSENSE = {
    "client": "ca-pub-6511220223492127",
    "pub": "pub-6511220223492127",
    # 애드센스 대시보드가 준 문자열 그대로. docs/ads.txt 로 기록된다.
    "ads_txt": "google.com, pub-6511220223492127, DIRECT, f08c47fec0942fa0",
}
ADSENSE_SCRIPT = (
    '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
    '?client=' + ADSENSE["client"] + '" crossorigin="anonymous"></script>'
)
CONTACT_EMAIL = "iloveyou0191@gmail.com"

# 방문 분석 (2026-11-30) — Google Analytics 4 + Microsoft Clarity
# GA4: 속성 '픽얼리 pickearly.com - GA4' (아이오니오스 계정 178890382) · 스트림 16442658971
GA4_ID = "G-CYHNJCFCG5"
# Clarity: 프로젝트 '픽얼리 PickEarly' (https://pickearly.com)
CLARITY_ID = "zlhow5e2j4"

# 정적 자산 버전 — CSS·JS 를 고치면 이 값을 올린다. 주소에 ?v= 로 붙어
# 오래 캐시된 옛 스타일이 새 화면을 덮지 않게 한다(Cloudflare 캐시 4시간).
ASSET_VER = "20261211"

# IndexNow (2026-11-30) — Bing·네이버에 새 글 주소를 즉시 알리는 색인 통지.
# key 는 32자리 hex. 빌드가 사이트 루트 docs/<key>.txt 를 자동으로 다시 만들므로
# 이 값 하나가 유일한 관리 지점이다(키를 바꾸면 파일 이름도 함께 바뀐다).
# 제출은 scripts/indexnow.py 가 한다:  python3 scripts/indexnow.py
INDEXNOW = {
    "key": "445fb28ba1d30089cc618ee56c565be2",
    # 엔드포인트 두 곳 — api.indexnow.org(Bing 등 공용)와 네이버 서치어드바이저.
    "endpoints": [
        "https://api.indexnow.org/indexnow",
        "https://searchadvisor.naver.com/indexnow",
    ],
}

GA4_SCRIPT = (
    f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>\n'
    "<script>\n"
    "window.dataLayer = window.dataLayer || [];\n"
    "function gtag(){dataLayer.push(arguments);}\n"
    "gtag('js', new Date());\n"
    f"gtag('config', '{GA4_ID}');\n"
    "</script>"
)

# Clarity 공식 스니펫 그대로 (프로젝트 ID만 변수로 둔다)
CLARITY_SCRIPT = (
    '<script type="text/javascript">\n'
    "(function(c,l,a,r,i,t,y){\n"
    "    c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};\n"
    '    t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;\n'
    "    y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);\n"
    f'}})(window, document, "clarity", "script", "{CLARITY_ID}");\n'
    "</script>"
)

ANALYTICS_SCRIPT = GA4_SCRIPT + "\n" + CLARITY_SCRIPT

PUBLISHED = []   # build 시 채워진다 (load_content 참고)

# --------------------------------------------------------------------------
# 원고 읽기 (content/*.md 의 YAML 프런트매터)
# --------------------------------------------------------------------------
# 프런트매터에 쓸 수 있는 키 — 이 순서대로 파일에 기록한다.
FM_ORDER = [
    "slug", "cat", "title", "short_title", "excerpt", "date", "updated",
    "thumb", "thumb_alt", "og", "tags", "disclosure", "notice", "notice_label",
    "quick_name", "quick_price", "quick_meta", "quick_url", "quick_cta",
    "quick_note", "takeaways", "takeaways_title",
    "collapse_notes", "featured", "order", "draft", "spec", "links",
]
REQUIRED = ("slug", "cat", "title", "excerpt", "date")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def load_content(verbose=True):
    """content/*.md 를 전부 읽어 발행 글 목록을 만든다.

    - 날짜 내림차순, 같은 날짜면 `order` 내림차순(둘 다 없으면 파일명 순).
    - 프런트매터가 없거나 필수 항목이 빠진 파일은 건너뛰고 경고를 남긴다.
    - `draft: true` 인 글은 사이트에 넣지 않는다(초안 보관용).
    """
    published, drafts, problems = [], [], []
    names = sorted(n for n in os.listdir(CONTENT) if n.endswith(".md"))
    for name in names:
        path = os.path.join(CONTENT, name)
        with open(path, encoding="utf-8") as fh:
            raw = fh.read()
        meta, _body = frontmatter.split(raw)
        if not meta:
            problems.append(f"{name}: 파일 맨 위에 YAML 프런트매터(---)가 없습니다")
            continue
        a = {k: meta[k] for k in meta if k not in ("file",)}
        missing = [k for k in REQUIRED if not a.get(k)]
        if missing:
            problems.append(f"{name}: 필수 항목이 없습니다 — {', '.join(missing)}")
            continue
        if a["cat"] not in CATS:
            problems.append(f"{name}: cat 은 {' / '.join(CATS)} 중 하나여야 합니다 (지금: {a['cat']})")
            continue
        if not SLUG_RE.match(str(a["slug"])):
            problems.append(f"{name}: slug 는 영소문자·숫자·하이픈만 쓸 수 있습니다 (지금: {a['slug']})")
            continue
        a["file"] = name
        a["updated"] = a.get("updated") or a["date"]
        a["date"] = str(a["date"])
        a["updated"] = str(a["updated"])
        a.setdefault("short_title", a["title"])
        a.setdefault("thumb", "")
        a.setdefault("thumb_alt", a["title"])
        a.setdefault("og", "assets/og/og-home.png")
        a.setdefault("tags", [])
        # 글 상단 제품 소개 카드(빌드가 그림). 네 값이 다 있어야 그린다.
        for k in ("quick_name", "quick_price", "quick_meta", "quick_url", "quick_cta", "quick_note"):
            a.setdefault(k, "")
        if not isinstance(a["quick_url"], str):
            a["quick_url"] = str(a["quick_url"] or "")
        a.setdefault("takeaways", [])
        a.setdefault("takeaways_title", "")
        a.setdefault("collapse_notes", [])
        a.setdefault("disclosure", "")
        a.setdefault("notice", "")
        a.setdefault("notice_label", "")
        a.setdefault("featured", False)
        if not isinstance(a["tags"], list):
            a["tags"] = [t.strip() for t in str(a["tags"]).split(",") if t.strip()]
        if not isinstance(a["takeaways"], list):
            a["takeaways"] = [a["takeaways"]]
        if not isinstance(a["collapse_notes"], list):
            a["collapse_notes"] = [a["collapse_notes"]]
        a["_slug_list"] = a["slug"]
        (drafts if a.get("draft") else published).append(a)

    # 안정 정렬: 파일명 → (날짜, order) 내림차순
    published.sort(key=lambda x: x["file"])
    published.sort(
        key=lambda x: (x["date"], float(x.get("order") or 0)), reverse=True
    )
    if verbose:
        for p in problems:
            print(f"  ! {p}", file=sys.stderr)
        for a in published:
            if a["cat"] != "guide" and not (
                str(a.get("quick_name") or "").strip() and str(a.get("quick_url") or "").strip()
            ):
                print(
                    f"  · 상단 제품 카드 없음: {a['file']} "
                    "(프런트매터에 quick_name · quick_url 을 적으면 상단에 그립니다)",
                    file=sys.stderr,
                )
        if drafts:
            print(f"  · 초안 {len(drafts)}편은 사이트에서 제외: " + ", ".join(d["file"] for d in drafts))
    return published, drafts, problems


SITE_NAV = [
    ("index.html", "홈"),
    ("articles.html", "전체 기사"),
    ("about.html", "연구소 소개"),
]

BRAND_MARK = """<svg class="brand-mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">
<path d="M3 23h26" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>
<path d="M16 24.2V15" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>
<path d="M7.6 17.6A9.6 9.6 0 0 1 24.4 17.6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="16" cy="9.4" r="2.5" fill="currentColor"/>
</svg>"""


# --------------------------------------------------------------------------
# Markdown → HTML (이 사이트 원고에 필요한 만큼만)
# --------------------------------------------------------------------------
IMG_MAP = {
    "images/2026-11-25-aliali-ai-recorder/boya-notra-neo-official.jpg": "boya-notra-neo.jpg",
    "images/2026-11-25-aliali-ai-recorder/newyes-ailog-ar0101-rgb.jpg": "newyes-ailog.jpg",
}


def img_src(src: str, depth: int = 1) -> str:
    """원고의 이미지 경로를 배포 경로로 바꾼다."""
    name = IMG_MAP.get(src, os.path.basename(src))
    return ("../" * depth) + "assets/images/" + name


def esc(t: str) -> str:
    return html.escape(t, quote=False)


def inline(text: str, depth: int = 1) -> str:
    t = esc(text)

    codes = []

    def stash(m):
        codes.append(m.group(1))
        return f"\x00C{len(codes) - 1}\x00"

    t = re.sub(r"`([^`]+)`", stash, t)

    # images
    def img(m):
        alt, src = m.group(1), m.group(2)
        return f'<img src="{img_src(src, depth)}" alt="{alt}" loading="lazy">'

    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, t)

    # links
    def link(m):
        label, href = m.group(1), m.group(2)
        if href.startswith("http"):
            return (
                f'<a href="{href}" target="_blank" rel="noopener sponsored nofollow">{label}</a>'
                if ("coupang.com" in href or "aliexpress.com" in href)
                else f'<a href="{href}" target="_blank" rel="noopener">{label}</a>'
            )
        return f'<a href="{href}">{label}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)

    # 남은 생 URL 링크화 (제휴 단축 링크)[변경] — 속성값 안은 제외
    def bare(m):
        url = m.group(1)
        tail = ""
        while url and url[-1] in ".,;:":
            tail = url[-1] + tail
            url = url[:-1]
        rel = "noopener sponsored nofollow" if ("coupang.com" in url or "aliexpress.com" in url) else "noopener"
        return f'<a href="{url}" target="_blank" rel="{rel}">{url}</a>' + tail

    t = re.sub(r'(?<!["\'=<>])(https?://[^\s<>"\')\]|]+)', bare, t)

    t = re.sub(r"~~(.+?)~~", r"<del>\1</del>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w])__(.+?)__(?![\w])", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\*\w])\*([^\*\n]+?)\*(?![\*\w])", r"<em>\1</em>", t)

    def unstash(m):
        return f"<code>{codes[int(m.group(1))]}</code>"

    t = re.sub(r"\x00C(\d+)\x00", unstash, t)
    return t


def slug_id(i: int) -> str:
    return f"sec-{i}"


def parse_table(lines, i):
    header = [c.strip() for c in lines[i].strip().strip("|").split("|")]
    i += 2  # skip separator
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
        i += 1
    out = ['<div class="table-wrap"><table>', "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in header]
    out.append("</tr></thead><tbody>")
    for r in rows:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out), i


def parse_list(lines, i):
    ordered = bool(re.match(r"^\s*\d+\.\s", lines[i]))
    items = []
    while i < len(lines):
        line = lines[i]
        if ordered and re.match(r"^\s*\d+\.\s", line):
            items.append(re.sub(r"^\s*\d+\.\s+", "", line))
        elif not ordered and re.match(r"^\s*[-*]\s+", line):
            items.append(re.sub(r"^\s*[-*]\s+", "", line))
        elif line.strip() == "":
            # 허용: 항목 사이 빈 줄 1개
            if i + 1 < len(lines) and re.match(r"^\s*(\d+\.|[-*])\s+", lines[i + 1]):
                i += 1
                continue
            break
        else:
            break
        i += 1
    tag = "ol" if ordered else "ul"
    is_link_list = not ordered and sum(
        1 for s in items if "coupang.com" in s or "aliexpress.com" in s
    ) >= 2
    if is_link_list:
        lis = []
        for s in items:
            m = re.match(r"^(.*?)\s*[—–-]\s*(https?://\S+)$", s)
            if not m:
                lis.append(f"<li>{inline(s)}</li>")
                continue
            label, url = m.group(1).strip(), m.group(2).strip()
            lis.append(
                '<li><div class="ll-main"><span class="ll-label">'
                + inline(label)
                + '</span><a class="ll-btn" href="'
                + url
                + '" target="_blank" rel="noopener sponsored nofollow">구매하기 <span aria-hidden="true">↗</span></a></div>'
                + f'<div class="ll-url">{url}</div></li>'
            )
        return '<ul class="link-list">\n' + "\n".join(lis) + "\n</ul>", i
    body = "\n".join(f"<li>{inline(s)}</li>" for s in items)
    return f"<{tag}>{body}</{tag}>", i


def parse_quote(lines, i, collapse_keys):
    buf = []
    while i < len(lines) and lines[i].lstrip().startswith(">"):
        buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
        i += 1
    # 내부 블록 처리 (문단 / 목록)
    inner = []
    j = 0
    while j < len(buf):
        if re.match(r"^\s*[-*]\s+", buf[j]):
            html_part, j = parse_list(buf, j)
            inner.append(html_part)
        elif buf[j].strip() == "":
            j += 1
        else:
            para = []
            while j < len(buf) and buf[j].strip() != "" and not re.match(r"^\s*[-*]\s+", buf[j]):
                para.append(buf[j])
                j += 1
            inner.append("<p>" + inline(" ".join(p.strip() for p in para)) + "</p>")
    body = "\n".join(inner)
    text = " ".join(b for b in buf if b.strip())
    for key in collapse_keys:
        if text.startswith(key) or key in text[:40]:
            # summary: «링크 검증 메모(2026-11-25 12:19 확인)» 형태로 다듬는다
            head = text.split("\n")[0]
            m = re.match(r"^(.*?)\((.*?)\)\s*:?\s*", head)
            if m:
                summary = f"{m.group(1).strip()} ({m.group(2)})"
            else:
                summary = head.split(":")[0].strip() or key
            body_inner = body
            first_p = body_inner.find("</p>")
            if first_p != -1 and body_inner.startswith("<p>") and key in body_inner[:first_p]:
                body_inner = body_inner[first_p + 4 :].lstrip()
            return (
                '<details class="note-details"><summary>'
                + inline(summary)
                + '<span class="nd-caret" aria-hidden="true">▾</span></summary>\n<div class="note-details-body">'
                + body_inner
                + "</div></details>",
                i,
            )
    return f"<blockquote>\n{body}\n</blockquote>", i


def md_to_html(md: str, collapse_keys=None, cat=None, primary_url=""):
    collapse_keys = collapse_keys or []
    # 구매 버튼 색은 플랫폼을 따른다(쿠팡=코발트, 알리=코랄 레드).
    plat = "coupang" if cat == "coupang" else ("ali" if cat == "ali" else "")
    primary_url = (primary_url or "").strip()
    lines = md.replace("\r\n", "\n").split("\n")

    # 발행 메모 블록 제거 (원고에만 있는 내부 메모)
    cut = [n for n, l in enumerate(lines) if "발행 전 확인용 메모" in l or "[발행 메모]" in l]
    if cut:
        start = cut[0]
        # 메모를 감싼 주석 시작 지점까지 되돌린다
        while start > 0 and "<!--" not in lines[start]:
            start -= 1
        lines = lines[:start]

    # 대표 상품 버튼은 글 맨 끝(결론부)의 링크 하나만 크게 그린다.
    primary_line = None
    if primary_url:
        for _n, _l in enumerate(lines):
            _s = _l.strip()
            if _s.startswith("👉"):
                _m = re.search(r"\[([^\]]+)\]\(([^)\s]+)\)", _s)
                if _m and _m.group(2).strip() == primary_url:
                    primary_line = _n

    out = []
    toc = []
    i = 0
    h2n = 0
    title_h1 = None
    tags = []
    first_block = True

    while i < len(lines):
        line = lines[i]
        s = line.strip()

        if s == "":
            i += 1
            continue

        # 태그 블록
        if s.startswith("#") and ("#" in s[1:]):
            hashtags = re.findall(r"#([0-9A-Za-z가-힣_]+)", s)
            if hashtags and len(s) > 3:
                tags.extend(hashtags)
                i += 1
                continue

        if re.match(r"^#\s+", s):
            title_h1 = re.sub(r"^#\s+", "", s)
            i += 1
            continue

        m = re.match(r"^##\s+(.*)$", s)
        if m:
            h2n += 1
            sid = slug_id(h2n)
            heading = m.group(1)
            out.append(f'<h2 id="{sid}">{inline(heading)}</h2>')
            toc.append((sid, re.sub(r"<[^>]+>", "", inline(heading))))
            i += 1
            continue

        if re.match(r"^###\s+", s):
            h3txt = re.sub(r"^###\s+", "", s).strip()
            if h3txt in ("태그", "Tags", "tag"):
                break  # 태그 블록부터는 본문이 아니다
            out.append("<h3>" + inline(h3txt) + "</h3>")
            i += 1
            continue

        if re.match(r"^####\s+", s):
            out.append("<h4>" + inline(re.sub(r"^####\s+", "", s)) + "</h4>")
            i += 1
            continue

        if re.match(r"^-{3,}$", s) or re.match(r"^\*{3,}$", s):
            out.append("<hr>")
            i += 1
            continue

        if s.startswith(">"):
            part, i = parse_quote(lines, i, collapse_keys)
            # 본문 첫머리의 제휴 고지는 상단 고지 박스로 대신한다
            if first_block and "수수료를 제공받습니다" in part:
                first_block = False
                continue
            out.append(part)
            first_block = False
            continue

        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|?$", lines[i + 1].strip()):
            part, i = parse_table(lines, i)
            out.append(part)
            continue

        if re.match(r"^[-*]\s+", s) or re.match(r"^\d+\.\s+", s):
            part, i = parse_list(lines, i)
            out.append(part)
            continue

        if s.startswith("!["):
            mm = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", s)
            if mm:
                alt, src = mm.group(1), mm.group(2)
                out.append(
                    f'<figure><img src="{img_src(src)}" alt="{esc(alt)}" loading="lazy">'
                    + (f"<figcaption>{inline(alt)}</figcaption>" if alt else "")
                    + "</figure>"
                )
                i += 1
                continue

        # 👉 CTA 줄 — 이 글의 대표 상품은 큰 버튼, 다른 대안 링크는 작은 버튼
        if s.startswith("👉"):
            mm = re.search(r"\[([^\]]+)\]\(([^)\s]+)\)", s)
            if mm:
                label, href = mm.group(1), mm.group(2)
                is_primary = primary_line is not None and i == primary_line
                if is_primary:
                    cls = "cta cta-buy" + (f" cta--{plat}" if plat else "")
                    out.append(
                        '<p class="cta-line"><a class="' + cls + '" href="'
                        + href
                        + '" target="_blank" rel="noopener sponsored nofollow">'
                        + inline(label)
                        + ' <span class="cta-arrow">→</span></a>'
                        + '<span class="cta-note">제휴 링크 · 구매 가격은 동일합니다</span></p>'
                    )
                else:
                    cls = "cta cta-alt" + (f" cta--{plat}" if plat else "")
                    out.append(
                        '<p class="cta-line"><a class="' + cls + '" href="'
                        + href
                        + '" target="_blank" rel="noopener sponsored nofollow">'
                        + inline(label)
                        + ' <span class="cta-arrow">→</span></a></p>'
                    )
                i += 1
                continue

        # 문단
        para = [s]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if nxt == "":
                break
            if re.match(r"^(#{1,4}\s|>|\||-{3,}$|!\[|👉)", nxt) or re.match(r"^[-*]\s+", nxt) or re.match(r"^\d+\.\s+", nxt):
                break
            para.append(nxt)
            i += 1
        joined = " ".join(para)
        if re.fullmatch(r"\*[^*]+\*", joined.strip()):
            out.append('<p class="dateline">' + inline(joined) + "</p>")
        else:
            out.append("<p>" + inline(joined) + "</p>")
        first_block = False

    body = "\n".join(out)

    # 참고 자료 섹션은 작게
    body = body.replace('<h2 id="sec-', '<h2 id="sec-')
    body = re.sub(r'(<h2 id="sec-\d+">)(참고 자료.*?)</h2>', r'\1\2</h2>', body)
    return body, toc, tags, title_h1


def decorate(body: str) -> str:
    """참고 자료 구획은 작은 글씨로, 출처 리스트임을 드러낸다."""
    m = re.search(r'<h2 id="(sec-\d+)">(참고 자료[^<]*)</h2>', body)
    if not m:
        return body
    head, tail = body[: m.start()], body[m.end() :]
    # 마지막 hr은 구분선으로만 남긴다
    tail = tail.strip()
    return (
        head.rstrip()
        + f'\n<h2 class="sources-h" id="{m.group(1)}">{m.group(2)}</h2>\n<div class="sources">\n'
        + tail
        + "\n</div>"
    )


# --------------------------------------------------------------------------
# 공통 레이아웃
# --------------------------------------------------------------------------
def clean_path(path: str) -> str:
    """Cloudflare Pages는 `.html` 주소를 확장자 없는 주소로 308 정규화한다.
    링크·canonical·sitemap도 실제로 서비스되는 주소로 맞춘다."""
    if path == "index.html":
        return ""
    return path[:-5] if path.endswith(".html") else path


def absu(path: str) -> str:
    """사이트 절대 주소(https://pickearly.com/...)."""
    return SITE["url"] + "/" + clean_path(path)


def rel(depth: int, path: str) -> str:
    p = clean_path(path)
    if p == "":
        return ("../" * depth) or "./"
    return ("../" * depth) + p


def head_tags(title, desc, canonical, og_image, depth, extra_json=None, page_type="website"):
    R = lambda p: rel(depth, p)  # noqa: E731
    verify = ""
    if SITE.get("naver_verify"):
        verify = f'<meta name="naver-site-verification" content="{esc(SITE["naver_verify"])}">\n'
    js = ""

    if extra_json:
        js = "\n".join(
            '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>"
            for o in extra_json
        )
    ads = ADSENSE_SCRIPT
    analytics = ANALYTICS_SCRIPT
    og = ""
    if og_image:
        og = (
            f'<meta property="og:image" content="{SITE["url"]}/{og_image}">\n'
            f'<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{esc(SITE["name"])} {esc(SITE["name_ko"])}">\n'
            f'<meta name="twitter:image" content="{SITE["url"]}/{og_image}">\n'
        )
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(SITE['author'])}">
{verify}<link rel="canonical" href="{canonical}">
{ads}
{analytics}
<meta name="theme-color" content="#15171b">
<meta property="og:type" content="{page_type}">
<meta property="og:site_name" content="픽얼리 PickEarly">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
{og}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="icon" href="{R('assets/favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{R('assets/favicon.svg')}">
<link rel="alternate" type="application/rss+xml" title="픽얼리 PickEarly" href="{R('feed.xml')}">
<link rel="stylesheet" href="{R('assets/style.css')}?v={ASSET_VER}">
{js}"""


def header_html(depth, current):
    R = lambda p: rel(depth, p)  # noqa: E731
    nav = []
    for href, label in SITE_NAV:
        cur = ' aria-current="page"' if href == current else ""
        nav.append(f'<a href="{R(href)}"{cur}>{label}</a>')
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{R('index.html')}" aria-label="픽얼리 홈">
      {BRAND_MARK}
      <span class="brand-text">
        <span class="brand-name">Pick<span class="thin">Early</span></span>
        <span class="brand-sub">얼리어답터 연구소</span>
      </span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">
      {''.join(nav)}
    </nav>
    <a class="header-cta" href="{R('index.html')}#lab">연구소 원칙 <span aria-hidden="true">↗</span></a>
  </div>
</header>"""


def footer_html(depth):
    R = lambda p: rel(depth, p)  # noqa: E731
    year = dt.date.today().year
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-inner">
      <div>
        <a class="brand" href="{R('index.html')}">
          {BRAND_MARK}
          <span class="brand-text">
            <span class="brand-name">Pick<span class="thin">Early</span></span>
            <span class="brand-sub">얼리어답터 연구소</span>
          </span>
        </a>
        <p>사기 전에 알아야 할 것부터 정리합니다. 쿠팡·알리에서 직접 확인한 값과 후기만으로 쓰는 리뷰 연구소.</p>
      </div>
      <div class="footer-col">
        <h4>Articles</h4>
        <ul>
          <li><a href="{R('articles.html')}">전체 기사</a></li>
          <li><a href="{R('articles.html')}?c=coupang">AI 스마트 가전</a></li>
          <li><a href="{R('articles.html')}?c=ali">AI 아이디어 기기</a></li>
          <li><a href="{R('articles.html')}?c=guide">구매 가이드</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>About</h4>
        <ul>
          <li><a href="{R('about.html')}">연구소 소개</a></li>
          <li><a href="{R('about.html')}#disclosure">제휴 고지</a></li>
          <li><a href="{R('privacy.html')}">개인정보처리방침</a></li>
          <li><a href="{R('feed.xml')}">RSS 구독</a></li>
        </ul>
      </div>
    </div>
    <div class="disclosure">
      <b>제휴 고지</b> · 픽얼리는 쿠팡 파트너스와 알리익스프레스 어필리에이트 활동의 일환으로, 링크를 통한 구매 시 일정액의 수수료를 제공받습니다. 수수료는 글의 결론에 영향을 주지 않으며, 구매 가격은 동일합니다.<br>
      <b>정보 고지</b> · 본 사이트의 가격·재고·사양은 각 글에 적힌 확인 시점의 값이며, 판매처 사정에 따라 달라질 수 있습니다. 중요한 결정 전에는 판매 페이지의 최종 조건을 확인하세요.<br>
      © {year} PickEarly · 픽얼리 얼리어답터 연구소 · <a href="{R('privacy.html')}">개인정보처리방침</a>
    </div>
  </div>
</footer>
<script src="{R('assets/app.js')}?v={ASSET_VER}" defer></script>"""


def page_shell(title, desc, canonical, og_image, depth, body, current, extra_json=None, page_type="website", cls=""):
    return f"""<!doctype html>
<html lang="ko">
<head>
{head_tags(title, desc, canonical, og_image, depth, extra_json, page_type)}
</head>
<body class="{cls}">
{header_html(depth, current)}
<main>
{body}
</main>
{footer_html(depth)}
</body>
</html>
"""


# --------------------------------------------------------------------------
# 카드 / 배지
# --------------------------------------------------------------------------
def cat_badge(cat):
    c = CATS[cat]
    return f'<span class="badge {c["class"]}">{c["vendor"]} · {c["label"]}</span>'


def article_body(a):
    """원고 파일에서 프런트매터를 떼고 본문(Markdown)만 돌려준다."""
    with open(os.path.join(CONTENT, a["file"]), encoding="utf-8") as fh:
        _meta, body = frontmatter.split(fh.read())
    return body


def reading_time(a):
    md = article_body(a)
    body, *_ = md_to_html(md, a.get("collapse_notes"))
    text = re.sub(r"<[^>]+>", "", body)
    minutes = max(1, math.ceil(len(text) / 480))
    return minutes


def date_dots(d):
    y, m, dd = d.split("-")
    return f"{y}.{m}.{dd}"


def post_card(a, depth):
    R = lambda p: rel(depth, p)  # noqa: E731
    c = CATS[a["cat"]]
    mins = reading_time(a)
    return f"""<a class="post-card" href="{R('articles/' + a['slug'] + '.html')}" data-post data-cat="{a['cat']}" data-search-text="{esc(a['title'] + ' ' + a['excerpt'] + ' ' + ' '.join(a['tags']) + ' ' + c['label'] + ' ' + c['vendor'])}">
  <div class="post-thumb"><img src="{R(a['thumb'])}" alt="{esc(a['thumb_alt'])}" loading="lazy"></div>
  <div class="post-body">
    {cat_badge(a['cat'])}
    <h3>{esc(a['title'])}</h3>
    <p>{esc(a['excerpt'])}</p>
    <div class="spacer"></div>
    <div class="meta-row">
      <span>{date_dots(a['date'])}</span><span class="sep"></span>
      <span>읽는 시간 {mins}분</span>
    </div>
  </div>
</a>"""


# --------------------------------------------------------------------------
# 페이지: 홈
# --------------------------------------------------------------------------
def build_home():
    feats = [a for a in PUBLISHED if a.get("featured")] or [PUBLISHED[0]]
    f = feats[0]
    mins = reading_time(f)
    rest = [a for a in PUBLISHED if a is not f]

    counts = {"all": len(PUBLISHED)}
    for k in CATS:
        counts[k] = sum(1 for a in PUBLISHED if a["cat"] == k)

    chips = [f'<button class="chip" type="button" data-filter="all" aria-pressed="true">전체 <span class="count">{counts["all"]}</span></button>']
    for k, c in CATS.items():
        chips.append(
            f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false">{c["vendor"]} · {c["label"]} <span class="count">{counts[k]}</span></button>'
        )

    cards = "\n".join(post_card(a, 0) for a in PUBLISHED)

    body = f"""
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-grid">
      <div>
        <p class="eyebrow">Issue 01 · {date_dots(f['date'])}</p>
        <h1>남보다 반 발<br>먼저 사는 사람의 <em>연구소</em></h1>
        <p class="lede">쿠팡과 알리에서 진짜 쓸 만한 것만 골라, 사기 전에 알아야 할 것부터 정리합니다. 스펙 나열이 아니라 <b>돈을 쓰기 전에 걸리는 지점</b>을 씁니다.</p>
        <div class="hero-meta">
          <span>발행 <b>{len(PUBLISHED)}</b>편</span>
          <span>확인일 <b>{date_dots(dt.date.today().isoformat())}</b></span>
          <span>운영 <b>{esc(SITE['author'])}</b></span>
        </div>
      </div>
      <aside class="lab-panel">
        <h2>The Lab Rules</h2>
        <p class="lab-title">픽얼리가 글을 쓰는 방식</p>
        <ul class="lab-list">
          <li><span class="num">01</span><span><b>직접 확인한 값만.</b> 가격·재고·평점은 판매 페이지에서 확인한 시점을 함께 적습니다.</span></li>
          <li><span class="num">02</span><span><b>유리한 이유부터.</b> 지금 값이 왜 유리한지, 무엇이 남는지를 먼저 보여 줍니다. 단점은 지우지 않고 뒤에서 정직하게 다룹니다.</span></li>
          <li><span class="num">03</span><span><b>구매 전 확인 순서.</b> 설치·구독·인증처럼 나중에 발목 잡는 조건은 ‘구매 전 꼭 확인할 점’에 모아 둡니다.</span></li>
          <li><span class="num">04</span><span><b>제휴는 숨기지 않습니다.</b> 수수료를 받는 글은 맨 위에 먼저 밝힙니다.</span></li>
        </ul>
      </aside>
    </div>
  </div>
</section>

<div class="wrap">
  <section class="section" id="featured">
    <div class="section-head">
      <h2><span class="dot"></span>이번 호 커버</h2>
      <p>{date_dots(f['date'])} 발행</p>
    </div>
    <a class="featured" href="articles/{f['slug']}">
      <div class="featured-media">
        <img src="{f['thumb']}" alt="{esc(f['thumb_alt'])}" fetchpriority="high">
      </div>
      <div class="featured-body">
        {cat_badge(f['cat'])}
        <h3>{esc(f['title'])}</h3>
        <p class="excerpt">{esc(f['excerpt'])}</p>
        <div class="featured-foot">
          <div class="meta-row">
            <span>{date_dots(f['date'])} 발행</span><span class="sep"></span>
            <span>읽는 시간 {mins}분</span>
          </div>
          <span class="more-link">기사 읽기 <span class="arrow">→</span></span>
        </div>
      </div>
    </a>
  </section>

  <section class="section" id="latest">
    <div class="section-head">
      <h2><span class="dot"></span>최신 리뷰 <span style="font-size:13px;font-weight:600;color:var(--ink-4);letter-spacing:0">(<span data-result-count>{len(PUBLISHED)}</span>)</span></h2>
      <p>카테고리를 고르거나 검색해 보세요</p>
    </div>
    <div class="toolbar">
      <div class="chips" role="group" aria-label="카테고리 필터">
        {''.join(chips)}
      </div>
      <label class="search">
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m13.5 13.5 3.5 3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
        <span class="sr-only">기사 검색</span>
        <input type="search" placeholder="제품·키워드 검색  ( / )" data-search autocomplete="off">
      </label>
    </div>
    <div class="post-grid">
{cards}
    </div>
    <div class="empty-state" data-empty>조건에 맞는 기사가 아직 없습니다. 다른 키워드로 찾아보세요.</div>
  </section>
</div>

<section class="principles" id="lab">
  <div class="wrap principles-inner">
    <div class="principle">
      <span class="k">01 / SOURCE</span>
      <h3>확인 시점을 남깁니다</h3>
      <p>가격과 재고는 확인한 날짜를 붙여 적고, 바뀌면 글도 고칩니다.</p>
    </div>
    <div class="principle">
      <span class="k">02 / HONEST</span>
      <h3>아쉬운 점을 먼저 씁니다</h3>
      <p>후기에서 반복되는 단점과 설치·구독 조건을 결론보다 앞에 둡니다.</p>
    </div>
    <div class="principle">
      <span class="k">03 / CLEAR</span>
      <h3>제휴 사실을 밝힙니다</h3>
      <p>수수료를 받는 글은 본문 첫머리에 고지하고, 결론은 수수료와 무관하게 씁니다.</p>
    </div>
  </div>
</section>
"""

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "픽얼리 PickEarly",
            "alternateName": "픽얼리 얼리어답터 연구소",
            "url": SITE["url"] + "/",
            "description": SITE["desc"],
            "inLanguage": "ko",
            "publisher": {"@type": "Organization", "name": "픽얼리 PickEarly", "url": SITE["url"] + "/"},
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "픽얼리 최신 리뷰",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": n + 1,
                    "url": absu(f"articles/{a['slug']}.html"),
                    "name": a["title"],
                }
                for n, a in enumerate(PUBLISHED)
            ],
        },
    ]
    title = "픽얼리 PickEarly — 얼리어답터 연구소 | 쿠팡·알리 리뷰"
    return page_shell(
        title,
        SITE["desc"],
        SITE["url"] + "/",
        "assets/og/og-home.png",
        0,
        body,
        "index.html",
        ld,
        "website",
    )


# --------------------------------------------------------------------------
# 페이지: 전체 기사
# --------------------------------------------------------------------------
def build_articles_index():
    counts = {"all": len(PUBLISHED)}
    for k in CATS:
        counts[k] = sum(1 for a in PUBLISHED if a["cat"] == k)
    chips = [f'<button class="chip" type="button" data-filter="all" aria-pressed="true">전체 <span class="count">{counts["all"]}</span></button>']
    for k, c in CATS.items():
        chips.append(
            f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false">{c["vendor"]} · {c["label"]} <span class="count">{counts[k]}</span></button>'
        )
    cards = "\n".join(post_card(a, 0) for a in PUBLISHED)
    body = f"""
<div class="wrap">
  <div class="page-head" style="border-bottom:0;padding-bottom:8px">
    <p class="eyebrow">Archive</p>
    <h1>전체 기사</h1>
    <p>지금까지 연구소가 확인한 제품과 조건을 모았습니다. 카테고리로 좁히거나 키워드로 찾아보세요.</p>
  </div>
  <div class="toolbar" style="margin-top:26px">
    <div class="chips" role="group" aria-label="카테고리 필터">{''.join(chips)}</div>
    <label class="search">
      <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="9" cy="9" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m13.5 13.5 3.5 3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
      <span class="sr-only">기사 검색</span>
      <input type="search" placeholder="제품·키워드 검색  ( / )" data-search autocomplete="off">
    </label>
  </div>
  <section class="section" style="padding-top:8px">
    <div class="post-grid">
{cards}
    </div>
    <div class="empty-state" data-empty>조건에 맞는 기사가 아직 없습니다. 다른 키워드로 찾아보세요.</div>
  </section>
</div>
"""
    return page_shell(
        "전체 기사 — 픽얼리 PickEarly",
        "픽얼리 얼리어답터 연구소가 확인한 쿠팡·알리 제품 리뷰 전체 목록입니다.",
        absu("articles.html"),
        "assets/og/og-home.png",
        0,
        body,
        "articles.html",
    )


# --------------------------------------------------------------------------
# 페이지: 기사
# --------------------------------------------------------------------------
def quick_card(a):
    """글 상단의 '제품 한눈에 보기' 카드.

    모바일에서 긴 글을 내리기 전에 제품명·가격·구매 링크를 먼저 만나게 한다.
    프런트매터 quick_* 값으로 그리며, 필수 값(name·url)이 없으면 그리지 않는다.
    하단의 상세 비교와 최종 구매 버튼은 그대로 둔다.
    """
    name = str(a.get("quick_name") or "").strip()
    url = str(a.get("quick_url") or "").strip()
    if not (name and url):
        return ""
    price = str(a.get("quick_price") or "").strip()
    meta = str(a.get("quick_meta") or "").strip()
    plat = a["cat"]
    default_cta = "쿠팡에서 현재가 보기" if plat == "coupang" else "알리에서 실제 가격 보기"
    cta = str(a.get("quick_cta") or "").strip() or default_cta
    note = str(a.get("quick_note") or "").strip() or "제휴 링크 · 구매 가격은 동일합니다"
    vendor = CATS[a["cat"]]["vendor"]
    spec_html = (
        f'<b class="qc-price">{esc(price)}</b>'
        + (f' {esc(meta)}' if meta else "")
        if price
        else esc(meta)
    )
    return f"""<aside class="quick-card" aria-label="이 글의 제품">
        <p class="qc-eyebrow">이 글의 제품 · {esc(vendor)}</p>
        <p class="qc-name">{esc(name)}</p>
        <p class="qc-spec">{spec_html}</p>
        <a class="qc-btn qc-btn--{plat}" href="{esc(url)}" target="_blank" rel="noopener sponsored nofollow">{esc(cta)} <span class="qc-arrow" aria-hidden="true">→</span></a>
        <p class="qc-note">{esc(note)}</p>
      </aside>"""


def build_article(a):
    md = article_body(a)
    body_html, toc, md_tags, h1 = md_to_html(
        md, a.get("collapse_notes"), cat=a["cat"], primary_url=str(a.get("quick_url") or "")
    )
    body_html = re.sub(r'^(\s*<hr>\s*)+', '', body_html).strip()
    body_html = re.sub(r'(<p class="dateline">.*?</p>)\s*(<hr>\s*)+', r'\1', body_html, flags=re.S)
    # 섹션 제목(h2)이 이미 구분선을 그리므로 앞의 hr은 중복
    body_html = re.sub(r'(<hr>\s*)+(<h2)', r'\2', body_html)
    body_html = decorate(body_html)
    mins = reading_time(a)
    tags = a["tags"]

    toc_html = ""
    mobile_toc = ""
    if len(toc) >= 2:
        items = "\n".join(
            f'<li><a href="#{sid}" data-toc-link>{esc(label)}</a></li>' for sid, label in toc
        )
        toc_html = f"""<aside class="toc" aria-label="목차">
  <div class="toc-title">In this article</div>
  <ol>{items}</ol>
</aside>"""
        mobile_toc = f"""<details class="mobile-toc">
  <summary>목차 · {len(toc)}개 장 <span aria-hidden="true">▾</span></summary>
  <ol>{items}</ol>
</details>"""

    takeaways = "\n".join(f"<li>{t}</li>" for t in a["takeaways"])
    takeaways_title = str(a.get("takeaways_title") or "지금 사면 유리한 3가지 이유").strip()
    quick_html = quick_card(a)
    # 정보성 가이드는 제휴 고지 대신 기준일·출처 안내를 같은 자리에 둔다.
    notice_label = str(a.get("notice_label") or "제휴 고지").strip()
    notice_text = str(a.get("notice") or a.get("disclosure") or "").strip()
    notice_cls = "notice notice--info" if a["cat"] == "guide" else "notice"
    notice_html = (
        f"""<div class="{notice_cls}">
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="8.2" stroke="currentColor" stroke-width="1.5"/><path d="M10 9v4.6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="10" cy="6.4" r="1" fill="currentColor"/></svg>
        <span><b>{esc(notice_label)}</b> · {esc(notice_text)}</span>
      </div>"""
        if notice_text
        else ""
    )
    others = [x for x in PUBLISHED if x["slug"] != a["slug"]]
    related = ""
    if others:
        o = others[0]
        related = f"""<section class="related">
  <h2>이어서 읽기</h2>
  <a class="related-card" href="{o['slug']}">
    <span class="rc-thumb"><img src="../{o['thumb']}" alt="{esc(o['thumb_alt'])}" loading="lazy"></span>
    <span class="rc-body">
      {cat_badge(o['cat'])}
      <h3>{esc(o['title'])}</h3>
    </span>
  </a>
</section>"""

    canon = absu(f"articles/{a['slug']}.html")
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": a["excerpt"],
            "inLanguage": "ko",
            "datePublished": a["date"],
            "dateModified": a.get("updated", a["date"]),
            "author": {"@type": "Organization", "name": SITE["author"]},
            "publisher": {"@type": "Organization", "name": "픽얼리 PickEarly"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
            "image": f"{SITE['url']}/{a['og']}",
            "articleSection": CATS[a["cat"]]["label"],
            "keywords": ", ".join(tags),
            "isAccessibleForFree": True,
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE["url"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "전체 기사", "item": absu("articles.html")},
                {"@type": "ListItem", "position": 3, "name": a["title"], "item": canon},
            ],
        },
    ]

    body = f"""
<div class="progress" data-progress></div>
<article>
  <header class="article-head">
    <div class="wrap">
      <nav class="crumbs" aria-label="위치">
        <a href="../">홈</a><span class="sl">/</span>
        <a href="../articles">{esc(CATS[a['cat']]['label'])}</a><span class="sl">/</span>
        <span>{date_dots(a['date'])}</span>
      </nav>
      {cat_badge(a['cat'])}
      <h1 class="article-title">{esc(a['title'])}</h1>
      <p class="article-lede">{esc(a['excerpt'])}</p>
      <div class="article-meta">
        <span class="author"><span class="author-chip">PE</span>{esc(SITE['author'])}</span>
        <span class="sep">·</span>
        <span>{date_dots(a['date'])} 발행</span>
        <span class="sep">·</span>
        <span>읽는 시간 {mins}분</span>
      </div>
      {quick_html}
      {notice_html}
    </div>
  </header>

  <div class="wrap article-layout">
    <div>
      <aside class="takeaways" aria-label="{esc(takeaways_title)}">
        <p class="tk-head">{esc(takeaways_title)}</p>
        <ol>{takeaways}</ol>
      </aside>
      {mobile_toc}
      <div class="prose">
{body_html}
      </div>
      <footer class="article-end">
        <div class="tags">
          {''.join(f'<span class="tag">#{esc(t)}</span>' for t in tags)}
        </div>
        <div class="share-row">
          <span class="label">공유</span>
          <button class="btn-ghost" type="button" data-copy-link="{canon}">
            <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M8 12.2 12.2 8M8.7 5.3l1.5-1.5a3.2 3.2 0 1 1 4.5 4.5l-1.5 1.5M11.3 14.7l-1.5 1.5a3.2 3.2 0 1 1-4.5-4.5l1.5-1.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
            <span data-copy-label>링크 복사</span>
          </button>
          <a class="btn-ghost" href="mailto:?subject={quote(a['title'])}&body={quote(canon)}">메일로 보내기</a>
          <a class="btn-ghost" href="../articles">전체 기사</a>
        </div>
      </footer>
      {related}
    </div>
    {toc_html}
  </div>
</article>
"""
    return page_shell(
        a["title"] + " — 픽얼리 PickEarly",
        a["excerpt"],
        canon,
        a["og"],
        1,
        body,
        "articles.html",
        ld,
        "article",
        cls="page-article",
    )


# --------------------------------------------------------------------------
# 페이지: 소개
# --------------------------------------------------------------------------
def build_about():
    body = f"""
<div class="wrap">
  <div class="page-head">
    <p class="eyebrow">About the Lab</p>
    <h1>사기 전에 알아야 할 것부터<br>정리하는 연구소</h1>
    <p>픽얼리(PickEarly)는 새로 나온 가전과 아이디어 상품을 직접 확인하고, 사기 전에 걸리는 지점을 먼저 정리하는 개인 리뷰 사이트입니다.</p>
  </div>
  <div class="about-body">
    <h2>왜 '얼리어답터 연구소'인가</h2>
    <p>새 제품을 일찍 사는 사람의 진짜 비용은 제품 값이 아니라 <b>확인하지 않은 조건</b>에서 나옵니다. 직배수 로봇청소기의 배관 조건, AI 녹음기의 한국어 전사 지원 여부와 구독료처럼, 스펙 표에는 잘 보이지 않지만 설치·결제 후에 발목을 잡는 항목들입니다.</p>
    <p>그래서 픽얼리는 이런 순서로 글을 씁니다. <b>① 판매 페이지에서 직접 확인한 값 → ② 사람들이 잘 모르는 구조와 조건 → ③ 단점과 체크리스트 → ④ 그래도 살 만한 경우.</b> 화려한 표현보다 다시 확인할 수 있는 근거를 남기는 쪽을 택합니다.</p>

    <div class="about-facts">
      <div class="fact"><div class="k">Categories</div><div class="v">AI 스마트 가전 · AI 아이디어 기기</div></div>
      <div class="fact"><div class="k">Sources</div><div class="v">판매 페이지 · 제조사 발표 · 실구매 후기</div></div>
      <div class="fact"><div class="k">Update</div><div class="v">가격·재고 변동 시 본문 갱신</div></div>
      <div class="fact"><div class="k">Contact</div><div class="v">사이트 운영자 (픽얼리 편집부)</div></div>
    </div>

    <h2>이렇게 검증합니다</h2>
    <ul>
      <li><b>가격·평점·재고</b>는 확인한 날짜를 글에 적습니다. 판매처·쿠폰에 따라 달라지므로 '오늘의 실구매가'로 비교합니다.</li>
      <li><b>제조사 주장</b>은 발표 자료와 사양 표기를 인용하고, 실사용 후기와 다를 때는 그 차이를 함께 씁니다.</li>
      <li><b>후기</b>는 실구매 인증 여부와 표본 수를 확인합니다. 유사 상품 후기가 섞인 경우도 밝힙니다.</li>
      <li><b>설치·인증·구독</b>처럼 나중에 비용이 되는 조건은 결론 앞에서 다룹니다.</li>
    </ul>

    <h2 id="disclosure">제휴 고지</h2>
    <p>픽얼리는 <b>쿠팡 파트너스</b>와 <b>알리익스프레스 어필리에이트</b> 활동에 참여합니다. 글 안의 구매 링크를 통해 구매가 이루어지면 일정액의 수수료를 제공받습니다. <b>구매 가격은 링크를 쓰지 않았을 때와 동일합니다.</b></p>
    <p>수수료는 어떤 제품을 다룰지, 어떤 결론을 쓸지에 영향을 주지 않습니다. 제휴 링크가 포함된 글은 본문 첫머리에 고지하며, 단점과 '사지 말아야 할 경우'도 같은 비중으로 씁니다.</p>

    <h2>정보의 한계</h2>
    <p>본 사이트의 가격·할인율·배송 일정·재고는 각 글에 적힌 확인 시점의 값입니다. 제품 사양은 제조사 발표와 판매 페이지 표기를 인용한 것이며, 실제 사용 환경에 따라 차이가 있을 수 있습니다. 설치 가능 여부, 통관·인증, 법률에 관한 내용은 일반적인 안내이며 개별 상황의 확정 판단이 아닙니다. 중요한 결정 전에는 판매처와 제조사에 직접 확인하세요.</p>
  </div>
</div>
"""
    return page_shell(
        "연구소 소개 — 픽얼리 PickEarly",
        "픽얼리 얼리어답터 연구소가 제품을 확인하고 글을 쓰는 방식, 제휴 고지와 정보의 한계를 안내합니다.",
        absu("about.html"),
        "assets/og/og-home.png",
        0,
        body,
        "about.html",
    )


def build_privacy():
    email = CONTACT_EMAIL
    # Cloudflare의 이메일 주소 난독화가 mailto/주소를 가로채지 않도록 @ 를 엔티티로 적는다.
    email_href = CONTACT_EMAIL.replace("@", "&#64;")
    email_txt = CONTACT_EMAIL.replace("@", "&#64;")
    body = f"""
<div class="wrap">
  <div class="page-head">
    <p class="eyebrow">Privacy Policy</p>
    <h1>개인정보처리방침</h1>
    <p>픽얼리(PickEarly, 이하 '사이트')는 방문자의 개인정보를 소중히 다룹니다. 이 문서는 사이트가 어떤 정보를 수집하고, 그것이 어떤 목적으로 쓰이며, 방문자가 무엇을 선택할 수 있는지를 밝힙니다.</p>
  </div>
  <div class="about-body">
    <div class="privacy-summary">
      <b>한 줄 요약</b>
      <ul>
        <li>사이트는 <b>회원가입·로그인·댓글이 없는 정적 웹사이트</b>로, 이름·전화번호 같은 개인정보를 직접 입력받아 저장하지 않습니다.</li>
        <li>방문 분석에는 <b>Google Analytics 4</b>와 <b>Microsoft Clarity</b>를 씁니다. 둘 다 쿠키를 쓰며, Clarity는 클릭·스크롤 같은 <b>비식별 이용 행태</b>만 기록하고 입력값은 기본으로 가립니다.</li>
        <li>광고는 <b>Google AdSense</b>를 통해 게재되며, Google과 그 파트너가 광고 목적으로 쿠키를 사용할 수 있습니다.</li>
        <li>글 안의 구매 링크는 <b>쿠팡 파트너스·알리익스프레스 어필리에이트</b> 링크이며, 클릭 시 제휴사가 자체 쿠키를 설정할 수 있습니다.</li>
      </ul>
    </div>

    <h2>1. 수집하는 정보</h2>
    <p>사이트는 별도의 데이터베이스나 회원 시스템을 운영하지 않습니다. 따라서 방문자가 이름·연락처·주소·결제 정보를 사이트에 입력하거나 저장하는 절차가 없습니다.</p>
    <ul>
      <li><b>접속 기록</b> · 사이트는 Cloudflare를 통해 제공되며, Cloudflare가 보안과 서비스 품질 유지 목적으로 접속 IP·브라우저 정보·요청 시각을 일시적으로 처리할 수 있습니다. 이 기록은 사이트 운영자가 개별 방문자를 식별하는 데 쓰지 않습니다.</li>
      <li><b>방문 통계</b> · Cloudflare Web Analytics로 페이지 조회수를 집계하며, 이 도구는 <b>쿠키를 설정하지 않고</b> 개별 방문자를 추적하지 않습니다. 이와 별도로 Google Analytics 4와 Microsoft Clarity를 함께 사용하며, 수집 범위는 아래 2항에 적었습니다.</li>
      <li><b>이메일 문의</b> · 방문자가 이메일로 문의하면 보낸 사람의 주소와 내용이 남습니다. 이는 문의에 답하기 위해서만 쓰고, 목적이 끝나면 지체 없이 삭제합니다.</li>
    </ul>

    <h2>2. 방문 분석 도구 (Google Analytics 4 · Microsoft Clarity)</h2>
    <p>사이트는 어떤 글이 실제로 도움이 되는지 판단하기 위해 두 가지 분석 도구를 사용합니다. 두 도구는 IP 주소·이름·연락처를 사이트 운영자에게 제공하지 않으며, 수집된 기록은 위 1항의 이메일 문의 기록과 분리되어 보관됩니다.</p>
    <h3>Google Analytics 4 (GA4)</h3>
    <ul>
      <li>측정 항목 · 페이지 조회, 방문 경로(검색·제휴 링크·직접 입력 등 유입 경로), 체류 시간, 스크롤 깊이(75%·90% 도달), 외부 링크 클릭, 파일 다운로드, 사이트 내 검색어.</li>
      <li>쿠키 · 방문자를 구분하기 위해 <code>_ga</code>, <code>_ga_*</code> 같은 쿠키를 사용합니다. 이 쿠키에는 무작위로 생성된 식별자가 들어가며 이름·이메일 같은 개인 식별 정보는 담기지 않습니다.</li>
      <li>처리 · 데이터는 Google LLC가 처리하며, GA4는 IP 주소를 기록·저장하지 않습니다(지리적 위치는 대략적인 수준으로만 추정).</li>
      <li>보관 기간 · GA4 속성의 기본 데이터 보관 기간(2개월)이 지나면 방문자 단위 상세 기록은 집계 형태로만 남습니다.</li>
    </ul>
    <h3>Microsoft Clarity</h3>
    <ul>
      <li>측정 항목 · 클릭·스크롤·마우스 이동·페이지 이동을 히트맵과 세션 영상(recording)으로 기록해, 읽기 어려운 화면이나 막히는 지점을 찾는 데 씁니다.</li>
      <li>비식별 처리 · Clarity의 <b>자동 마스킹</b>이 기본으로 켜져 있어, 입력 양식의 값과 화면의 민감한 텍스트는 기록에서 가려집니다. 사이트는 회원가입·결제·댓글이 없어 방문자가 입력하는 개인정보 자체가 없습니다.</li>
      <li>쿠키 · 세션을 이어 붙이기 위해 Clarity 쿠키(<code>_clck</code>, <code>_clsk</code>, <code>MUID</code> 등)를 사용합니다. 쿠키를 끄면 세션이 여러 페이지로 이어지지 않고 페이지 단위로만 집계됩니다.</li>
      <li>처리 · 데이터는 Microsoft Corporation이 처리하며, Clarity는 광고 맞춤설정 목적으로 방문자를 프로파일링하지 않습니다.</li>
    </ul>
    <p>두 도구 모두 <b>거부하는 방법</b>이 있습니다. 브라우저 설정에서 쿠키를 차단하거나 삭제하면 수집이 이루어지지 않으며, 글은 그대로 읽을 수 있습니다. GA4는 <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics 차단 브라우저 부가기능</a>으로, Clarity는 <a href="https://privacy.microsoft.com/ko-kr/privacystatement" target="_blank" rel="noopener">Microsoft 개인정보처리방침</a>과 브라우저의 추적 방지 기능으로 각각 차단할 수 있습니다.</p>
    <p>사이트는 두 도구로 수집한 기록을 <b>다른 서비스에 판매하거나 광고 사업자에게 넘기지 않습니다</b>. 글별 조회수와 읽는 흐름을 파악해 더 나은 글을 쓰는 데만 씁니다.</p>

    <h2>3. 쿠키와 제3자 광고</h2>
    <p>사이트는 <b>Google AdSense</b>를 이용해 광고를 게재합니다. Google을 포함한 제3자 광고 사업자는 쿠키(예: DoubleClick DART 쿠키)를 사용해, 방문자가 이 사이트와 인터넷의 다른 사이트를 방문한 기록을 바탕으로 광고를 게재할 수 있습니다.</p>
    <ul>
      <li>Google의 광고 쿠키 사용에 대한 자세한 내용과 선택지는 <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">Google 광고 기술 안내</a>에서 확인할 수 있습니다.</li>
      <li>맞춤 광고를 끄려면 <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener">Google 광고 설정</a>에서 '맞춤 광고 사용 중지'를 선택하세요.</li>
      <li>여러 광고 사업자의 맞춤 광고를 한 번에 끄려면 <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info</a>를 이용할 수 있습니다.</li>
      <li>브라우저 설정에서 쿠키를 차단하거나 삭제할 수 있습니다. 이 경우 글은 그대로 읽을 수 있습니다.</li>
    </ul>
    <p>사이트는 방문자가 입력한 정보를 광고 사업자에게 직접 넘기지 않습니다.</p>

    <h2>4. 제휴 링크(어필리에이트)</h2>
    <p>사이트의 글에는 <b>쿠팡 파트너스</b>와 <b>알리익스프레스 어필리에이트</b> 링크가 포함됩니다. 이 링크를 통해 판매처 사이트로 이동하면, 해당 판매처가 구매 추적을 위해 쿠키를 설정할 수 있고, 사이트는 구매가 이루어질 경우 일정액의 수수료를 받습니다.</p>
    <ul>
      <li>제휴 링크를 통한 구매 가격은 링크를 쓰지 않았을 때와 동일합니다.</li>
      <li>제휴 링크를 통해 사이트가 받는 정보는 '구매가 발생했다'는 집계 수준이며, 구매자의 이름·배송지·결제 정보는 사이트에 제공되지 않습니다.</li>
      <li>판매처의 개인정보 처리에 대해서는 각 판매처의 방침이 적용됩니다.</li>
    </ul>

    <h2>5. 개인정보의 보관과 파기</h2>
    <p>사이트가 직접 보관하는 개인정보는 이메일 문의 기록 외에 없습니다. 문의가 끝난 메일은 답변에 필요한 기간이 지나면 삭제하며, 별도의 마케팅 목록을 만들지 않습니다.</p>

    <h2>6. 방문자의 권리</h2>
    <ul>
      <li>방문 분석은 위 2항의 방법(쿠키 차단·GA 차단 부가기능)으로 언제든 거부할 수 있습니다.</li>
      <li>광고 맞춤설정은 위 3항의 Google 광고 설정에서 언제든지 끄거나 다시 켤 수 있습니다.</li>
      <li>브라우저에 남은 쿠키는 브라우저 설정에서 직접 삭제할 수 있습니다.</li>
      <li>본인에 관한 정보(예: 문의 메일)의 열람·삭제를 원하시면 아래 문의 주소로 알려 주세요. 확인 후 처리합니다.</li>
    </ul>

    <h2>7. 만 14세 미만 아동</h2>
    <p>사이트는 만 14세 미만 아동을 대상으로 하지 않으며, 아동의 개인정보를 알면서 수집하지 않습니다. 보호자가 아동의 정보가 남았다고 판단하시면 아래 문의 주소로 알려 주시면 삭제합니다.</p>

    <h2>8. 문의</h2>
    <p>개인정보 처리에 관한 문의·요청은 아래로 보내 주세요.</p>
    <ul>
      <li>운영 · 픽얼리 편집부(PickEarly Lab)</li>
      <li>이메일 · <a href="mailto:{email_href}">{email_txt}</a></li>
    </ul>

    <h2>9. 방침의 변경</h2>
    <p>광고 도구나 수집 항목이 바뀌면 이 페이지를 고쳐 게시합니다. 중요한 변경은 시행일과 함께 이 페이지에 적습니다.</p>
    <p class="legal-meta">공고일·시행일 · 2026년 11월 30일</p>
  </div>
</div>
"""
    return page_shell(
        "개인정보처리방침 — 픽얼리 PickEarly",
        "픽얼리의 개인정보처리방침입니다. 수집 항목, Google Analytics 4·Microsoft Clarity 방문 분석, 쿠키와 Google AdSense 제3자 광고, 제휴 링크, 문의처를 안내합니다.",
        absu("privacy.html"),
        "assets/og/og-home.png",
        0,
        body,
        "privacy.html",
    )


def build_404():
    body = """
<div class="wrap" style="padding:90px 0 120px;text-align:center">
  <p class="eyebrow" style="justify-content:center">404</p>
  <h1 style="font-size:clamp(30px,5vw,48px);letter-spacing:-.045em;margin:16px 0 12px">찾으시는 페이지가 없습니다</h1>
  <p style="color:var(--ink-2);margin:0 auto 30px;max-width:44ch">주소가 바뀌었거나, 아직 쓰지 않은 글일 수 있습니다. 전체 기사에서 다시 찾아보세요.</p>
  <a class="cta" href="articles" style="display:inline-flex">전체 기사 보기 <span class="cta-arrow">→</span></a>
</div>
"""
    return page_shell(
        "페이지를 찾을 수 없습니다 — 픽얼리 PickEarly",
        "요청하신 페이지가 없습니다.",
        absu("404.html"),
        "assets/og/og-home.png",
        0,
        body,
        "",
    )


# --------------------------------------------------------------------------
# sitemap / robots / rss
# --------------------------------------------------------------------------
def build_indexnow():
    """IndexNow 키 확인 파일 — 사이트 루트에 <key>.txt (내용은 key 한 줄).

    IndexNow 는 제출한 주소의 호스트에서 이 파일을 받아 키 소유를 확인한다.
    빌드가 매번 다시 쓰므로 지워지거나 낡을 일이 없다.
    """
    key = INDEXNOW["key"]
    path = os.path.join(OUT, key + ".txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(key + "\n")
    return key + ".txt"


def build_feeds():
    today = dt.date.today().isoformat()
    urls = [
        (absu("index.html"), today, "1.0"),
        (absu("articles.html"), today, "0.8"),
        (absu("about.html"), today, "0.5"),
        (absu("privacy.html"), today, "0.3"),
    ]
    for a in PUBLISHED:
        urls.append((absu(f"articles/{a['slug']}.html"), a.get("updated", a["date"]), "0.9"))

    entries = "\n".join(
        f"""  <url>
    <loc>{u}</loc>
    <lastmod>{m}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{p}</priority>
  </url>"""
        for u, m, p in urls
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}
</urlset>
"""
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)

    robots = f"""User-agent: *
Allow: /
Disallow: /admin

Sitemap: {SITE['url']}/sitemap.xml
"""
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(robots)

    items = []
    for a in sorted(PUBLISHED, key=lambda x: x["date"], reverse=True):
        pub = dt.datetime.fromisoformat(a["date"] + "T09:00:00+09:00").strftime("%a, %d %b %Y %H:%M:%S +0900")
        link = absu(f"articles/{a['slug']}.html")
        items.append(
            f"""    <item>
      <title>{html.escape(a['title'])}</title>
      <link>{link}</link>
      <guid isPermaLink="true">{link}</guid>
      <pubDate>{pub}</pubDate>
      <category>{html.escape(CATS[a['cat']]['label'])}</category>
      <description>{html.escape(a['excerpt'])}</description>
    </item>"""
        )
    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>픽얼리 PickEarly — 얼리어답터 연구소</title>
    <link>{SITE['url']}/</link>
    <description>{html.escape(SITE['desc'])}</description>
    <language>ko</language>
    <atom:link href="{SITE['url']}/feed.xml" rel="self" type="application/rss+xml"/>
    <lastBuildDate>{dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).strftime('%a, %d %b %Y %H:%M:%S +0900')}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
    open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8").write(rss)


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="8" fill="#15171b"/>
  <path d="M6 23h20" stroke="#e2502b" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M16 23.4V16" stroke="#e2502b" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M10 18.6a6 6 0 0 1 12 0" stroke="#e2502b" stroke-width="2.6" stroke-linecap="round"/>
  <circle cx="16" cy="11.4" r="2" fill="#e2502b"/>
</svg>
"""


# --------------------------------------------------------------------------
# 관리자 모드 (/admin) · 배포 보조 파일
# --------------------------------------------------------------------------
ADMIN_TPL = os.path.join(THEME, "admin.html")

# Cloudflare Pages 가 읽는 헤더 파일 — /admin 은 어떤 경우에도 검색에 남기지 않는다.
HEADERS = """/admin/*
  X-Robots-Tag: noindex, nofollow

/api/*
  X-Robots-Tag: noindex, nofollow
  Cache-Control: no-store
"""


def build_admin():
    """theme/admin.html → docs/admin/index.html (한 파일로 끝나는 관리자 화면)."""
    if not os.path.exists(ADMIN_TPL):
        return None
    with open(ADMIN_TPL, encoding="utf-8") as fh:
        tpl = fh.read()
    tpl = tpl.replace("{{BUILD_DATE}}", dt.date.today().isoformat())
    tpl = tpl.replace("{{IMG_MAP}}", json.dumps(IMG_MAP, ensure_ascii=False))
    dest_dir = os.path.join(OUT, "admin")
    os.makedirs(dest_dir, exist_ok=True)
    with open(os.path.join(dest_dir, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(tpl)
    return "admin/index.html"


def copy_theme_images():
    """theme/assets/images/ 에 커밋된 새 이미지를 docs/assets/images/ 로 옮긴다.

    관리자 화면에서 올린 대표 이미지는 theme/assets/images/ 에 커밋되므로,
    빌드가 docs/assets/images/ 로 복사해야 사이트에서 보인다.
    (기존 docs/assets/images/ 파일은 건드리지 않는다.)
    """
    src = os.path.join(THEME, "assets", "images")
    dst = os.path.join(OUT, "assets", "images")
    os.makedirs(dst, exist_ok=True)
    copied = 0
    if os.path.isdir(src):
        for dp, _dn, fns in os.walk(src):
            rel_dir = os.path.relpath(dp, src)
            for fn in fns:
                if fn == ".DS_Store":
                    continue
                target_dir = dst if rel_dir == "." else os.path.join(dst, rel_dir)
                os.makedirs(target_dir, exist_ok=True)
                shutil.copy2(os.path.join(dp, fn), os.path.join(target_dir, fn))
                copied += 1
    return copied


def clean_stale_articles():
    """content/ 에서 사라진 글의 HTML 이 docs/articles/ 에 남지 않게 한다."""
    d = os.path.join(OUT, "articles")
    os.makedirs(d, exist_ok=True)
    keep = {a["slug"] + ".html" for a in PUBLISHED}
    removed = []
    for fn in os.listdir(d):
        if fn.endswith(".html") and fn not in keep:
            os.remove(os.path.join(d, fn))
            removed.append(fn)
    return removed


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--domain", help="예: https://pickearly.com")
    args = ap.parse_args()
    if args.domain:
        SITE["url"] = args.domain.rstrip("/")

    global PUBLISHED
    PUBLISHED, _drafts, _problems = load_content()
    if not PUBLISHED:
        print("원고가 없습니다. content/*.md 를 확인하세요.", file=sys.stderr)
        sys.exit(1)

    os.makedirs(OUT, exist_ok=True)

    # assets
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(THEME, "style.css"), os.path.join(OUT, "assets", "style.css"))
    shutil.copy(os.path.join(THEME, "app.js"), os.path.join(OUT, "assets", "app.js"))
    open(os.path.join(OUT, "assets", "favicon.svg"), "w", encoding="utf-8").write(FAVICON)
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    copied = copy_theme_images()

    pages = {
        "index.html": build_home(),
        "articles.html": build_articles_index(),
        "about.html": build_about(),
        "privacy.html": build_privacy(),
        "404.html": build_404(),
    }
    for name, content in pages.items():
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(content)

    # ads.txt — 애드센스가 준 문자열 그대로, 사이트 루트에 둔다.
    open(os.path.join(OUT, "ads.txt"), "w", encoding="utf-8").write(ADSENSE["ads_txt"] + "\n")

    for a in PUBLISHED:
        open(os.path.join(OUT, "articles", a["slug"] + ".html"), "w", encoding="utf-8").write(build_article(a))

    admin = build_admin()
    open(os.path.join(OUT, "_headers"), "w", encoding="utf-8").write(HEADERS)
    stale = clean_stale_articles()
    build_feeds()
    indexnow_file = build_indexnow()

    # 검증용 요약
    print("built:")
    extra = [f"articles/{a['slug']}.html" for a in PUBLISHED] + ["sitemap.xml", "robots.txt", "feed.xml", "ads.txt", indexnow_file]
    if admin:
        extra.append(admin)
    for name in list(pages) + extra:
        p = os.path.join(OUT, name)
        print(f"  {name:<46} {os.path.getsize(p):>7,} bytes")
    if copied:
        print(f"  theme/assets/images → docs/assets/images : {copied}개")
    if stale:
        print(f"  지운 옛 기사 HTML: {', '.join(stale)}")
    print(f"SITE_URL = {SITE['url']}")


if __name__ == "__main__":
    main()
