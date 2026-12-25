---
slug: ssd-nvme-buying-guide
cat: guide
title: "SSD 고르는 법 — PCIe 4.0·5.0·TLC·QLC·TBW·DRAM"
short_title: |
  SSD 고르는 법
  PCIe 4.0·5.0, TLC와 QLC
  TBW·DRAM·M.2 키 읽기
excerpt: "SSD 성능은 '최대 7,450MB/s' 한 줄로 정해지지 않습니다. SATA 6Gb/s(SATA SSD 560MB/s)와 PCIe 3.0·4.0·5.0 x4의 이론 대역폭(3.94·7.88·15.75GB/s), 삼성 990 PRO(7,450MB/s·600~2,400TBW)와 9100 PRO(14,800MB/s·600~4,800TBW), QLC 크루셜 P3 Plus(1TB 220TBW)의 공식 스펙을 비교했습니다. M.2 2280·2230 크기와 M·B+M 키, TLC·QLC와 DRAM·HMB, SLC 캐시가 차면 쓰기 속도가 떨어지는 이유, TBW를 하루 쓰기량으로 환산하는 계산, PS5가 요구하는 PCIe 4.0·5,500MB/s 조건까지 정리한 제휴 링크 없는 가이드입니다."
date: 2026-12-23
updated: 2026-12-25
thumb: assets/images/thumb-ssd.png
thumb_alt: "SSD 고르는 법 — PCIe 4.0·5.0·TLC·QLC·TBW·DRAM (픽얼리 구매 가이드)"
og: assets/og/og-ssd.png
tags:
  - "SSD 고르는 법"
  - "NVMe SSD"
  - "PCIe 4.0"
  - "PCIe 5.0"
  - "TBW"
  - "TLC QLC 차이"
  - "DRAM HMB"
  - "M.2 2280"
  - "SLC 캐시"
  - "PS5 SSD"
  - "990 PRO 9100 PRO"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 23일이고, 삼성전자 SSD 데이터시트(990 PRO·9100 PRO·870 EVO·970 EVO Plus)와 삼성전자 보증 문서, Crucial P3 Plus 제품 자료, PCI-SIG·JEDEC·Kingston 문서, Sony PlayStation M.2 SSD 요구 사양을 확인해 정리했습니다. 실제 성능과 호환성은 메인보드·펌웨어·사용 환경에 따라 달라질 수 있습니다."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "SSD 속도의 천장은 <b>인터페이스</b>가 정합니다. SATA SSD는 약 <b>560MB/s</b>가 한계이고, NVMe는 PCIe 3.0 x4 3.94GB/s·4.0 x4 7.88GB/s·5.0 x4 15.75GB/s까지 열립니다. 990 PRO 7,450MB/s는 PCIe 4.0 대역폭의 약 <b>94.6%</b>입니다."
  - "스펙 표에서는 <b>NAND(TLC·QLC)·DRAM·TBW</b>를 함께 봅니다. 990 PRO 1TB는 TLC·1GB DRAM·600TBW, Crucial P3 Plus 1TB는 QLC·DRAM 없음(HMB)·220TBW로 같은 1TB라도 성격이 다릅니다."
  - "‘최대 속도’는 캐시가 빈 순간의 숫자입니다. 9100 PRO의 SLC 캐시는 1TB 114GB·2TB 226GB·4TB 442GB이고, 이를 넘는 큰 쓰기나 QLC는 속도가 크게 떨어집니다. PS5용은 <b>PCIe 4.0 x4·5,500MB/s 이상·방열 구조</b>가 조건입니다."
featured: false
order: 1
draft: false
---

# SSD 고르는 법 — PCIe 4.0·5.0·TLC·QLC·TBW·DRAM

*기준일 2026년 12월 23일. 삼성전자 SSD 데이터시트와 보증 문서, Crucial 제품 자료, PCI-SIG·JEDEC·Kingston 문서, Sony PlayStation 요구 사양을 확인해 정리했습니다. 픽얼리 계산값은 그 계산임을 본문에 밝혔습니다. 이 글에는 제휴 링크가 없습니다.*

SSD를 사려고 상품 페이지를 열면 맨 위에 **"최대 7,450MB/s"** 같은 숫자가 먼저 보입니다. 그런데 같은 7,450MB/s 드라이브를 오래된 노트북에 달면 3,500MB/s 근처에서 멈추고, 중고로 싸게 나온 1TB는 같은 용량의 프리미엄 제품보다 쓰기 보장량(TBW)이 3분의 1도 안 되는 경우가 있습니다. SSD는 **속도 숫자 하나가 아니라 슬롯·인터페이스·NAND·캐시·보증이 함께 정합니다.**

이 글은 세 가지 순서로 씁니다. ① SATA·PCIe 3.0·4.0·5.0의 속도 천장이 어디인지, ② 스펙 표의 M.2 키·TLC·QLC·DRAM·TBW가 무슨 뜻인지, ③ 내 기기(PC·노트북·PS5)에 맞는지 확인하는 순서. 작은 저장장치를 고르는 기준은 [블랙박스·홈캠 microSD 고르는 법](/articles/dashcam-microsd-speed-endurance-guide)에, 중고 PC에 들어가는 저장장치는 [GMKtec G3S 미니PC](/articles/gmktec-g3s-mini-pc)와 [LG 그램 AI 16](/articles/lg-gram-ai-16-16zb90s) 글에서 실제 제품을 볼 수 있습니다. 램(DDR4·DDR5·LPDDR5X)의 세대·핀 수·듀얼채널은 [노트북·PC 램 고르는 법](/articles/ram-ddr4-ddr5-lpddr5x-upgrade-guide)에 따로 정리했습니다.

![SSD 인터페이스별 속도 천장 — SATA 560MB/s에서 PCIe 5.0 14,800MB/s까지 (도해 = 픽얼리)](ssd-fig-speed.png)

## 1. 한눈에 — 인터페이스별 속도 천장

SSD가 데이터를 주고받는 통로를 **인터페이스**라고 합니다. SATA와 PCIe 세대가 다르면, 드라이브가 아무리 좋아도 그 통로의 한계까지만 나옵니다.

| 인터페이스 | 이론 대역폭 (x4·단방향) | 공식 대표 속도 | 비고 |
|---|---|---|---|
| SATA 6Gb/s | 600MB/s (8b/10b 뒤) | 870 EVO **560/530MB/s** | 2.5인치·M.2 SATA, SATA III 한계 |
| PCIe 3.0 x4 | 3.94GB/s | 970 EVO Plus **3,500MB/s** | 2019년 전후 NVMe 대표값 |
| PCIe 4.0 x4 | 7.88GB/s | 990 PRO **7,450/6,900MB/s** | 현재 대중적 고속 표준 |
| PCIe 5.0 x4 | 15.75GB/s | 9100 PRO **14,800/13,400MB/s** | 발열·가격·호스트 지원 필요 |

PCIe 3.0·4.0·5.0은 각각 레인당 8·16·32 GT/s이고 모두 128b/130b 부호화를 씁니다. 4개 레인(x4)의 실효 대역폭은 **GT/s × 128/130 ÷ 8 × 4**로 계산해 3.94·7.88·15.75GB/s가 됩니다(픽얼리 계산). 삼성전자가 보도자료에서 "PCIe 4.0의 이론 최대 순차 읽기 8,000MB/s"라고 반올림해 적은 값과 같은 계산입니다.

대표 드라이브의 효율은 이렇게 나옵니다.

- **990 PRO**: 7,450 ÷ 7,877 = **94.6%** (PCIe 4.0 x4 이론값 대비, 픽얼리 계산)
- **9100 PRO**: 14,800 ÷ 15,754 = **93.9%** (PCIe 5.0 x4 이론값 대비, 픽얼리 계산)
- **870 EVO**: 560 ÷ 600 = **93.3%** (SATA 6Gb/s 8b/10b 뒤 이론값 대비, 픽얼리 계산)

즉 1등급 드라이브들은 이미 인터페이스 한계의 93~95%를 쓰고 있습니다. **한 세대 높은 인터페이스가 아니면 '최대 속도'가 두 배가 되는 일은 없습니다.**

## 2. SATA·NVMe·PCIe 세대 — 어디서 병목이 생기나

### 2-1. SATA와 NVMe

- **SATA SSD**는 하드디스크와 같은 SATA 통로를 씁니다. 삼성은 870 EVO가 "SATA 인터페이스 한계인 560/530MB/s"를 낸다고 적습니다. 2.5인치형과 M.2 SATA형 두 가지 모양이 있습니다.
- **NVMe SSD**는 PCIe 레인으로 CPU와 직접 이야기하는 방식입니다. KingSton은 "NVMe M.2 SSD는 PCIe 버스를 이용해 이론상 SATA(6Gbps)보다 훨씬 빠르다"고 정리합니다.

같은 M.2 모양이라도 **M.2는 모양(폼팩터)이고 NVMe는 인터페이스**입니다. 상품 이름에 "M.2 SSD"만 적혀 있으면 SATA일 수도 있다는 점을 먼저 확인하십시오.

### 2-2. PCIe 세대와 호환

PCIe는 상위·하위 세대끼리 호환됩니다. 삼성 데이터시트는 **990 PRO가 PCIe 3.0과 호환**, **9100 PRO가 PCIe 4.0 x4·3.0 x4와 호환**된다고 적습니다. 다만 낮은 세대 슬롯에 꽂으면 그 세대의 대역폭까지만 나옵니다. PCIe 5.0 드라이브를 PCIe 4.0 슬롯에 꽂으면 이론 7.88GB/s, 곧 990 PRO 수준으로 내려갑니다.

![M.2 크기와 키 — 2230·2242·2260·2280·22110, M 키와 B+M 키 (도해 = 픽얼리)](ssd-fig-m2.png)

## 3. M.2 크기와 키 — 물리적으로 맞는지 먼저

### 3-1. 크기 — 숫자는 폭 22mm × 길이(mm)

Kingston은 M.2 SSD 크기를 2230·2242·2260·2280·22110으로 정리합니다. 앞 두 자리 22는 폭 22mm, 뒤는 길이 30·42·60·80·110mm입니다.

| 크기 | 길이 | 주로 쓰는 곳 |
|---|---|---|
| 2230 | 30mm | 핸드헬드 게이밍기·초소형 태블릿·일부 노트북 |
| 2242 | 42mm | 일부 노트북·미니PC |
| 2260 | 60mm | 드묾 |
| **2280** | 80mm | 데스크톱·노트북·PS5의 표준 |
| 22110 | 110mm | 워크스테이션·서버 |

### 3-2. 키 — M 키와 B+M 키

M.2 커넥터의 홈(노치)을 **키**라고 합니다. Kingston FAQ에 따르면 SSD에 쓰는 키는 셋입니다.

- **M 키**: 노치 1개, 최대 PCIe x4. 고성능 NVMe SSD의 일반형입니다.
- **B+M 키**: 노치 2개, SATA 또는 PCIe x2까지. SATA M.2에서 흔하고, NVMe라도 x2 상한이 걸립니다.
- **B 키**: PCIe x2.

물리적으로 들어가도 프로토콜이 다르면 동작하지 않습니다. Kingston은 "M.2 SSD는 SATA이거나 PCIe이지 둘 다는 아니며, 메인보드 슬롯도 제조사가 SATA·PCIe·겸용 중 무엇으로 지정했는지 설명서를 확인하라"고 안내합니다. 슬롯의 PCIe 세대(3.0/4.0/5.0), 지원 길이, 다른 포트와의 레인 공유도 함께 봅니다.

## 4. 스펙 표 읽기 — TLC·QLC, DRAM·HMB

### 4-1. 대표 드라이브 공식 스펙

| 모델 | 인터페이스·NAND | DRAM | 순차 읽기/쓰기 | 1TB TBW |
|---|---|---|---|---|
| 870 EVO (SATA) | SATA 6Gb/s · TLC | 1GB LPDDR4 | 560 / 530MB/s | 600TB |
| 970 EVO Plus | PCIe 3.0 x4 · TLC | 1GB LPDDR4 | 3,500 / 3,300MB/s | 600TB |
| 990 PRO | PCIe 4.0 x4 · TLC | 1GB LPDDR4 | 7,450 / 6,900MB/s | 600TB |
| 9100 PRO | PCIe 5.0 x4 · TLC | 1GB LPDDR4X | 14,700 / 13,300MB/s | 600TB |
| Crucial P3 Plus | PCIe 4.0 x4 · QLC | 없음(HMB) | 5,000 / 3,600MB/s | 220TB |

- **990 PRO**: 1·2·4TB 모두 7,450/6,900MB/s, DRAM 1/2/4GB, TBW 600/1,200/2,400TB.
- **9100 PRO**: 1TB 14,700/13,300, 2TB 14,700/13,400, 4·8TB 14,800/13,400MB/s, DRAM 1/2/4/8GB LPDDR4X, TBW 600/1,200/2,400/4,800TB.
- **Crucial P3 Plus**: QLC, DRAM 없이 HMB 사용, TBW 110(500GB)/220(1TB)/440(2TB)/800TB(4TB), 5년 보증.

### 4-2. TLC와 QLC — 셀에 몇 비트를 넣나

TLC는 한 셀에 3비트, QLC는 4비트를 저장합니다(PC Gamer). QLC가 같은 면적에 더 많이 담으니 용량당 가격이 쌉니다. 대신 셀을 더 정밀하게 구분해야 해서 쓰기 내구와 지속 속도가 불리합니다. 위 표처럼 **1TB 기준 TBW가 990 PRO 600TB, P3 Plus 220TB**로 갈리는 이유입니다.

### 4-3. DRAM과 HMB

SSD의 DRAM은 논리 주소를 실제 데이터 위치로 바꾸는 **맵 테이블(L2P)**을 담는 작업대입니다(Phison). DRAM이 없는 드라이브는 맵을 낸드에 두거나, 호스트 PC의 램 일부를 빌려 쓰는 **HMB(Host Memory Buffer)**를 씁니다. HMB는 NVMe 1.2에서 도입됐고 Windows 10 1703(Creators Update)부터 지원합니다(Phison).

DRAM이 있으면 랜덤 읽기·지속 쓰기의 일관성이 낫고, HMB는 비용을 낮추는 대신 호스트 램에 기댑니다. **운영체제용 메인 드라이브는 TLC+DRAM, 게임·자료 보관용은 QLC+HMB도 선택지**로 보면 됩니다.

## 5. ‘최대 속도’는 캐시가 빈 순간의 숫자 — SLC 캐시

TLC·QLC 드라이브는 들어오는 데이터를 먼저 **SLC 모드**(1비트)로 받아 빠르게 쓰고, 놀 때 TLC·QLC 셀로 옮깁니다. 이 SLC 캐시가 차면 속도가 확 떨어집니다.

- 삼성 9100 PRO의 Intelligent TurboWrite 2.0 캐시는 **1TB 114GB · 2TB 226GB · 4TB 442GB**(삼성 뉴스룸, 8TB는 TBD).
- 990 PRO 2TB는 기본 10GB에 동적 캐시 최대 216GB를 더해 **총 226GB**라는 리뷰 측정이 있습니다(StorageReview).
- 캐시가 작은 QLC 드라이브의 예: Crucial P1 1TB는 약 140GB까지 1.6GB/s로 쓰다가 QLC 원본 영역에 쓰기 시작하면 **150MB/s**로 떨어졌고(TechPowerUp, 2018), Kingston NV1 1TB(QLC)는 234GB 캐시 뒤 **약 100MB/s**였습니다(TechPowerUp, 2021).

캐시 크기는 빈 용량에 비례합니다. PC Gamer는 P3 Plus의 SLC 캐시가 **남은 공간의 약 20%**라고 적었습니다. 드라이브가 가득 찰수록 캐시가 줄어든다는 뜻입니다. 영상 편집·대용량 압축 해제처럼 **수십~수백 GB를 한 번에 쓰는 용도**라면 TLC+DRAM 드라이브를 고르고, 일반 파일 복사·게임 설치는 대부분 캐시 안에서 끝납니다.

![TBW 비교 — 같은 1TB여도 P3 Plus 220TB, 990 PRO 600TB, 9100 PRO 8TB 4,800TB (도해 = 픽얼리)](ssd-fig-tbw.png)

## 6. TBW·보증 — 숫자 읽는 법

**TBW(Terabytes Written)**는 드라이브에 쓸 수 있다고 보증하는 총 데이터양입니다. JEDEC JESD218의 내구 등급을 따르고(삼성 데이터시트), 보증은 **기간(대개 5년)과 TBW 중 먼저 닿는 쪽**에 끝납니다.

| 제품 | 1TB | 2TB | 4TB | 8TB |
|---|---|---|---|---|
| 870 EVO | 600TB | 1,200TB | 2,400TB | — |
| 990 PRO | 600TB | 1,200TB | 2,400TB | — |
| 9100 PRO | 600TB | 1,200TB | 2,400TB | 4,800TB |
| Crucial P3 Plus | 220TB | 440TB | 800TB | — |

### 계산 — 하루에 얼마나 쓰면 TBW에 닿나

- 하루 **20GB** → 20 × 365 = **7.3TB/년** → 600TB는 **82.2년**, 220TB는 **30.1년**.
- 하루 **100GB** → **36.5TB/년** → 600TB는 **16.4년**, 220TB는 **6.0년**.
- 990 PRO 2TB의 DWPD = 1,200TB ÷ (2TB × 1,825일) = **0.33 DWPD** (5년간 하루에 용량의 1/3을 쓴다는 가정).

보통의 PC 사용(하루 수 GB~수십 GB)에서는 **5년 보증이 먼저 닿습니다**. TBW는 고장 예고가 아니라 보증 한도이고, JEDEC 클라이언트 작업 부하로 정한 등급입니다. 다만 매일 수백 GB를 쓰는 영상·캐시·서버 용도라면 TBW와 지속 쓰기 속도를 먼저 봐야 합니다.

## 7. 계산 예시 — 50GB 설치, 얼마나 걸리나

50GB를 MB로 바꾸면 50,000MB입니다(1GB = 1,000MB로 계산).

| 드라이브 | 공식 최대 순차 읽기 | 50,000MB ÷ 속도 |
|---|---|---|
| 870 EVO (SATA) | 560MB/s | **89초** |
| 970 EVO Plus (PCIe 3.0) | 3,500MB/s | **14초** |
| 990 PRO (PCIe 4.0) | 7,450MB/s | **6.7초** |
| 9100 PRO (PCIe 5.0) | 14,800MB/s | **3.4초** |

이 표는 픽얼리 계산이며, 실제 설치는 인터넷 다운로드 속도·원본 드라이브·압축 해제·랜덤 읽기가 함께 정합니다. 외장 SSD를 USB-C로 연결할 때는 드라이브보다 케이블·포트 속도가 먼저 병목이 될 수 있습니다 — [USB-C 케이블 종류 — 480Mbps·USB4·썬더볼트·4K 출력](/articles/usb-c-cable-data-video-guide). 게임 로딩처럼 작은 파일을 흩어 읽는 작업은 **4K 랜덤(QD1)과 응답 속도**가 더 중요하고, ‘최대 순차 속도’는 큰 파일을 한 번에 옮길 때의 값입니다.

## 8. PC·노트북·PS5 — 환경별 조건

### 8-1. PlayStation 5

Sony가 공식 안내하는 M.2 SSD 요구 사양입니다.

| 항목 | 조건 |
|---|---|
| 인터페이스 | PCI-Express Gen4x4 M.2 NVMe SSD (Key M), Socket 3 |
| 용량 | 250GB ~ 8TB |
| 크기 | 2230·2242·2260·2280·22110, 방열 구조 포함 폭 25mm 이하·길이 30/42/60/80/110mm·두께 11.25mm 이하(기판 위 8.0mm·아래 2.45mm 이하) |
| 속도 | 순차 읽기 **5,500MB/s 이상 권장** |
| 방열 | 히트싱크·열전도 시트 등 냉각 구조 필수. M.2 SATA는 지원하지 않음 |

990 PRO와 9100 PRO 데이터시트는 사용처에 PlayStation 5를 적고 있고, 순차 읽기도 5,500MB/s를 넘습니다. 다만 PS5는 **히트싱크를 포함한 두께·폭**을 제한하므로, 히트싱크 모델을 고를 때는 제품 치수를 위 표와 대조해야 합니다. 삼성 990 PRO는 기본형 80×22×2.3mm, 히트싱크형은 두께가 8.88mm까지 커집니다.

### 8-2. 노트북

- 길이는 2230·2242인 기종이 많습니다. 분해 전에 설명서에서 슬롯 길이를 확인합니다.
- 히트싱크가 두꺼우면 바닥 커버가 닫히지 않습니다. 기본형 또는 얇은 열전도 패드를 씁니다.
- 발열: 9100 PRO의 소비전력은 읽기 평균 7.6W(1TB)~9.0W(4TB), 최대 10.5W(8TB)입니다. PCIe 5.0 드라이브는 저전력 노트북에서 열 스로틀이 걸릴 수 있습니다. 발열 관리가 어려운 노트북은 PCIe 4.0 드라이브가 현실적입니다.

### 8-3. 데스크톱·미니PC

메인보드 설명서에서 **M.2 슬롯의 PCIe 세대·지원 길이·레인 공유**를 확인합니다. 슬롯에 따라 일부 SATA 포트가 함께 비활성화되는 경우가 있어, 저장장치를 여러 개 붙일 계획이면 표를 먼저 봅니다. [GMKtec G3S](/articles/gmktec-g3s-mini-pc) 같이 기본 저장장치가 작은 미니PC는 이 슬롯 조건을 확인한 뒤 SSD를 고르는 편이 좋습니다.

![SSD 고르는 순서 — 슬롯·용도·NAND·TBW·캐시·PS5 (도해 = 픽얼리)](ssd-fig-pick.png)

## 9. 사기 전 체크리스트

1. **슬롯 키·길이**: 내 메인보드 M.2 슬롯이 M 키인지, 2280·2230 중 어느 길이인지 확인했다.
2. **PCIe 세대**: 슬롯이 PCIe 3.0/4.0/5.0 중 무엇인지 확인했다. 5.0 드라이브를 4.0 슬롯에 꽂아도 4.0 속도까지만 나온다.
3. **용도**: 운영체제용은 TLC+DRAM, 게임·자료 보관은 용량당 가격을 우선 본다.
4. **NAND·DRAM**: 상품 페이지에 TLC·QLC, DRAM 용량(또는 HMB)이 적혀 있는지 확인했다.
5. **TBW·보증**: 1TB 600TBW면 하루 20GB 기준 82년. 5년 보증과 TBW 중 먼저 닿는 쪽까지 보증이다.
6. **캐시·발열**: SLC 캐시를 넘는 대용량 쓰기 용도인지, 노트북이면 히트싱크 두께가 맞는지 확인했다.
7. **PS5**: PCIe Gen4x4 M.2 NVMe Key M·5,500MB/s 이상·방열 구조·크기 제한(폭 25mm·두께 11.25mm)을 확인했다.
8. **해외직구라면**: 전파·안전 인증(KC)과 관부가세를 확인했다. 조회법과 150달러 목록통관 계산은 [알리 전자제품 KC 인증 조회 가이드](/articles/kc-cert-check-overseas-electronics)에 정리했다.

## 10. 자주 묻는 질문

**Q. PCIe 4.0 SSD를 PCIe 5.0 슬롯에 꽂아도 되나요?**
됩니다. PCIe는 세대 간 호환되고, 5.0 슬롯에 4.0 드라이브를 꽂으면 4.0 속도로 동작합니다. 반대로 5.0 드라이브를 4.0 슬롯에 꽂으면 4.0 속도로 내려갑니다(삼성 데이터시트: 9100 PRO는 PCIe 4.0 x4·3.0 x4 호환).

**Q. DRAM이 없는 SSD는 피해야 하나요?**
일상 사용은 HMB로 괜찮습니다. HMB는 NVMe 1.2에서 도입돼 Windows 10 1703 이상에서 지원합니다(Phison). 다만 DRAM이 없는 드라이브는 맵 테이블이 낸드나 호스트 램을 거치므로, 랜덤 읽기·지속 쓰기의 일관성은 DRAM 모델보다 불리합니다. 운영체제용이면 DRAM 있는 TLC 모델을 권합니다.

**Q. QLC는 나쁜가요?**
용도에 따라 다릅니다. QLC는 같은 면적에 4비트를 담아 용량당 가격이 싸고, P3 Plus처럼 1TB 220TBW·5년 보증을 내는 제품도 있습니다. 반면 1TB 기준 990 PRO TLC는 600TBW로 내구가 3배 가까이 높고, 캐시가 찬 뒤의 지속 쓰기도 TLC가 유리합니다(리뷰 측정). 게임·자료 보관에는 QLC도 충분하고, 매일 큰 쓰기를 반복하면 TLC를 고릅니다.

**Q. TBW를 넘기면 SSD가 바로 고장 나나요?**
아닙니다. TBW는 JEDEC·제조사가 정한 **내구 등급이자 보증 한도**입니다. 넘겼다고 바로 고장이 나는 것은 아니고, 보증 기간 안이라도 TBW를 넘기면 무상 보증이 끝납니다(삼성: 기간 또는 TBW 중 먼저 닿는 쪽). 일반 사용에서는 5년 보증이 먼저 닿습니다.

**Q. SATA M.2를 NVMe 슬롯에 꽂으면 되나요?**
보통 동작하지 않습니다. Kingston은 M.2 SSD가 SATA이거나 PCIe 중 하나이고, 메인보드 슬롯도 SATA·PCIe·겸용 중 무엇으로 지정돼 있는지 확인하라고 안내합니다. PS5도 M.2 SATA를 지원하지 않습니다.

**Q. PS5에 990 PRO를 써도 되나요?**
990 PRO는 PCIe 4.0 x4·7,450MB/s로 PS5의 조건(Gen4x4 M.2 NVMe Key M, 5,500MB/s 이상 권장, 250GB~8TB)을 충족하고, 삼성 데이터시트도 사용처로 PlayStation 5를 적습니다. 다만 PS5는 히트싱크를 포함한 치수 제한(폭 25mm·두께 11.25mm)이 있으니, 선택한 모델의 치수를 대조하십시오.

## 11. 참고 자료 (2026년 12월 23일 확인)

- Samsung, 990 PRO Data Sheet Rev 2.0 (2023-07) — PCIe 4.0 x4·NVMe 2.0, 7,450/6,900MB/s, DRAM 1/2/4GB, TBW 600/1,200/2,400TB, PCIe 3.0 호환 — https://download.semiconductor.samsung.com/resources/data-sheet/samsung_nvme_ssd_990_pro_datasheet_rev.2.0.pdf
- Samsung, 9100 PRO Data Sheet Rev 2.0 (2025) — PCIe 5.0 x4, 1TB 14,700/13,300~4·8TB 14,800/13,400MB/s, DRAM 1/2/4/8GB LPDDR4X, TBW 600/1,200/2,400/4,800TB, PCIe 4.0·3.0 호환, 소비전력 7.6~10.5W — https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_9100_PRO_Datasheet_Rev.2.0.pdf
- Samsung, 870 EVO Data Sheet Rev 1.1 (2023-05-09) — SATA 6Gb/s, 560/530MB/s, DRAM 1GB(1TB), TBW 600TB(1TB) — https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_SSD_870_EVO_Data_Sheet_Rev1.1_230509.pdf
- Samsung, 970 EVO Plus Data Sheet Rev 3.0 (2021-06) — PCIe Gen 3.0 x4, 3,500/3,300MB/s, DRAM 1GB(1TB), TBW 600TB(1TB) — https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_970_EVO_Plus_Data_Sheet_Rev.3.0.pdf
- Samsung Newsroom, Samsung Announces the 9100 PRO Series SSDs (2025-03-18) — Intelligent TurboWrite 2.0 114/226/442GB — https://news.samsung.com/us/samsung-announces-9100-pro-series-ssds-with-breakthrough-pcie-5-0-performance/
- Samsung Newsroom, Samsung Electronics Unveils High-Performance 990 PRO SSD (2022-08-24) — "PCIe 4.0 이론 최대 8,000MB/s, 990 PRO 7,450MB/s" — https://news.samsung.com/global/samsung-electronics-unveils-high-performance-990-pro-ssd-optimized-for-gaming-and-creative-applications
- Samsung Semiconductor, Warranty (SSD TBW 표) — 기간 또는 TBW 중 먼저 닿는 쪽, JESD218 — https://semiconductor.samsung.com/consumer-storage/support/warranty/
- Crucial, P3 Plus SSD Product Flyer (2022) — QLC, 5,000/3,600–4,200MB/s, TBW 110/220/440/800TB, 5년 보증 — https://media.bechtle.com/asrc/180712/1c4b3d4ee288fc9434f5175bf56070570/c3/-/09ba4a8cea3a479181af66f4623a36e5/crucial-p3-plus-ssd-1tb-data-sheet-1
- PCI-SIG, What bit rates does the PCIe 5.0 specification support… — PCIe 3.0 8.0·4.0 16.0·5.0 32.0 GT/s — https://pcisig.com/what-bit-rates-does-pcie-50-specification-support-and-how-does-it-compare-prior-pcie-generations
- JEDEC, Solid State Drives (JESD218·JESD219) — SSD 내구 등급(TBW) 표준 — https://www.jedec.org/standards-documents/focus/flash/solid-state-drives
- Sony PlayStation Support, How to add an M.2 SSD to a PS5 console — Gen4x4 Key M, 250GB~8TB, 5,500MB/s 이상 권장, 치수·방열 구조, M.2 SATA 불가 — https://www.playstation.com/en-us/support/hardware/ps5-install-m2-ssd/
- Kingston, FAQs for SATA and M.2 SSDs — M.2 크기 2230~22110, M/B/B+M 키, SATA·PCIe 겸용 여부 — https://www.kingston.com/en/ssd/ssd-faq
- Kingston, 2 Types of M.2 SSDs: SATA and NVMe (2023-05-08) — M 키 단독 NVMe, B+M 키 SATA — https://www.kingston.com/en/blog/pc-performance/two-types-m2-vs-ssd
- Phison Blog, DRAM or Not? (2024-07-01) — DRAM의 맵 테이블·HMB — https://phisonblog.com/dram-or-not-the-difference-between-dram-and-dram-less-ssds-and-why-it-matters/
- Phison Blog, NAND Flash 101: Host Memory Buffer (2021-11-15) — NVMe 1.2 HMB, Windows 10 1703 — https://phisonblog.com/host-memory-buffer-2/
- PC Gamer, Crucial P3 Plus 2TB review (2022-10-17) — QLC 4비트/셀, SLC 캐시 약 20% — https://www.pcgamer.com/crucial-p3-plus-2tb-review-benchmark-performance/
- TechPowerUp, Crucial P1 1TB Review — Write Intensive Usage (2018-10-16) — 캐시 약 140GB 뒤 150MB/s — https://www.techpowerup.com/review/crucial-p1-nvme-m-2-ssd-1-tb/6.html
- TechPowerUp, Kingston NV1 1TB Review — SLC Cache (2021-12-29) — 234GB 캐시 뒤 약 100MB/s — https://www.techpowerup.com/review/kingston-nv1-1-tb/6.html
- StorageReview, Samsung 990 Pro SSD Review (2TB) (2022-10-18) — TurboWrite 기본 10GB + 동적 216GB = 226GB — https://www.storagereview.com/review/samsung-990-pro-ssd-review-2tb
- 픽얼리 확인 자료 — [GMKtec G3S 미니PC](/articles/gmktec-g3s-mini-pc), [LG 그램 AI 16](/articles/lg-gram-ai-16-16zb90s), [블랙박스·홈캠 microSD 고르는 법](/articles/dashcam-microsd-speed-endurance-guide), [알리 전자제품 KC 인증 조회 가이드](/articles/kc-cert-check-overseas-electronics)

※ 이 글은 일반 정보이며 특정 모델의 성능을 보장하지 않습니다. 최대 속도·TBW·SLC 캐시는 시험 조건과 펌웨어·용량에 따라 다르고, 슬롯 호환성은 메인보드·노트북 설명서의 사양을 확인하십시오.

---

### 태그
#SSD고르는법 #NVMeSSD #PCIe4.0 #PCIe5.0 #TBW #TLCQLC #DRAM #HMB #M.2 #SLCCache #PS5SSD #픽얼리가이드
