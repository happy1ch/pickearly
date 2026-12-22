# pickearly.com(픽얼리) 제작·발행 인수인계 가이드

> 기준일: **2026-12-22**. 이 문서는 피클(성광 님의 AI 비서)이 `pickearly.com`을 11월 25일 개설한 뒤 12월 22일까지 **실제로 쓴 방식 그대로**를 한 장에 정리한 인수인계서입니다.
> 이어받는 사람(또는 다른 AI)은 이 문서 하나로 글 작성 → 도해 제작 → 빌드 → 배포 → 색인 요청까지 같은 품질로 이어갈 수 있습니다.
> 근거: `pickearly/` 저장소(`build.py`·`scripts/indexnow.py`·`content/*.md`), `scheduled-actions/📝-픽얼리-매일-2편-발행-쿠팡-알리/action.md`, `scheduled-actions/🔍-픽얼리-새-글-색인-요청/notes.md`·`action.md`, 운영 기록 `memory/topics/affiliate-blogs/TOPIC.md`·`docs/pickearly-site.md`.

---

## 0. 30초 요약

- **사이트**: https://pickearly.com — 쿠팡·알리 제휴 리뷰에서 출발한 개인 리뷰·구매 가이드 사이트. 지금은 **애드센스 재심사 대비로 제휴 링크 없는 순수 정보성 가이드만** 발행하는 모드입니다.
- **현재 규모(2026-12-22)**: 글 **60편**(제품 제휴 38 + 순수 정보성 가이드 22), 라이브 `sitemap.xml` **64 URL**(글 60 + 고정 4: `/`·`/articles`·`/about`·`/privacy`).
- **기술**: `happy1ch/pickearly`(공개, `main`) → `python3 build.py`가 `content/*.md`를 읽어 `docs/` 정적 사이트 생성 → push하면 **Cloudflare Pages**(프로젝트 `pickearly-git`, 빌드 `python3 build.py`, 출력 `docs`)가 30초~1분 안에 자동 배포. 관리자 화면 `/admin`, 색인 통지는 `python3 scripts/indexnow.py` + 구글 서치 콘솔.
- **자동화 상태**: 매일 10:00 픽얼리 자동 발행 루틴(`📝-픽얼리-매일-2편-발행-쿠팡-알리`)은 성광 님 지시(2026-12-22 18:53 KST, "픽얼리 매일 자동 발행을 멈춰줘")로 **일시 중지(`paused: true`)**. 08:30 새 글 색인 점검 루틴(`🔍-픽얼리-새-글-색인-요청`)은 12-22 기준 **그대로 살아 있음**(다음 실행 12-23 08:33 KST).
- **지금 할 일**: 새 글은 **정보성 가이드(`cat: guide`, 제휴 링크 0)** 형식으로만. 제품 제휴 글은 애드센스 승인 뒤 성광 님이 복귀를 지시하면 그때 재개합니다.

---

## 1. 현재 상태 (2026-12-22 기준)

### 1-1. 글·사이트맵

| 항목 | 값 |
|---|---|
| 전체 글 | **60편** |
| 제품 제휴 글 (`cat: coupang` / `cat: ali`) | **38편** (2026-11-25 ~ 2026-12-12, 쿠팡 19 · 알리 19) |
| 순수 정보성 가이드 (`cat: guide`) | **22편** (2026-12-11 첫 2편 → 12-13부터 12-22까지 매일 2편) |
| 라이브 사이트맵 | **64 URL** (글 60 + `/`·`/articles`·`/about`·`/privacy`) — 2026-12-22 10:27 재제출·확인 |
| 고정 페이지 | `/`, `/articles`, `/about`, `/privacy`, `/admin`(noindex) |
| 최근 발행(12-22) | 「블루투스 코덱 — SBC·AAC·aptX·LDAC와 LE Audio 차이」(`bluetooth-audio-codec-guide`), 「TV 크기와 시청 거리 — 4K·거거익선·30°와 40° 기준」(`tv-size-viewing-distance-guide`), 커밋 `d6040a4` |
| 최근 제품 제휴 글(12-12) | 「트롬 건조기 10kg 85만 원, 겨울 빨래 끝」(`lg-trom-dryer-10kg-rh10wta`, 쿠팡), 「5MP 회전 홈캠 2만 6,519원, 국내 8만 원대」(`lenovo-5mp-ptz-camera-cam720`, 알리) |

전체 글 목록·요청일·색인 상태는 `scheduled-actions/🔍-픽얼리-새-글-색인-요청/notes.md` 표가 최신입니다. 글을 새로 내면 **그 표에 한 줄을 반드시 추가**합니다.

### 1-2. 구글 서치 콘솔(색인)

- 속성: 도메인 속성 **`sc-domain:pickearly.com`**, 계정 `iloveyou0191@gmail.com`.
- **색인 요청**: 60편 전부 요청일 기록 완료(미요청 0편). 하루 할당량은 관측상 **약 6건**(11-30에 6건 접수·7번째 거부)으로 추정하며, 최근에는 글 2편 발행 때 2건씩 요청합니다.
- **페이지 보고서**(최종 업데이트 26.12.18, 12-21·12-22 동일): **색인 생성 22 / 색인 미생성 58** — 대체 페이지 11 · 리디렉션 2 · 404 1 · **크롤링됨–색인 안 됨 43** · 발견됨–미생성 1. 12-20에 본 26.12.14 보고서(색인 19 / 미생성 53 · 크롤링됨–색인 안 됨 38)보다 색인 3개 증가(19→22).
- 12-13~22 정보성 가이드 대부분이 아직 "크롤링됨–색인 안 됨" 상태입니다. 다음 보고서 갱신 때 가이드의 색인 전환이 애드센스 재심사 판단의 근거가 됩니다.
- **빙·IndexNow**: 새 글마다 `scripts/indexnow.py`로 `api.indexnow.org`·`searchadvisor.naver.com` 양쪽 200 접수 확인.
- **네이버**: `site:pickearly.com` 0건(12-01 확인). 서치어드바이저 소유확인 메타는 `build.py`의 `naver_verify` 값으로 들어가 있으나, 세션 풀림·자격증명 문제로 QR 재로그인이 필요합니다.

### 1-3. 애드센스

- 계정 `iloveyou0191@gmail.com`, 게시자 ID **`pub-6511220223492127`** (`ca-pub-6511220223492127`). `build.py`의 `ADSENSE`가 유일한 관리 지점이고, 빌드가 모든 페이지 `<head>` 스크립트와 `docs/ads.txt`(`google.com, pub-6511220223492127, DIRECT, f08c47fec0942fa0`)를 자동으로 넣습니다. Ads.txt는 **승인** 상태.
- 2026-11-30 심사 요청 → **2026-12-09 00:28 "주의 필요 — 가치가 별로 없는 콘텐츠"** 판정.
- 거기서 나온 운영 규칙이 **정보성 전용 모드**(2026-12-11 시작, 12-12 루틴 전환): 재심사 전까지 **제휴 링크 0 · 구매 버튼 0**인 정보성 가이드만 발행. 광고 형태·배치·재심사 시점은 성광 님 몫입니다.

### 1-4. 수익 현황

- **쿠팡 파트너스**(`iloveyou0191@gmail.com`, 등록 사이트 `0691happy.tistory.com`·`pickearly.com`): 12-04 대시보드 기준 **클릭 22 · 구매 0건(수익 0원)**. 그 뒤 수치 재확인 기록 없음.
- **알리 어필리에이트**(`portals.aliexpress.com`, `sk Choi`): `My Income` 잔액 **USD 14.11**, `Payee Name` 미입력 — 받을 외화 계좌(SWIFT) 입력은 성광 님 몫(건당 $15 수수료라 급하지 않음).

### 1-5. 자동화 상태

| 이름 | 스케줄 | 12-22 기준 |
|---|---|---|
| `📝-픽얼리-매일-2편-발행-쿠팡-알리` (제목이 "📚 픽얼리 매일 정보성 가이드 발행 (애드센스 재심사 대비)"로 바뀜) | 매일 10:00 | **일시 중지** (`action.md`에 `paused: true`, 12-22 18:53 KST) |
| `🔍-픽얼리-새-글-색인-요청` | 매일 08:30 | **유지** — 라이브 사이트맵과 `notes.md`를 대조해 새 글만 GSC 색인 요청, 새 글이 없으면 `[silent]` |
| `🔍-픽얼리-네이버-색인-확인` / `📢-픽얼리-애드센스-심사-확인` | — | 12-01 / 12-03 마지막 실행 뒤 멈춤 |

루틴을 다시 켤 때는 `scheduled-actions/📝-픽얼리-매일-2편-발행-쿠팡-알리/action.md`의 `paused: true`를 지우고, 모드(정보성 전용 vs 제품 제휴 복귀)를 성광 님 지시에 맞춰 `action.md`에 적습니다.

---

## 2. 사이트 구조·기술 스택·배포 흐름

### 2-1. 한 줄 그림

```
content/<slug>.md  ──(python3 build.py)──▶  docs/  ──(git push origin main)──▶  Cloudflare Pages
(글 1편 = md 1개)                        정적 HTML·sitemap·feed·ads.txt·키파일        (프로젝트 pickearly-git, 빌드=python3 build.py, 출력=docs)
                                                                                   └─▶ https://pickearly.com (30초~1분)
```

### 2-2. 폴더 지도 (`happy1ch/pickearly`, `main`)

| 경로 | 내용 |
|---|---|
| `content/*.md` | **글이 사는 유일한 곳**. 파일 하나 = 글 하나. 파일명보다 프런트매터 `slug`가 주소를 정한다. |
| `build.py` | 빌더(표준 라이브러리 + 같은 저장소 `frontmatter.py`). `content/*.md`를 전부 스캔해 발행일 내림차순으로 `docs/` 생성. |
| `frontmatter.py` | YAML 프런트매터 읽기/쓰기(관리자 화면이 사용). |
| `theme/` | `style.css`, `app.js`, `admin.html`, `assets/images/`(관리자 업로드 이미지는 여기 커밋 → 빌드가 `docs/assets/images/`로 복사). |
| `functions/api/` | Cloudflare Pages Functions — `/api/auth`·`/api/posts`·`/api/upload` (관리자 화면용). |
| `scripts/indexnow.py` | 새 글 주소를 IndexNow(Bing·네이버)에 제출. |
| `docs/` | **배포 산출물**(직접 손으로 고치지 않는다). `articles/<slug>.html` 60개, `assets/images/` 271개(34MB), `assets/og/` 61개(4.2MB), `sitemap.xml`·`feed.xml`·`robots.txt`·`ads.txt`·`_headers`·`445fb28ba1d30089cc618ee56c565be2.txt`·`admin/index.html`. |
| `gen_guides_YYYYMMDD.py`, `gen_*.py` | 도해·썸네일·OG를 만든 파이썬 스크립트(PIL). **날짜별로 저장소 루트에 커밋해 재현 가능하게 남긴다**(2026-12-22까지 `gen_guides_1211.py` ~ `gen_guides_1222.py`). |
| `README.md` | 최초 구축 시점의 전체 설명서(관리자 모드·API·애드센스·IndexNow 설정). 이 문서와 함께 읽으면 좋다. |
| `HANDOVER.md` | 이 문서. 루트에 있어도 `build.py`는 읽지 않는다(아래 2-3). |

### 2-3. `build.py`가 읽는 것 / 읽지 않는 것 (중요)

- `CONTENT = <repo>/content` — **`content/` 안의 `*.md`만** 글 후보로 읽습니다(`os.listdir(CONTENT)`). 루트의 `README.md`·`HANDOVER.md` 같은 `.md`는 글으로 오인되지 않습니다(`python3 build.py` 실행으로 확인).
- 출력은 항상 `docs/`. `content/`에서 사라진 글의 `docs/articles/*.html`은 빌드가 지웁니다(`clean_stale_articles`). `docs/assets/images/`의 기존 파일은 건드리지 않습니다.
- 빌드가 매번 다시 만드는 것: 고정 페이지 5개(`index`·`articles`·`about`·`privacy`·`404`), 각 글 HTML, `docs/admin/index.html`, `_headers`, `sitemap.xml`, `robots.txt`, `feed.xml`, `ads.txt`, IndexNow 키 파일.
- 빌드가 복사하는 것: `theme/style.css` → `docs/assets/style.css`, `theme/app.js` → `docs/assets/app.js`, `theme/assets/images/**` → `docs/assets/images/**`.
- CSS·JS를 고치면 `build.py`의 `ASSET_VER`(현재 `"20261211"`)를 올려 `?v=` 캐시를 깹니다(Cloudflare 캐시 4시간).
- 글을 넣을 때 grep 팁: 새 글에서 `link.coupang`·`s.click.aliexpress`가 0건인지 라이브 HTML에서 확인하면 정보성 모드 위반을 바로 잡습니다.

### 2-4. 도메인·호스팅·계정

- 도메인 `pickearly.com`: Cloudflare Registrar, $11.17/년, 등록 2026-11-25, **만료 2027-11-25**. `www.pickearly.com`·`pickearly.pages.dev`도 200.
- 호스팅: Cloudflare Pages 프로젝트 **`pickearly-git`**(Git 연동, `main`, 빌드 `python3 build.py`, 출력 `docs`, 프리셋 None). 최초 Direct Upload 프로젝트 `pickearly`에서 옮긴 뒤 지금은 Git 연동이 본체.
- Cloudflare Pages 환경변수: `ADMIN_PASSWORD`(성광 님이 직접 설정), `GITHUB_TOKEN`(fine-grained PAT **`pickearly-cloudflare-admin`**, `happy1ch/pickearly` Contents Read/Write, **만료 2027-11-25**), `GITHUB_REPO`=`happy1ch/pickearly`(기본값), `GITHUB_BRANCH`=`main`(기본값), 선택 `SESSION_SECRET`·`DEPLOY_HOOK_URL`.
- `/admin`(https://pickearly.com/admin): 비밀번호 하나로 로그인, 글 생성·수정·발행·초안·이미지 업로드. `robots.txt` Disallow `/admin`, `_headers`로 `X-Robots-Tag: noindex, nofollow`.
- API 점검: `https://pickearly.com/api/posts`가 `{"ok":false,"error":"UNAUTHORIZED"}`를 주면 Functions가 살아 있다는 뜻.

### 2-5. 고정 상수 (`build.py` 상단, 유일한 관리 지점)

| 상수 | 값 |
|---|---|
| `SITE["url"]` | `https://pickearly.com` |
| `SITE["naver_verify"]` | `62c134f9f35274486d6aafe568e36546e251930f` (네이버 소유확인 메타) |
| `ADSENSE` | `ca-pub-6511220223492127` / `pub-6511220223492127` / ads.txt 한 줄 |
| `GA4_ID` | **`G-CYHNJCFCG5`** (Google Analytics 4) |
| `CLARITY_ID` | **`zlhow5e2j4`** (Microsoft Clarity) |
| `INDEXNOW["key"]` | `445fb28ba1d30089cc618ee56c565be2` → 빌드가 `docs/<key>.txt` 자동 생성, 라이브 `https://pickearly.com/445fb28ba1d30089cc618ee56c565be2.txt` 200 |
| `INDEXNOW["endpoints"]` | `https://api.indexnow.org/indexnow`, `https://searchadvisor.naver.com/indexnow` |
| `CONTACT_EMAIL` | `iloveyou0191@gmail.com` (privacy 문의 주소) |
| `CATS` | `coupang`(라벨 "AI 스마트 가전", vendor 쿠팡) · `ali`("AI 아이디어 기기", 알리) · `guide`("구매 가이드", 픽얼리) |

Cloudflare Web Analytics는 '자동 설정'으로 켜져 있어 HTML에 비콘이 자동 삽입됩니다.

### 2-6. 주소·링크 규칙

- Cloudflare Pages가 `.html` 주소를 확장자 없는 주소로 308 정규화합니다. 그래서 본문·canonical·sitemap·feed의 주소는 모두 확장자 없이: `https://pickearly.com/articles/<slug>`, `/articles`, `/about`, `/privacy`.
- 본문 내부 링크도 확장자 없이: `[에디파이어 EvoBuds](/articles/edifier-evobuds-ai-translator)`.
- 이미지 경로: 본문에는 **파일 이름만** `![설명](bt-fig-bitrate.png)` — 빌드가 `../assets/images/<파일명>`으로 바꾼다. 프런트매터 `thumb`/`og`는 `assets/images/…`, `assets/og/…` 형태.

---

## 3. 지금까지 글을 쓴 두 가지 형식

### 3-0. 프런트매터 공통 규칙 (`build.py` `FM_ORDER`·`REQUIRED`)

- 필수: `slug`, `cat`, `title`, `excerpt`, `date`. `cat`은 `coupang` / `ali` / `guide` 중 하나.
- `slug`: `^[a-z0-9][a-z0-9-]*$` (영소문자·숫자·하이픈). 주소 `/articles/<slug>`가 된다.
- 권장 키 순서: `slug, cat, title, short_title, excerpt, date, updated, thumb, thumb_alt, og, tags, disclosure, notice, notice_label, quick_name, quick_price, quick_meta, quick_url, quick_cta, quick_note, takeaways, takeaways_title, collapse_notes, featured, order, draft, spec, links`.
- `updated`가 없으면 `date`로 채워진다. 기존 글을 고치면 `updated`를 그날 날짜로 올린다(sitemap lastmod·JSON-LD dateModified에 반영).
- `tags`는 YAML 리스트. `takeaways`·`collapse_notes`는 리스트(안에 `<b>…</b>` HTML 허용 — 요약 불릿에서 강조용으로 씀).
- `draft: true`면 사이트에서 제외. `featured: true`면 홈 '이번 호 커버' 우선. `order`는 같은 날짜 안 순서(큰 값이 먼저).
- `takeaways_title` 기본값은 "지금 사면 유리한 3가지 이유" — 정보성 가이드는 **"이 글에서 먼저 확인할 세 가지"**로 바꿔 쓴다.
- 본문 Markdown이 지원하는 것: `#`(H1, 헤드에 안 보이고 본문 제목으로만) / `##`(H2, 자동 목차 `sec-N`) / `###`·`####` / `|표|` / `> 인용` / `- 목록`·`1. 목록` / `![그림](파일명)` / `👉 **[버튼문구](링크)**` / `**굵게**`·`*기울임*` / 링크. `### 태그`가 나오면 거기부터는 본문이 아니다. `*한 줄*`만 있는 문단은 `dateline`(작은 날짜·기준 줄)으로 렌더링된다.
- `[발행 메모]`·`발행 전 확인용 메모`가 들어간 HTML 주석 블록은 빌드가 잘라낸다(원고 내부 메모용).

---

### 3-A. 순수 정보성 가이드 — `cat: guide` (현재 모드, 2026-12-22 기준 22편)

**규칙(지킬 것)**

1. **제휴 링크 0건. 구매 CTA 0건. `quick_*` 생략. `disclosure` 대신 `notice_label`·`notice`.** `quick_name`·`quick_url`이 없으므로 상단 제품 카드(`quick-card`)와 `👉` 버튼이 그려지지 않는다. 고지 박스는 `notice notice--info`(정보 안내) 스타일로 바뀐다.
2. **수치는 실제 출처로 검증한 값만.** 제조사 스펙·매뉴얼, 규격 문서(Bluetooth SIG·HDMI LA·VESA·SD Association 등), 정부·공공기관(국토교통부·관세청·한전·소비자원·한국교통안전공단 등), Apple/삼성/LG 공식 지원 문서를 직접 조회. 확인되지 않으면 추측하지 말고 "확인된 자료 없음"으로 쓰거나 뺀다.
3. **픽얼리가 계산한 값은 계산임을 밝힌다.** 예: "픽얼리 계산" 한 줄을 표 아래·참고 자료에 명시. 요금은 실제 요금표(한전 주택용 저압 등)로 "마지막 1kWh 단가" 방식 등을 쓴다.
4. **구성**: H1 → `*기준일 … 출처 … 이 글에는 제휴 링크가 없습니다.*` dateline → 문제 제기 도입 2~3문단(기존 글 내부 링크 포함) → 자체 도해 3~4장 → `## 1. 한눈에 — 비교표` → 개념·계산·절차·체크리스트 8~10장 → `## N. 자주 묻는 질문` → `## N+1. 참고 자료 (YYYY년 M월 D일 확인)`(출처 이름·문서명·날짜·수치·URL, 마지막 불릿 "픽얼리 확인 자료 —" 내부 링크) → `※` 면책 한 줄 → `---` → `### 태그` 블록(끝에 `#픽얼리가이드`).
5. **내부 링크는 양방향.** 새 글 → 기존 글 3~6곳(관련 제품 글 + 관련 가이드), 기존 글 → 새 글(고친 기존 글의 `updated`를 그날 날짜로 갱신). 빌드의 '이어서 읽기'(최신 글 1편)가 바뀌면서 전 글 HTML이 다시 쓰인다.
6. 표·체크리스트·계산 예시를 충실히. 5열 이상 표는 CSS 이슈가 있어 가능하면 4열 이하로 나눈다.

**(복붙용) 정보성 가이드 템플릿**

```markdown
---
slug: <영소문자-하이픈-슬러그>
cat: guide
title: "<핵심 질문 + 숫자/기준 — 30자 안팎>"
short_title: |
  짧은 제목 1줄 (홈 커버용)
  짧은 제목 2줄
  짧은 제목 3줄
excerpt: "<1~2문장. 무엇을 어떤 공식 수치로 답했는지. … 제휴 링크 없는 가이드입니다.>"
date: 2026-12-23
updated: 2026-12-23
thumb: assets/images/thumb-<약어>.png
thumb_alt: "<제목> (픽얼리 구매 가이드)"
og: assets/og/og-<약어>.png
tags:
  - "<핵심 키워드 8~11개>"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 23일이고, <1차 출처 목록>을 확인해 정리했습니다. <기기·버전에 따라 다를 수 있다는 한 줄>"
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "① 핵심 결론 — 공식 수치와 출처를 함께, <b>강조</b> 사용"
  - "② 두 번째 결론 — 숫자 계산 결과, <b>강조</b>"
  - "③ 흔한 오해와 정정 — <b>강조</b>"
featured: false
order: 0
draft: false
---

# <제목>

*기준일 2026년 12월 23일. <공식 출처 목록>의 공식 자료를 확인해 정리했습니다. 픽얼리 계산값은 그 계산임을 본문에 밝혔습니다. 이 글에는 제휴 링크가 없습니다.*

<독자가 실제로 겪는 상황 1~2문장.>

<개념·원리 1문단. 이 글에서 정리할 세 가지 ① ② ③. 관련 글 링크 1~2개 — [글 제목](/articles/<slug>).>

![도해 1 설명 — 핵심 숫자 (도해 = 픽얼리)](<약어>-fig-01.png)

## 1. 한눈에 — <비교표 제목>

| 항목 | 값 | 비고 |
|---|---|---|
| … | … | … |

## 2. <원리·배경>

![도해 2 설명 (도해 = 픽얼리)](<약어>-fig-02.png)

## 3. <세부 1> … ### 3-1. …

## N. 계산 예시 — <한국어 제목>

<공식 수치 → 계산 → 결과. "이 계산은 픽얼리 계산입니다.">

![도해 3 설명 (도해 = 픽얼리)](<약어>-fig-03.png)

## N+1. 체크리스트 — <고르기·점검>

- [ ] …

## N+2. 자주 묻는 질문

**Q. …?**
…

## N+3. 참고 자료 (2026년 12월 23일 확인)

- <기관/회사>, <문서명> (<날짜>) — <인용 수치> — https://…
- 픽얼리 확인 자료 — [<기존 글 제목>](/articles/<slug>), [<기존 가이드>](/articles/<slug>)

※ 이 글은 일반 정보이며 <보증하지 않는 범위>. <기준·버전에 따라 달라질 수 있다는 한 줄>.

---

### 태그
#태그1 #태그2 #태그3 … #픽얼리가이드
```

---

### 3-B. 제품 제휴 글 — `cat: coupang` / `cat: ali` (애드센스 승인 후 복귀용, 2026-12-22 기준 38편)

**규칙(지킬 것)**

1. **제목 25~33자, 핵심 장점 + 실제 가격/용도만.** 단점·예외(`KC 없음`, `코드 끝남`)는 제목에서 빼고 본문 후반 '구매 전 꼭 확인할 점'으로 옮긴다. 예: 「트롬 건조기 10kg 85만 원, 겨울 빨래 끝」.
2. **첫 요약 불릿은 "지금 사면 유리한 3가지 이유"** — ① 지금 값이 유리한 이유(미끼 옵션·배송비까지 걸러낸 실제 구매가) ② 다른 제품 대비 가성비(같은 날 본 경쟁 모델 값 포함) ③ 실제 구매평(상품평 수·평점·판매량). `takeaways_title`은 기본값 그대로.
3. **상단 제품 카드 `quick_*` 6종** — `quick_name`, `quick_price`, `quick_meta`, `quick_url`(제휴 링크), `quick_cta`, `quick_note`. `quick_name`과 `quick_url`이 둘 다 있어야 카드가 그려진다. 버튼 색은 플랫폼 자동: **쿠팡 코발트 블루 `#2547d8`**(`theme/style.css` `--buy-coupang`), **알리 코랄 레드 `#f53d1f`**(`--buy-ali`). 기본 CTA 문구는 "쿠팡에서 현재가 보기" / "알리에서 실제 가격 보기", 기본 노트는 "제휴 링크 · 구매 가격은 동일합니다".
4. **제휴 고지**: 프런트매터 `disclosure`에 고지 문구, 본문 H1 아래 첫 블록에 같은 취지의 `>` 인용(빌드가 첫 고지 인용은 상단 고지 박스로 대체). 고지 박스 라벨 기본은 "제휴 고지".
5. **본문 전반부는 장점이 먼저 설득되게**: 1장 지금 값의 구조(판매자 표시 정가 → 쿠팡이 정한 판매가 → 와우/회원가 → 카드 즉시할인 계산) → 2장 스펙 → 3장 같은 값대 경쟁 모델 비교 → 4장 상품평·판매량 → 5~6장 `구매 전 확인 ①·②`(설치·인증·등급 엇갈림·표기 비어 있음 등) → 7장 맞는 사람/맞지 않는 사람 → 8장 구매 링크(링크 목록 + `> 링크 검증 메모`) → `## 마치며` → `## 참고 자료` → 태그.
6. **구매 버튼은 `👉` 줄로.** `👉 **[버튼문구](제휴링크)** · 설명` — 이 링크가 `quick_url`과 같으면 글 끝의 **큰 버튼(`cta-buy`)**, 다른 대안 링크는 **작은 외곽선 버튼(`cta-alt`)**. 제휴 링크는 `rel="noopener sponsored nofollow"` 자동.
7. **가격 검증·거품 걸러내기(사이트 존재 이유)**: 알리 목록 최저가가 본체가 아닌 옵션(3MP vs 5MP, EU 플러그 vs KR, 65W vs 100W 등)인 경우를 걸러 실제 구매가를 적는다. 쿠팡은 판매자 표시 정가·쿠팡 판매가·와우가·카드 할인·적립·설치 조건을 구분해 쓴다. 확인 못 한 값(리뷰 원문·에너지등급·KC 인증번호·A/S)·페이지가 막힌 사실은 글에 명시한다.
8. **쿠팡 자가구매 금지(쿠팡 파트너스 약관 제8조)** — 본인·가족 링크로 산 구매는 수익 제외·제재 대상. 링크 동작 확인은 302 리다이렉트의 **상품 ID 대조**로 한다(구매하지 않음). 쿠팡 파트너스 링크 발급 시 생성 URL의 `product%5BproductId%5D`가 내 대상 상품인지 대조(스냅숏 갱신 오배정 사례 있었음).
9. **알리 글은 `pickearly.com` 한 곳 집중**(2026-11-26 확정). SiteStripe 'Get link'가 뜨는지 먼저 확인(제휴 불가 상품은 "not eligible…" 문구가 뜬다). 직접 링크 수수료율은 그때그때 3.0~9.0%로 표시됨.
10. **쿠팡 페이지 접근 주의**: `www.coupang.com/np/search`·`/vp/products?…`가 "사용권한이 없습니다"(Ref 차단)로 막히면 ① 쿼리 파라미터를 뗀 순수 주소 `https://www.coupang.com/vp/products/<상품번호>`로 한 번 시도 ② 그래도 막히면 파트너스 '상품정보'로 값·구성을, 제조사몰로 제품 스펙·리뷰를 확인하고 한계를 글에 명시. 검색어를 연달아 던지면 차단이 길어짐(회복 약 25분).

**(복붙용) 제품 제휴 글 템플릿**

```markdown
---
slug: <영소문자-하이픈-슬러그>
cat: coupang            # 또는 ali
title: "<핵심 장점 + 실제 가격/용도, 25~33자>"
short_title: |-
  짧은 제목 1줄
  가격
  스펙 3줄
excerpt: "<정가 → 판매가(%), 구성·조건, 상품평 수, 주의점을 1~2문장에.>"
date: 2026-12-23
updated: 2026-12-23
thumb: assets/images/thumb-<약어>.png
thumb_alt: "<제품> <가격>"
og: assets/og/og-<약어>.png
tags:
  - "<제품명·모델명·키워드 10개 안팎>"
disclosure: "이 글은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 구매 가격은 동일합니다."
# ali일 때: "이 글은 알리익스프레스 어필리에이트 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 구매 가격은 동일합니다."
quick_name: "<제품 정식명 (모델명·옵션)>"
quick_price: "<가격 표기 그대로, 예: 851,740원>"
quick_meta: "<한 줄 스펙·조건>"
quick_url: "<쿠팡 link.coupang.com 단축 링크 또는 알리 s.click.aliexpress.com 링크>"
quick_cta: "쿠팡에서 현재가 보기"      # ali: "알리에서 실제 가격 보기"
quick_note: "<정가 → 판매가 (%) · 기한/조건 · 제휴 링크>"
takeaways_title: "지금 사면 유리한 3가지 이유"
takeaways:
  - "① 지금 값이 유리한 이유 — 정가 <b>…</b> → <b>…</b>(%), 쿠팡 판매가 <b>…</b>, 와우·카드 계산 …"
  - "② 다른 제품 대비 — 같은 날 본 경쟁 모델 <b>…</b>보다 <b>…</b>"
  - "③ 실제 구매평 — 상품평 <b>N건</b>·한 달 N명, 다만 <b>…</b>"
collapse_notes:
  - "링크 검증 메모"
featured: false
order: 1
draft: false
---

# <제목>

> 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 구매 가격은 동일합니다.

*가격·배송·상품평은 2026년 12월 23일 쿠팡 상품 페이지(<상품번호>)에서, 제원은 제조사 공식 스펙 표기와 사용설명서에서 확인한 값입니다. 카드·쿠폰 조건에 따라 달라집니다.*

<문제 제기 도입 2~3문단. 이 글이 어느 장에서 무엇을 다루는지 예고.>

![<제품명> (사진 = 쿠팡 상품 이미지)](<product>.jpg)

## 1. 지금 값 — <정가>이 <판매가>가 된 계산
## 2. <판매가>에 들어온 것 — <스펙>
## 3. 같은 값대에서 무엇을 살 수 있나
## 4. 만족도 — 상품평 N건, 한 달 N명
## 5. 구매 전 확인 ① — <조건>
## 6. 구매 전 확인 ② — <주의점>
## 7. 이런 사람에게 맞고, 맞지 않습니다
## 8. 구매 링크

아래 링크는 쿠팡 파트너스 제휴 링크입니다. 이 링크를 통해 구매하시면 일정액의 수수료가 발생하며, **구매 가격은 동일**합니다.

- **<제품명 · 가격>** — https://link.coupang.com/a/<단축코드>

> 링크 검증 메모(2026-12-23 HH:MM 직접 발급·확인)
>
> 단축 링크가 상품 **<상품ID>**(아이템 <아이템ID>)로 302 리다이렉트되는 것을 확인했습니다. 상품 페이지에서 <할인율>·<가격>·<배송/설치>·상품평 <N건>으로 표시됩니다.

---

## 마치며

<한 문단 요약 + 알고 사야 할 2~3가지>

👉 **[쿠팡에서 현재가 보기 — <가격>](https://link.coupang.com/a/<단축코드>)** · <한 줄 설명>

## 참고 자료 (2026년 12월 23일 확인)

- 쿠팡 상품 페이지(상품 <ID> / 아이템 <ID>): 정가 **…**, **…% · …원**, 쿠팡 판매가 **…**, 배송·설치, **상품평 N건**, 필수 표기 정보 …
- 제조사 공식 제품 페이지·사용설명서: …
- 같은 날 쿠팡 파트너스 상품 검색 '<검색어>' 표시가: …
- 제휴 링크 연결 확인: `https://link.coupang.com/a/<코드>` → 302, 상품 <ID> (2026-12-23 HH:MM)

※ 본문의 가격·배송·상품평은 <날짜> 확인 시점의 값이며, 판매처 사정과 카드·쿠폰 조건에 따라 달라집니다.

---

### 태그
#태그1 #태그2 … #픽얼리
```

---

## 4. 이미지·도해 제작 기준

### 4-1. 저장 경로와 파일 이름

| 종류 | 저장 경로 | 규격(관측값) | 본문·프런트매터 표기 |
|---|---|---|---|
| 본문 도해(정보성 가이드) | `docs/assets/images/<약어>-fig-이름.png` | 캔버스 **폭 840px**, 높이 자유(PNG), 90~150KB | `![설명 (도해 = 픽얼리)](<약어>-fig-01.png)` — **파일명만** |
| 본문 사진(제품 글) | `docs/assets/images/<제품>.jpg` | 제품 페이지 사진 등(JPEG), 예: `dryer-lg-10kg.jpg` | `![설명 (사진 = 쿠팡 상품 이미지)](dryer-lg-10kg.jpg)` |
| 썸네일 | `docs/assets/images/thumb-<약어>.png` | **1600×900** PNG, 다크 배경(`INK`), 92~147KB | `thumb: assets/images/thumb-<약어>.png` |
| OG 카드 | `docs/assets/og/og-<약어>.png` | **1200×630** PNG, `pickearly.com` 표기 포함 | `og: assets/og/og-<약어>.png` |

- 현재 배포된 이미지: `docs/assets/images/` **271개(34MB, png 220·jpg 51)**, `docs/assets/og/` **61개(4.2MB)**. 새 이미지는 `docs/assets/images/`·`docs/assets/og/`에 직접 넣어 커밋한다(관리자 화면으로 올리면 `theme/assets/images/`에 커밋되고 빌드가 복사).
- **글 한 편당 최소 3장**(정보성 가이드는 본문 도해 3~4장 + 썸네일 + OG = 5~6개 파일, 제품 글은 본문 사진·도해 2~7장(중앙값 3장) + 썸네일 + OG).
- 파일 이름은 글마다 약어(예: 12-22 블루투스 코덱 `bt-`, TV 거리 `tv-`)를 붙여 겹치지 않게. `gen_guides_YYYYMMDD.py`가 이미지 파일명·경로를 고정한다.

### 4-2. 도해 제작 방식 (파이썬 PIL — 날짜별 스크립트로 저장)

- 방식: 저장소 루트의 `gen_guides_<MMDD>.py`(예: `gen_guides_1222.py`)가 **PIL `Image`·`ImageDraw`로 도해 8장 + 썸네일 2장 + OG 2장을 한 번에 생성**한다. `python3 gen_guides_1222.py` 실행.
- 캔버스·색·글꼴(12-22 스크립트 기준):
  - 도해 `W = 840`, 좌우 여백 `M = 56`. 모바일에서 읽히도록 **글자를 크게**, 한 장에 한 메시지.
  - 팔레트: `INK (21,23,27)`, `PAPER (251,249,245)`, `ACCENT (196,52,38)`, `SUB (116,118,124)`, `LINE (204,198,186)`, `GREEN (31,95,85)`, `BLUE (40,72,112)`, `PURPLE (88,60,122)`, `GOLD (154,112,38)` 등 + 각 연한 배경.
  - 글꼴: Regular `/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf`, Bold `/workspace/downloads/effectual-calling/_work/fonts/NotoSansCJKkr-Bold.otf`(이 작업 환경 기준 경로 — 없으면 Noto Sans CJK KR 글꼴 경로를 찾아 바꿔 쓴다).
  - 공통 헬퍼: `text()`(넘침 경고 `OVERFLOW` 출력), `wrap()`/`para()`, `canvas(h, kicker, line1, line2, sub)`(헤더 반복), `brand()`(하단 브랜드·각주), `hbar()`(가로 막대), 그리고 도해별 함수(`bt_bitrate`, `bt_route`, `bt_lossless`, `bt_settings`, `tv_angle`, `tv_size`, `tv_4k`, `tv_room`), `thumb()`, `og_card()`.
  - 저장: `img.save(out, optimize=True)` — PNG 최적화. 썸네일·OG 배경은 `INK`(어두운 남색), 강조 문구는 `(240,150,130)` 계열.
- **워터마크·출처 표기**: 도해는 하단에 브랜드·픽얼리 표기, 캡션에 `(도해 = 픽얼리)`, 제품 사진은 `(사진 = 쿠팡 상품 이미지)`. 복제 방어선 중 하나다.
- 정보성 가이드 도해 주제 예(12-22): ① 코덱별 비트레이트 막대 ② 소리 경로·A2DP 협상 ③ CD/고해상도 대역폭 vs 블루투스 한계 ④ 아이폰/안드로이드 설정 경로. TV 글: ① 시야각 30°·40° ② 인치별 권장 거리 ③ 4K 픽셀 한계 ④ 거실 배치·시선 높이.
- **이미지 파일을 고친 뒤에는 빌드 없이도 되지만**(docs에 직접 있으므로), `git add docs/assets/images docs/assets/og content/<slug>.md gen_guides_<MMDD>.py`로 함께 커밋한다.
- 배포 후 확인: 본문 도해·썸네일·OG 각각 라이브 URL이 200인지(예: `https://pickearly.com/assets/images/bt-fig-bitrate.png`, `https://pickearly.com/assets/og/og-bt-codec.png`).

---

## 5. 발행 → 색인 5단계 체크리스트 (이어받는 사람·AI 실행 순서)

> 작업 위치: `pickearly/` 저장소 체크아웃. 명령은 저장소 루트에서 실행.

### 1단계 — 기존 목록·사이트맵 중복 확인

```bash
cd pickearly && git pull --ff-only origin main
ls content/                                   # 60개 *.md
curl -s https://pickearly.com/sitemap.xml | grep -o '<loc>[^<]*' | wc -l   # 64
# 주제 중복은 notes.md 표와 content/*.md의 title/tags로 확인
```

- `scheduled-actions/🔍-픽얼리-새-글-색인-요청/notes.md`의 표(60편)와 라이브 사이트맵을 대조해 새 글이 없는지, 주제가 겹치지 않는지 확인한다.
- 주제 후보: 기존 제품 글(가전·IT·스마트홈·충전기·건조기·로봇청소기·블랙박스/카플레이·오디오 등)과 자연스럽게 이어지면서 검색 수요가 높은 **실용 구매 기준·유지비·설치 체크리스트·에러코드/관리법·전기요금/소비전력 계산·직구/AS 주의사항**. 정보성 가이드 22편과 겹치지 않게.

### 2단계 — 글·이미지 작성 & 공식 출처 수치 검증

- `content/<slug>.md`를 3-A(또는 복귀 후 3-B) 템플릿으로 작성. 정보성 모드에서는 **제휴 링크·`quick_*`·`disclosure`를 넣지 않는다.**
- 모든 수치·규격·요금은 1차 출처를 직접 조회해 검증(추측 금지). 출처 누락·2차 정리 경유 값은 본문·참고 자료에 그 사실을 적는다.
- 도해·썸네일·OG 생성: `gen_guides_<MMDD>.py`를 복사해 주제에 맞게 고쳐 `python3 gen_guides_<MMDD>.py` → `docs/assets/images/`·`docs/assets/og/`에 PNG 생성.
- 기존 글 3~6편에 새 글로 가는 링크 문장을 넣고 `updated`를 그날 날짜로 갱신(양방향 내부 링크).
- 제휴 링크가 들어가는 글이면 링크 302·상품 ID를 대조(구매는 하지 않는다).

### 3단계 — `python3 build.py` 로컬 빌드 확인

```bash
cd pickearly && python3 build.py
# stderr에 '! 파일명: …' 또는 '· 상단 제품 카드 없음:' 경고가 없는지 확인.
# guide 글은 quick_* 없는 것이 정상(경고 대상에서 제외됨).
ls docs/articles | wc -l                       # 글 수(60 → 62 등)
grep -c '"videoObject"\|link.coupang' docs/articles/<slug>.html   # 정보성 글이면 0
curl -s file://... 안 되면 로컬 서버:
python3 -m http.server 8000 --directory docs   # http://localhost:8000/articles/<slug>.html 미리보기
```

- 빌드가 만든 글 HTML · `sitemap.xml` URL 수(+1) · 문서 내부 링크가 정상인지 확인.

### 4단계 — 커밋 & 푸시 → 라이브 200 확인

```bash
cd pickearly
git add content/<slug>.md docs gen_guides_<MMDD>.py   # 새 글·이미지·고친 기존 글 HTML·전 글 HTML
git commit -m "12/23 정보성 가이드 N편: <제목 요약>"
git push origin main
# 30초~1분 뒤:
curl -s -o /dev/null -w "%{http_code}\n" https://pickearly.com/articles/<slug>
curl -s -o /dev/null -w "%{http_code}\n" https://pickearly.com/assets/images/<fig>.png
curl -s -o /dev/null -w "%{http_code}\n" https://pickearly.com/assets/og/og-<약어>.png
curl -s -o /dev/null -w "%{http_code}\n" https://pickearly.com/445fb28ba1d30089cc618ee56c565be2.txt
curl -s https://pickearly.com/articles/<slug> | grep -c "link.coupang\|s.click.aliexpress"   # 정보성 글이면 0
curl -s https://pickearly.com/sitemap.xml | grep -c "<loc>"                                 # 64 → 66
```

- 빌드·배포는 Cloudflare Pages가 push에서 자동으로 한다(빌드 로그는 Cloudflare 대시보드 → Workers & Pages → `pickearly-git`).

### 5단계 — IndexNow + 구글 서치 콘솔 색인 요청 & `notes.md` 갱신

```bash
cd pickearly
python3 scripts/indexnow.py                   # 오늘 발행 글 + 홈 → api.indexnow.org·searchadvisor 200/202 확인
# 특정 글만: python3 scripts/indexnow.py --slug <slug>
# (키 파일이 200인지 먼저 확인해서 배포 전이면 멈춘다. 밀린 날: --days 2)
```

- **구글 서치 콘솔**(`sc-domain:pickearly.com`, 계정 `iloveyou0191@gmail.com`) → URL 검사에 `https://pickearly.com/articles/<slug>` 입력 → 상태 확인 → **색인 생성 요청** → "색인 생성 요청됨 / URL이 우선순위 크롤링 대기열에 추가되었습니다" 창이 뜬 것을 확인(이 창이 접수 증빙). 이미 "URL이 Google에 등록되어 있음"이면 요청하지 않고 색인됨으로 기록.
- 하루 할당량(약 6건 추정)에 걸리면 그 자리에서 멈추고 `notes.md`에 "할당량 초과(다음 날)"로 남긴다(08:30 루틴이 이어받는다).
- **사이트맵 재제출**: 서치 콘솔 사이트맵에 **전체 주소** `https://pickearly.com/sitemap.xml`을 넣는다(도메인 속성에서는 `sitemap.xml`만 넣으면 거부). 마지막 제출본의 '발견된 페이지'가 실제 URL 수보다 적으면 같은 주소를 다시 제출하고, 제출/읽음 날짜·"성공·발견된 페이지 N"을 확인한다.
- **`notes.md` 갱신**: 표에 새 줄(`| /articles/<slug> | 2026-12-23 | **2026-12-23** | 크롤 이력 없음(… 확인) → **요청 접수(대기열 추가 확인)** **(정보성 가이드·제휴 링크 0)** |`), 머리말의 마지막 갱신 줄, '현재 총 N편(제품 38 + 정보성 M)'·미요청 수, '남은 일'의 사이트맵 수치, '메모'에 실행 기록(커밋 해시·제목·도해 수·HTTP 200·IndexNow·GSC·페이지 보고서 수치·출처 확인 범위)을 남긴다.
- 네이버 서치어드바이저가 다시 로그인되어 있으면 웹 페이지 수집 요청도 함께(현재는 세션 만료로 막혀 있음— 6장 참고).

---

## 6. 남은 과제·주의사항 (피클이 못 끝낸 것)

1. **애드센스 재심사 시점 판단(성광 님 몫)**: 12-09 "가치가 별로 없는 콘텐츠" 판정 뒤 정보성 가이드 22편을 쌓았지만, 아직 제품 제휴 글 38편 > 정보성 22편이고 GSC '크롤링됨–색인 안 됨'이 43건·색인 22개(26.12.18 보고서)라 바로 재심사하면 또 떨어질 위험이 있다. 정보성 글을 더 쌓고 색인이 넘어오는지 본 뒤 결정. 광고 형태·배치도 성광 님 몫.
2. **네이버**: `site:pickearly.com` 0건. 서치어드바이저 `행복지기` 세션 풀림·`ihdream815` 자격증명 없음 → **QR 재로그인 필요**. 대안 '징검다리 전략': 네이버 블로그에는 제휴 링크 없이 요약·비교만 두고 `pickearly.com` 링크 1개로 넘긴다(테크노마드 원고 2편 전달됨 — 발행은 성광 님 몫).
3. **알리 정산**: `Payee Name` 미입력 — 받을 외화 계좌(SWIFT) 입력은 성광 님 몫(잔액 USD 14.11).
4. **저장소 공개/비공개**: `happy1ch/pickearly`는 지금 공개(PUBLIC). 복제 방어 4가지(검색 선점·이미지 워터마크·우클릭 방지·저장소 비공개) 중 비공개 전환 여부는 Cloudflare Pages 연동 영향 확인 후 성광 님 결정 대기.
5. **만료·갱신 알림**: GitHub PAT `pickearly-cloudflare-admin` 만료 **2027-11-25**, 도메인 `pickearly.com` 만료 **2027-11-25**(Cloudflare Registrar, $11.17/년). 만료 전 갱신 필요.
6. **서치 콘솔**: 읽지 않은 메시지 4건은 범위 밖이라 열지 않음(미확인). 페이지 보고서는 마지막 업데이트 26.12.18 — 다음 갱신 때 12-13~22 가이드의 색인 전환을 확인.
7. **로컬 정리**: `pickearly/`에 미추적 괄호 디렉터리 `{content,theme,docs`(내부 `articles,docs`, 11-25 생성)가 남아 있음 — 저장소 밖 정리 대상. 네이버 볼트 비밀번호 정정 건도 남아 있음(값은 여기 적지 않음).
8. **콘텐츠 잔무(제품 글 복귀 시)**: COLMI R09 링크는 재고 1개라 품절 시 ₩30,682 리스팅으로 교체; 삼성 비스포크 AI 콤보 글 대표 상품을 20kg `WD90H25BHW`로 교체할지 결정 대기; 5열 이상 표 공통 CSS 유지 여부.
9. **GA4 보관 기간** 기본 2개월 → 14개월 연장 여부 결정 대기.
10. **복귀 조건**: 애드센스 승인 뒤 성광 님이 전환을 지시하면 `action.md`를 '쿠팡 1편 + 알리 1편' 모드로 되돌린다. 그때까지 새 글은 **제휴 링크 0인 정보성 가이드만**.

---

## 7. 이어받는 AI에게 바로 붙여넣을 한 줄 인수인계 프롬프트

다른 AI(클로드·제미나이 등)에게 주제를 맡기거나 발행을 이어받게 할 때, 아래 한 줄을 그대로 붙여넣고 이어서 주제·요청을 적습니다.

```text
너는 pickearly.com(픽얼리) 발행 담당자다. 먼저 GitHub happy1ch/pickearly 루트의 HANDOVER.md를 끝까지 읽고 그 규칙을 지켜라 — 지금은 애드센스 재심사 대비로 정보성 가이드(cat: guide)만, 제휴 링크·구매 버튼·quick_* 없이, 모든 수치는 1차 출처로 검증하고 계산값은 "픽얼리 계산"임을 밝히며, 도해 3~4장(840px·PIL 파이썬 스크립트)·썸네일 1600×900·OG 1200×630을 만들고, 기존 글과 양방향 내부 링크를 건 뒤 content/<slug>.md에 저장하라. 빌드·배포·색인은 python3 build.py → git commit·push origin main(커밋 메시지 "M/D 정보성 가이드 N편: …") → 라이브 200 확인 → python3 scripts/indexnow.py → 구글 서치 콘솔 sc-domain:pickearly.com 색인 생성 요청 → scheduled-actions/🔍-픽얼리-새-글-색인-요청/notes.md 갱신 순서다. 발행 전에 notes.md와 sitemap.xml으로 주제 중복을 확인하고, 쿠팡 자가구매 금지(약관 제8조)와 제휴 금지 모드를 절대 어기지 마라.
```

---

## 부록 — 자주 쓰는 명령·경로 빠른 참조

| 할 일 | 명령·경로 |
|---|---|
| 빌드 | `cd pickearly && python3 build.py` |
| 로컬 미리보기 | `python3 -m http.server 8000 --directory docs` → `http://localhost:8000/articles/<slug>.html` |
| IndexNow | `python3 scripts/indexnow.py [--slug <slug>] [--days 2] [--dry-run] [--endpoint naver\|bing\|both]` |
| 라이브 확인 | `curl -s -o /dev/null -w "%{http_code}" https://pickearly.com/articles/<slug>` |
| 사이트맵 | https://pickearly.com/sitemap.xml · 서치 콘솔에 `https://pickearly.com/sitemap.xml` 전체 주소로 제출 |
| IndexNow 키 파일 | `https://pickearly.com/445fb28ba1d30089cc618ee56c565be2.txt` |
| 관리자 | https://pickearly.com/admin (비밀번호는 Cloudflare 환경변수 `ADMIN_PASSWORD`) |
| 발행 목록·색인 표 | `scheduled-actions/🔍-픽얼리-새-글-색인-요청/notes.md` |
| 자동 발행 루틴 정의 | `scheduled-actions/📝-픽얼리-매일-2편-발행-쿠팡-알리/action.md` (`paused: true`) |
| 색인 점검 루틴 정의 | `scheduled-actions/🔍-픽얼리-새-글-색인-요청/action.md` |
| 운영 기록 | `memory/topics/affiliate-blogs/TOPIC.md`, `memory/topics/affiliate-blogs/docs/pickearly-site.md` |
| 저장소 설명서 | `README.md` (관리자 모드·API·애드센스·IndexNow 최초 설정) |

— 작성: 2026-12-22, 피클(픽얼리 편집부). 이 문서는 `happy1ch/pickearly` `main` 루트와 구글 드라이브 `피클 우편함`(`pickearly_인수인계_가이드.md`)에 같은 내용으로 둡니다.
