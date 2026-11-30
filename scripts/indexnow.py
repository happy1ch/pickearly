#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PickEarly · 픽얼리 — IndexNow 제출 (Bing · 네이버)

새 글을 발행해 사이트에 반영된 뒤 한 번 돌리면, 그 주소를 검색엔진에 즉시 알린다.
표준 라이브러리만 쓴다(빌드 환경에 파이썬 3만 있으면 된다).

  python3 scripts/indexnow.py                    # 오늘 발행한 글 + 홈 (보통은 이거 하나)
  python3 scripts/indexnow.py --days 2           # 최근 2일치(밀린 날 따라잡기)
  python3 scripts/indexnow.py --slug tuya-8in1-air-quality-monitor
  python3 scripts/indexnow.py --url https://pickearly.com/articles/…
  python3 scripts/indexnow.py --dry-run          # 보낼 내용만 확인하고 보내지 않음
  python3 scripts/indexnow.py --endpoint naver   # 한 곳만 (bing | naver | both)

- 키와 엔드포인트는 build.py 의 INDEXNOW 한 곳에서 온다.
- 제출 전에 키 확인 파일(<key>.txt)이 실제로 200 으로 열리는지 먼저 본다.
  그 파일은 build.py 가 사이트 루트에 만든다 — 200 이 아니면 배포가 아직 안 끝난 것이다
  (보통 푸시 후 30초~1분). 그래도 보내려면 --force.
- 응답 200/202 면 접수된 것이다. 403 은 키 파일을 못 찾음, 422 는 주소·호스트 불일치다.
"""

import argparse
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import build  # noqa: E402  (build.py 의 INDEXNOW · SITE · load_content 를 그대로 쓴다)

KST = dt.timezone(dt.timedelta(hours=9))
UA = "PickEarly-IndexNow/1.0 (+https://pickearly.com)"

ENDPOINT_ALIAS = {
    "bing": ["https://api.indexnow.org/indexnow"],
    "indexnow": ["https://api.indexnow.org/indexnow"],
    "naver": ["https://searchadvisor.naver.com/indexnow"],
    "both": ["https://api.indexnow.org/indexnow", "https://searchadvisor.naver.com/indexnow"],
}

STATUS_HINT = {
    200: "접수됨",
    202: "접수됨(키 확인 대기 — 곧 검증된다)",
    400: "잘못된 요청(JSON 형식 오류)",
    403: "키 확인 실패 — <key>.txt 가 사이트 루트에서 200 으로 열리는지 확인",
    422: "주소·호스트·키 불일치 — URL 이 사이트 주소인지, 키 파일 내용이 키와 같은지 확인",
    429: "요청 과다 — 잠시 뒤 다시",
}


def homepage():
    return build.SITE["url"].rstrip("/") + "/"


def article_url(slug):
    return build.SITE["url"].rstrip("/") + "/articles/" + slug


def published_urls(days=1, home=True):
    """최근 `days` 일(오늘 포함) 안에 발행된 글 주소 + 홈."""
    today = dt.datetime.now(KST).date()
    since = today - dt.timedelta(days=max(days, 1) - 1)
    published, _drafts, _problems = build.load_content(verbose=False)
    urls, picked = [], []
    for a in published:
        try:
            d = dt.date.fromisoformat(a["date"])
        except ValueError:
            continue
        if since <= d <= today:
            urls.append(article_url(a["slug"]))
            picked.append(f"{a['date']}  {a['title']}")
    if home:
        urls.insert(0, homepage())
    return urls, picked


def check_key_file(key_location, timeout=20):
    """키 확인 파일이 실제로 열리는지 본다. (상태코드, 본문 앞부분, 걸린 시간)"""
    req = urllib.request.Request(key_location, headers={"User-Agent": UA})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(200).decode("utf-8", "replace").strip()
            return r.status, body, time.time() - t0
    except urllib.error.HTTPError as e:
        return e.code, "", time.time() - t0
    except Exception as e:  # noqa: BLE001 — 네트워크 오류는 코드가 없다
        return None, str(e), time.time() - t0


def submit(endpoint, payload, timeout=30):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": UA,
        },
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(500).decode("utf-8", "replace").strip()
            return r.status, body, time.time() - t0
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read(500).decode("utf-8", "replace").strip()
        except Exception:  # noqa: BLE001
            pass
        return e.code, body, time.time() - t0
    except Exception as e:  # noqa: BLE001
        return None, str(e), time.time() - t0


def main(argv=None):
    ap = argparse.ArgumentParser(description="픽얼리 새 글을 IndexNow(Bing·네이버)에 제출한다.")
    ap.add_argument("--days", type=int, default=1, help="오늘 포함 최근 며칠치 글을 보낼지 (기본 1)")
    ap.add_argument("--slug", action="append", default=[], help="글 슬러그 (여러 번 쓸 수 있음)")
    ap.add_argument("--url", action="append", default=[], help="주소를 직접 지정 (여러 번 쓸 수 있음)")
    ap.add_argument("--no-home", action="store_true", help="홈 주소는 빼고 보낸다")
    ap.add_argument("--endpoint", default="both", choices=sorted(ENDPOINT_ALIAS), help="보낼 곳 (기본 both)")
    ap.add_argument("--dry-run", action="store_true", help="보낼 내용만 출력하고 보내지 않는다")
    ap.add_argument("--force", action="store_true", help="키 파일이 200 이 아니어도 그냥 보낸다")
    ap.add_argument("--skip-check", action="store_true", help="키 파일 확인을 건너뛴다")
    args = ap.parse_args(argv)

    key = build.INDEXNOW["key"]
    host = urllib.parse.urlparse(build.SITE["url"]).netloc
    key_location = build.SITE["url"].rstrip("/") + "/" + key + ".txt"

    # 1) 보낼 주소 모으기 — 사이트 호스트의 주소만, 중복 제거, 순서 유지
    urls, picked = [], []
    if args.slug or args.url:
        urls = [article_url(s) for s in args.slug] + list(args.url)
        if not args.no_home:
            urls.insert(0, homepage())
    else:
        urls, picked = published_urls(days=args.days, home=not args.no_home)

    seen, clean = set(), []
    for u in urls:
        u = u.strip()
        if urllib.parse.urlparse(u).netloc != host:
            print(f"  건너뜀(다른 호스트): {u}")
            continue
        if u not in seen:
            seen.add(u)
            clean.append(u)
    urls = clean

    endpoints = ENDPOINT_ALIAS[args.endpoint]

    print(f"IndexNow · {host}")
    print(f"  키          {key}")
    print(f"  키 파일     {key_location}")
    print(f"  엔드포인트  {', '.join(endpoints)}")
    print(f"  보낼 주소   {len(urls)}개")
    for u in urls:
        print(f"    - {u}")
    if picked:
        print("  (오늘·최근 발행 글)")
        for p in picked:
            print(f"    · {p}")
    if not urls:
        print("\n보낼 주소가 없습니다. --url 또는 --slug 로 지정하세요.")
        return 1

    payload = {
        "host": host,
        "key": key,
        "keyLocation": key_location,
        "urlList": urls,
    }

    if args.dry_run:
        print("\n--- 보낼 본문 (dry-run, 보내지 않음) ---")
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    # 2) 키 확인 파일 — 실제로 200 으로 열려야 검색엔진이 키 소유를 확인한다
    if not args.skip_check:
        status, body, took = check_key_file(key_location)
        if status == 200 and body.strip() == key:
            print(f"\n키 파일 확인  200 OK ({took:.1f}s) — 내용 일치")
        elif status == 200:
            print(f"\n키 파일 확인  200 이지만 내용이 다릅니다(받은 값: {body[:64]!r}). "
                  f"build.py 로 다시 빌드·푸시하세요.")
            if not args.force:
                return 2
        else:
            print(f"\n키 파일 확인  실패 (status={status}) — 배포가 아직 반영되지 않았을 수 있습니다"
                  f"(푸시 후 30초~1분). --force 로 그냥 보낼 수 있습니다.")
            if not args.force:
                return 2

    # 3) 제출
    print()
    ok = 0
    for ep in endpoints:
        status, body, took = submit(ep, payload)
        hint = STATUS_HINT.get(status, "예상 밖 응답" if status else "네트워크 오류")
        mark = "OK " if status in (200, 202) else "!! "
        print(f"{mark}{ep} → {status} {hint} ({took:.1f}s)")
        if body:
            print(f"     {body[:300]}")
        if status in (200, 202):
            ok += 1

    print()
    if ok:
        print(f"완료: {ok}/{len(endpoints)} 곳이 접수했습니다. 색인 반영은 보통 몇 시간~하루.")
        return 0
    print("실패: 어느 곳도 접수하지 못했습니다. 위 상태 코드를 확인하세요.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
