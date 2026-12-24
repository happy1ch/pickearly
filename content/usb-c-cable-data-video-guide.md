---
slug: usb-c-cable-data-video-guide
cat: guide
title: "USB-C 케이블 종류 — 480Mbps·USB4·썬더볼트·4K 출력"
short_title: |
  USB-C 케이블 종류
  USB 2 480Mbps에서
  USB4 80Gbps·4K 출력
excerpt: "USB-C 케이블은 모양이 같아도 데이터 속도가 480Mbps부터 120Gbps까지 차이가 납니다. USB-IF의 소비자용 이름(USB 5Gbps·10Gbps·20Gbps·40Gbps·80Gbps)과 USB 3.2 Gen 2×2·USB4·썬더볼트 4·5의 관계, USB-C 커넥터의 고속 레인 4개를 DisplayPort가 나누는 방식, 4K 120Hz 10bit 4:4:4(약 40.1Gbps)가 DP 1.4 HBR3(데이터 25.92Gbps)에서 안 되는 이유와 DSC·DP 2.1(80Gbps), 최대 240W 케이블이 USB 2 속도인 예(애플 240W USB-C 케이블), 아이폰 15·16 프로의 10Gbps 조건까지 정리한 제휴 링크 없는 가이드입니다."
date: 2026-12-24
updated: 2026-12-24
thumb: assets/images/thumb-usbc.png
thumb_alt: "USB-C 케이블 종류 — 480Mbps·USB4·썬더볼트·4K 출력 (픽얼리 구매 가이드)"
og: assets/og/og-usbc.png
tags:
  - "USB-C 케이블"
  - "USB4"
  - "썬더볼트 4"
  - "썬더볼트 5"
  - "USB 3.2 Gen 2x2"
  - "DisplayPort Alt Mode"
  - "DP 2.1"
  - "4K 120Hz"
  - "USB-C 영상 출력"
  - "240W 케이블"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 24일이고, USB-IF 규격 발표문과 언어 지침, VESA DisplayPort Alt Mode 자료, Intel 썬더볼트 5 기술 브리프, Apple 지원 문서와 제품 사양을 확인해 정리했습니다. 기기의 USB-C 포트가 지원하는 규격과 케이블 정격에 따라 결과가 달라질 수 있습니다."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "USB-C는 <b>모양</b>이고 속도는 따로입니다. 같은 커넥터에서 USB 2.0 <b>480Mbps</b>, USB <b>10Gbps</b>·<b>20Gbps</b>, USB4 <b>40Gbps</b>, USB <b>80Gbps</b>, 썬더볼트 5 <b>120Gbps</b>까지 갈립니다. 애플 240W USB-C 케이블은 충전 <b>240W</b>에 데이터는 <b>USB 2</b>입니다."
  - "영상은 커넥터 안 <b>고속 레인 4개</b>를 DisplayPort가 나눠 씁니다. 4K 120Hz 10bit 4:4:4는 약 <b>40.1Gbps</b>가 필요해 DP 1.4 HBR3(데이터 25.92Gbps)로는 부족하고, <b>DSC 압축</b>이나 DP 2.1(80Gbps)이 있어야 합니다."
  - "속도는 <b>포트·케이블·기기</b> 중 가장 낮은 값으로 정해집니다. 아이폰 15·16 <b>프로</b>만 USB 3 10Gbps이고(10Gb/s 케이블 조건), 일반 15·16은 USB 2 480Mbps입니다."
featured: false
order: 1
draft: false
---

# USB-C 케이블 종류 — 480Mbps·USB4·썬더볼트·4K 출력

*기준일 2026년 12월 24일. USB-IF 규격 발표문·언어 지침, VESA DisplayPort Alt Mode 자료, Intel 썬더볼트 5 기술 브리프, Apple 지원 문서와 제품 사양을 확인해 정리했습니다. 픽얼리 계산값은 그 계산임을 본문에 밝혔습니다. 이 글에는 제휴 링크가 없습니다.*

USB-C 케이블은 겉모습이 모두 같습니다. 그런데 같은 포트에 꽂은 두 케이블이 한쪽은 **480Mbps**, 다른 쪽은 **40Gbps**로 동작합니다. 충전기 이야기만 하다 보면 놓치는 부분이 있습니다. **USB-C의 충전 와트, 데이터 속도, 영상 출력은 서로 다른 규격**이고, 케이블·포트·기기 세 곳이 모두 그 규격을 지원해야 합니다.

이 글은 ① 480Mbps부터 USB 80Gbps·썬더볼트 5 120Gbps까지 속도 이름이 어떻게 붙는지, ② USB-C 커넥터 안 고속 레인 4개를 DisplayPort가 어떻게 나누는지, ③ 4K 60Hz·4K 120Hz가 어디서 걸리는지, ④ 아이폰·노트북·모니터에서 바로 확인할 순서를 다룹니다. 충전 와트(PPS·5A E-Marker 케이블)는 [PD·PPS 충전기 65W·100W·140W 차이와 5A 케이블 규격](/articles/usb-pd-pps-gan-charger-cable-guide)에서 따로 다뤘고, HDMI 쪽 대역폭은 [4K 120Hz가 안 될 때 — HDMI 케이블과 포트 확인 순서](/articles/hdmi-cable-4k120-guide)에 정리했습니다.

![USB-C 케이블과 포트가 지원하는 속도 — 480Mbps에서 120Gbps까지 (도해 = 픽얼리)](usbc-fig-speed.png)

## 1. 한눈에 — 같은 USB-C 커넥터가 지원하는 속도

| 소비자용 이름 | 옛 지정·규격 이름 | 속도 | 비고 |
|---|---|---|---|
| USB 2.0 (Hi-Speed USB) | USB 2.0 | **480Mbps** | 기본 충전 케이블·저가 케이블. USB-C에도 USB 2.0 전용 핀이 따로 있음 |
| USB 5Gbps | USB 3.0 · 3.1 Gen 1 · 3.2 Gen 1(×1) | **5Gbps** | 고속 레인 1개 |
| USB 10Gbps | USB 3.1 Gen 2 · 3.2 Gen 2(×1), 3.2 Gen 1×2 | **10Gbps** | USB-C에서는 5Gbps 레인 2개로도 10Gbps |
| USB 20Gbps | USB 3.2 Gen 2×2 | **20Gbps** | USB-C 고속 레인 2개 사용 |
| USB 40Gbps | USB4 (Version 1.0) Gen 3×2 | **40Gbps** | USB-C 전용. DP·PCIe·USB 3.2를 터널링 |
| USB 80Gbps | USB4 Version 2.0 | **80Gbps** | PAM3 신호. 비대칭 120/40Gbps 모드 |
| 썬더볼트 3·4 | Intel·Apple | **40Gbps** | USB-C 커넥터. 썬더볼트 4는 최소 40Gbps |
| 썬더볼트 5 | USB4 v2 기반 | **80Gbps** (Boost 120Gbps) | PCIe 64Gbps, 충전 최대 240W |

USB-IF는 2022년 9월 소비자용 이름을 '최대 속도'로 단순화했습니다. 2024년 1월 데이터 성능 언어 지침은 USB4·USB 3.2·USB 2.0이 함께 내는 다섯 전송률을 **USB 80Gbps·40Gbps·20Gbps·10Gbps·5Gbps**로 적고, "USB4 Version 2.0·USB 3.2·SuperSpeed 같은 말은 제품명·포장·소비자용 글에 쓰지 말라"고 안내합니다(USB-IF). 다만 인증을 받지 않은 제품은 여전히 'USB 4'나 'USB 3.2'라고만 적기도 합니다.

## 2. 이름 읽기 — USB 3.2 Gen 2×2는 USB 4가 아닙니다

USB 3.2 규격은 USB-C의 여러 레인을 쓰는 방식을 더해 세 전송률을 정의합니다(USB-IF).

- **USB 3.2 Gen 1** — 5Gbps
- **USB 3.2 Gen 2** — 10Gbps
- **USB 3.2 Gen 2×2** — 10Gbps 레인 2개를 함께 써서 **20Gbps**. USB-C 케이블이 처음부터 멀티레인을 염두에 두고 설계됐기 때문에 가능한 모드입니다.

여기서 헷갈리는 두 가지를 짚어 둡니다.

첫째, **USB 3.2는 전송률 이름일 뿐**입니다. USB-IF 지침은 "USB 3.2는 USB Type-C도, USB Power Delivery도 아니다"라고 못 박습니다. 같은 'USB 3.2' 표기에도 케이블·포트에 따라 480Mbps부터 20Gbps까지 붙습니다.

둘째, **USB 3.2 Gen 2×2(20Gbps)와 USB4의 20Gbps 모드는 서로 다른 동작 모드**입니다. 둘 다 '20Gbps'지만 서로 호환되지 않습니다(Wikipedia USB·USB4 문서). USB4 1.0은 호스트에 20Gbps 동작을 요구하고 40Gbps는 선택으로 두었으며, USB-C 커넥터에서만 동작합니다.

## 3. 충전 와트와 데이터는 별개입니다

| 케이블 예 | 충전 | 데이터 | 영상 |
|---|---|---|---|
| 애플 240W USB-C 충전 케이블(2m) | 최대 **240W** | **USB 2 (480Mbps)** | 영상 출력 표기 없음 |
| 애플 Thunderbolt 4 Pro 케이블(1.8m·3m) | 최대 **100W** | **40Gb/s** (USB4·TB3/4), USB 3.2 10Gb/s | DisplayPort HBR3 |
| 애플 Thunderbolt 5 Pro 케이블(1m) | 최대 **240W** | **120Gb/s**(TB5), 80Gb/s(USB4·TB3/4), USB 3 10Gb/s | DisplayPort 2.1 UHBR20 |

애플의 240W USB-C 충전 케이블 제품 설명은 "최대 240W 출력의 충전을 지원하며 USB 2 속도로 데이터를 전송"이라고 적습니다. **240W를 보낼 수 있는 케이블이 480Mbps**라는 뜻입니다. 반대로 같은 회사의 Thunderbolt 5 Pro 케이블은 120Gb/s와 240W를 함께 표기합니다. '충전이 잘 된다', '파일이 빨리 옮겨진다', '화면이 나온다'는 세 가지 다른 질문이므로, 상품 페이지에서 **충전 W·데이터 Gbps·영상 규격을 따로** 읽어야 합니다. 충전 쪽 5A·EPR 케이블 조건은 [PD·PPS 가이드](/articles/usb-pd-pps-gan-charger-cable-guide)에 있습니다.

![USB-C 커넥터의 고속 레인 4개 — DP 4레인과 2레인+USB 3.2 (도해 = 픽얼리)](usbc-fig-lanes.png)

## 4. USB-C 커넥터 안 — 고속 레인 4개와 USB 2.0 전용 핀

USB Type-C 커넥터에는 **고속 차동 쌍(레인)이 4개** 있고, 이 레인을 여러 프로토콜이 나눠 씁니다. USB 2.0 데이터 선은 고속 레인과 별도로 있어 **어떤 배치에서도 USB 2.0과 USB PD 전원은 함께 흐릅니다**(VESA).

DisplayPort Alt Mode는 이 4개 레인을 DisplayPort 신호로 돌리는 모드입니다(VESA, 2014-09-22 발표).

- **4레인을 모두 DisplayPort로** — USB 2.0 데이터는 전용 핀으로 계속 흐름. DisplayPort 성능이 가장 높음(DP 1.4 HBR3 기준 5K@60).
- **2레인 DisplayPort + 2레인 USB 3.2** — 한쪽에는 DisplayPort, 남은 두 레인으로 USB 3.2 데이터(최대 10Gbps)를 동시에 보냄. 도킹스테이션·USB 허브가 달린 모니터에서 흔한 구성입니다.
- DisplayPort의 AUX 채널은 SBU 핀, HPD(핫플러그 감지)는 CC 핀으로 오갑니다(VESA).

USB4와 썬더볼트는 조금 다릅니다. DisplayPort Alt Mode처럼 레인을 하나의 신호에 통째로 넘기는 대신, **USB4 패브릭 위에 USB 3.2·PCIe·DisplayPort를 터널(tunnel)로 실어** 대역폭을 동적으로 나눕니다(USB-IF USB4 System Overview). 그래서 USB4 포트에서는 "이 레인이 영상, 저 레인이 데이터"라는 구분이 드라이버 밖으로 잘 드러나지 않습니다.

## 5. USB4와 썬더볼트 4·5 — 터널링의 세대

| 규격 | 최대 속도 | 영상 요건 | PCIe / USB 3 | 충전 |
|---|---|---|---|---|
| USB4 1.0 (2019) | 20 / **40Gbps** | DP 1.4a(HBR3) 터널링 | PCIe 4 기반 / 10Gbps | USB PD |
| 썬더볼트 4 | **40Gbps** | 듀얼 4K 요구 | 32Gbps / 10Gbps | 필수 100W, 최대 140W |
| USB4 Version 2.0 (2022) | **80Gbps** (비대칭 120/40Gbps) | DP 2.1 정렬 | PCIe 4 정렬 / 20Gbps 초과 터널링 | USB PD |
| 썬더볼트 5 (2023 발표) | **80Gbps** (Boost 120/40Gbps) | 듀얼 6K 요구, 듀얼 8K 지원 | **64Gbps** / 10Gbps(최대 20Gbps) | 필수 140W, 최대 **240W** |

- **USB4 1.0**은 2019년 9월 3일 발표됐고, USB-C 케이블 2레인으로 20Gbps, 40Gbps 인증 케이블로 40Gbps까지 냅니다. USB 3.2·USB 2.0·썬더볼트 3와 하위 호환됩니다.
- **USB4 Version 2.0**은 2022년 10월 18일 발표됐고, PAM3 신호로 **80Gbps**를 냅니다. 기존 40Gbps 패시브 USB-C 케이블과 새 80Gbps 액티브 케이블 위에서 동작하며, 고성능 디스플레이를 위해 **한 방향 120Gbps·반대 방향 40Gbps** 비대칭 모드를 선택할 수 있습니다. DisplayPort 2.1·PCIe 4와 정렬됩니다(USB-IF).
- **썬더볼트 4**는 40Gbps, PCIe 32Gbps, USB 3 10Gbps, 최소 듀얼 4K 영상, 100W 충전(최대 140W)을 요구 조건으로 합니다(Intel 썬더볼트 5 기술 브리프의 비교표).
- **썬더볼트 5**는 USB4 v2를 기반으로 양방향 80Gbps, Bandwidth Boost 시 송신 120Gbps·수신 40Gbps, PCIe 64Gbps, 최대 240W 충전을 지원합니다. 인텔은 PAM-3 신호로 **패시브 케이블 최대 1m**에서 80·120Gbps를 낸다고 밝혔습니다(Intel Newsroom 2023-09-12).

## 6. 영상 출력 — DP 1.4 HBR3에서 4K 120Hz가 안 되는 이유

DisplayPort Alt Mode의 대역폭은 **레인 수 × 레인 속도**로 정해집니다. VESA가 공개한 표를 그대로 옮기면 이렇습니다.

| 구성 | 링크 대역폭 | 사용 가능한 데이터 | 압축 없이 | DSC 압축 시 |
|---|---|---|---|---|
| DP 1.4 HBR3 · 4레인 | 32.4Gbps (8.1×4) | **25.92Gbps** | 5K@60 24bpp | 8K@60 30bpp |
| DP 1.4 HBR3 · 2레인 | 16.2Gbps | **12.96Gbps** | 4K@60 24bpp | 5K@60 24bpp |
| DP 2.1 UHBR20 · 4레인 | 80Gbps (20×4) | **77.37Gbps** | 10K@60 24bpp | 16K@60 30bpp |
| DP 2.1 UHBR20 · 2레인 | 40Gbps | — | 8K@30 30bpp | 10K@72 30bpp |

HBR3은 레인당 8.1Gbps에 8b/10b 부호화라 4레인의 실제 데이터가 **25.92Gbps**입니다. DP 2.1은 레인당 최대 20Gbps(UHBR20)와 128b/132b 부호화로 4레인 80Gbps, 페이로드 **77.37Gbps**를 냅니다(VESA). VESA는 "2레인 구성이 USB-C DP Alt Mode에서 흔하다"고 적습니다. USB 3.2 데이터를 함께 보내는 도크·모니터가 그렇습니다.

그런데 화면에 필요한 대역폭은 따로 있습니다. 4K(3840×2160) 16:9의 픽셀 클록은 60Hz 594MHz, 120Hz 1,188MHz입니다(CTA-861 타이밍). 여기에 픽셀당 비트를 곱하고 8b/10b 부호화 여유(18/16)를 더하면 이렇게 됩니다.

| 포맷 | 픽셀 클록 | 픽셀당 비트 | 데이터 | 여유 포함 |
|---|---|---|---|---|
| 4K 60Hz 8bit 4:4:4 | 594MHz | 24 | 14.3Gbps | **16.0Gbps** |
| 4K 60Hz 10bit 4:4:4 | 594MHz | 30 | 17.8Gbps | **20.0Gbps** |
| 4K 120Hz 8bit 4:4:4 | 1,188MHz | 24 | 28.5Gbps | **32.1Gbps** |
| 4K 120Hz 10bit 4:2:0 | 1,188MHz | 15 | 17.8Gbps | **20.0Gbps** |
| 4K 120Hz 10bit 4:4:4 | 1,188MHz | 30 | 35.6Gbps | **40.1Gbps** |

이 표는 [HDMI 4K 120Hz 가이드](/articles/hdmi-cable-4k120-guide)와 같은 방법으로 픽얼리가 계산한 값입니다. 여기서 경계가 보입니다.

- **4K 120Hz 10bit 4:4:4(40.1Gbps)** 는 DP 1.4 HBR3 4레인의 데이터 25.92Gbps를 넘습니다. 그래서 DP 1.4에서 4K 120Hz를 쓰려면 **DSC(디스플레이 스트림 압축)** 가 화면과 기기 양쪽에 있거나, DP 2.1(UHBR20, 77.37Gbps)이어야 합니다.
- **4K 120Hz 10bit 4:2:0(20.0Gbps)** 은 HBR3 4레인 안에 들어갑니다. 다만 색을 4:2:0으로 줄여야 합니다.
- **USB 3.2와 함께 쓰는 2레인(12.96Gbps)** 에서는 VESA 표가 압축 없이 4K@60 24bpp까지로 적습니다. 여기에 10bit·HDR로 올리거나 4K 120Hz를 원하면 DSC가 필요합니다.

DP 2.1a는 2023년 12월 공개됐고, 128b/132b 부호화와 UHBR10·13.5·20 세 링크 속도, DSC 의무를 담았습니다(VESA). 썬더볼트 5의 120Gbps 모드는 인텔이 "DP 2.1(UHBR20)보다 영상 대역폭이 최대 50% 많다"고 소개합니다.

아이폰 쪽도 확인해 둡니다. 애플은 아이폰 15 시리즈 모두 USB-C로 **DisplayPort 최대 4K 60Hz HDR** 출력을 지원한다고 밝혔습니다. 고해상도 디스플레이에 연결하려면 **USB 3.1 이상을 지원하는 USB-C 케이블**이 필요하다고 안내합니다(Apple 지원 문서, 9to5Mac 2023-09-16). HDMI TV에 연결할 때는 USB-C Digital AV Multiport Adapter(별매)로 4K HDR까지 지원합니다(Apple 기술 사양, 9to5Mac). USB-C→HDMI 케이블은 HDMI 2.0을 지원하는 케이블·어댑터가 4K 60Hz 조건입니다(Macworld 2023-09-27).

![영상 대역폭 — 4K 120Hz 10bit 4:4:4는 40.1Gbps, DP 1.4 HBR3는 25.92Gbps (도해 = 픽얼리)](usbc-fig-video.png)

## 7. 기기 쪽 병목 — 아이폰·아이패드·노트북

| 기기 | USB-C 데이터 | 영상 | 출처 |
|---|---|---|---|
| 아이폰 15·15 Plus·16·16 Plus | **USB 2 (480Mbps)** | DP 4K 60Hz HDR | Apple |
| 아이폰 15 Pro·15 Pro Max·16 Pro·16 Pro Max | **USB 3 10Gbps** (10Gb/s 케이블 필요) | DP 4K 60Hz HDR | Apple |
| 아이패드 프로 | 썬더볼트 **40Gbps** | 외부 디스플레이 | MacRumors |
| 맥·LG 그램 AI 16(썬더볼트 4) | USB4 **40Gbps** | DP | Apple·LG전자 |

아이폰 15 프로·16 프로의 10Gbps는 **상자에 든 케이블로는 나오지 않습니다**. 애플은 15 프로 구성품 케이블이 USB 2 속도이고, "USB 3 케이블(10Gb/s 속도 필요)"이 있어야 10Gbps가 나온다고 적습니다(Apple 비교 페이지 각주, MacRumors 2023-09-16·2024-09-09). 일반 15·16은 USB-C 포트 자체가 USB 2 480Mbps로, 좋은 케이블을 꽂아도 480Mbps입니다.

옮기는 시간으로 감을 잡아 보겠습니다. 10GB 파일(80Gbit)을 이론값으로 나누면 이렇습니다(픽얼리 계산).

| 링크 | 10GB 이론 시간 |
|---|---|
| USB 2.0 480Mbps | **2분 47초** |
| USB 5Gbps | 16초 |
| USB 10Gbps | 8초 |
| USB 20Gbps | 4초 |
| USB 40Gbps | 2초 |
| USB 80Gbps | 1초 |
| 썬더볼트 5 120Gbps | 0.7초 |

실제 시간은 프로토콜 오버헤드와 저장장치 속도 때문에 이보다 깁니다. 외장 SSD라면 드라이브 자체의 순차 속도(예: PCIe 4.0 NVMe 7,450MB/s)와 케이블·포트 한계 중 낮은 쪽이 병목입니다. 저장장치 기준은 [SSD 고르는 법](/articles/ssd-nvme-buying-guide)에, 노트북 포트는 [LG 그램 AI 16](/articles/lg-gram-ai-16-16zb90s) 글에 정리했습니다.

## 8. 케이블 고르는 법 — 이름·방향·길이

- **포장의 이름을 봅니다.** USB 5Gbps·10Gbps·20Gbps·40Gbps·80Gbps처럼 속도가 적힌 제품이 USB-IF가 권하는 표기입니다. 'USB 3.2'나 'USB4'만 적힌 케이블은 Gbps 숫자가 있는지 확인합니다.
- **영상용은 '풀 피처(Full-Feature)' 케이블이어야 합니다.** VESA는 DisplayPort Alt Mode가 DisplayPort를 포함하도록 설계된 USB-C to USB-C 케이블을 쓴다고 적습니다. 충전 전용 케이블에는 고속 레인이 없거나 일부만 들어 있어 화면이 나오지 않습니다.
- **USB-C→DP·HDMI 케이블은 대개 단방향입니다.** USB-C(소스)에서 DisplayPort·HDMI(화면)로 보내는 방향만 됩니다. 모니터의 DisplayPort 출력을 USB-C 모니터로 보내려면 '양방향(bi-directional)'이라고 표기된 케이블이 필요합니다(Plugable·UGREEN 안내).
- **길이가 길면 액티브 케이블입니다.** 애플 Thunderbolt 4 Pro 케이블은 1.8m·3m가 액티브, Thunderbolt 5 Pro 케이블 1m는 패시브입니다. 인텔은 썬더볼트 5가 패시브 케이블 최대 1m에서 80·120Gbps를 낸다고 밝혔습니다. USB-IF는 80Gbps가 기존 40Gbps 패시브 케이블과 새 80Gbps 액티브 케이블에서 동작한다고 설명합니다.
- **전원이 필요하면 5A·EPR 조건을 따로 봅니다.** 100W 이상은 5A E-Marker, 140W 이상은 EPR 케이블입니다([PD·PPS 가이드](/articles/usb-pd-pps-gan-charger-cable-guide)).

![USB-C 케이블 고르는 순서 — 포트·케이블·영상·기기 (도해 = 픽얼리)](usbc-fig-pick.png)

## 9. 체크리스트 — 사기 전에 확인할 것

- [ ] **포트**: 내 기기의 USB-C 포트가 USB 2·5·10·20·40·80Gbps, 썬더볼트 중 무엇인지 설명서·사양에서 확인했다.
- [ ] **케이블 표기**: 상품명에 Gbps 숫자가 있는지, 'USB 4'나 'USB 3.2'만 적혀 있지 않은지 확인했다.
- [ ] **영상**: USB-C 포트가 DisplayPort Alt Mode를 지원하는지, 케이블이 풀 피처인지, USB-C→DP 케이블의 방향이 맞는지 확인했다.
- [ ] **해상도·주사율**: 4K 120Hz 10bit 4:4:4는 DSC나 DP 2.1이 필요하다는 것을 확인했다.
- [ ] **충전**: 100W 이상이면 5A E-Marker, 140W 이상이면 EPR 케이블인지 확인했다.
- [ ] **폰**: 아이폰 15·16 프로만 10Gbps이고 10Gb/s 케이블이 따로 필요하다. 일반 15·16은 USB 2다.
- [ ] **도크**: USB 3.2와 영상을 동시에 쓰는 도크는 DP 2레인으로 줄어드는지 확인했다.
- [ ] **길이**: 2m 이상 고속 케이블은 액티브인지, 패시브 최대 길이가 넘지 않는지 확인했다.

## 10. 자주 묻는 질문

**Q. USB-C 케이블이면 다 같은 속도인가요?**
아닙니다. 같은 USB-C 커넥터에서 480Mbps부터 120Gbps까지 갈립니다. 케이블 포장의 Gbps 표기, 기기 포트 사양, 그리고 실제 기기(폰·노트북)의 컨트롤러가 모두 같은 규격을 지원해야 그 속도가 나옵니다.

**Q. 240W 케이블이면 데이터도 빠른가요?**
아닙니다. 애플 240W USB-C 충전 케이블은 최대 240W 충전과 USB 2(480Mbps) 데이터를 함께 표기합니다. 충전 W와 데이터 Gbps는 따로 봅니다.

**Q. 4K 120Hz 모니터인데 USB-C로 60Hz만 나옵니다.**
세 가지를 봅니다. ① 포트·케이블이 DP 1.4 HBR3 4레인(데이터 25.92Gbps)까지 되는지, ② 4K 120Hz 10bit 4:4:4(40.1Gbps)라면 DSC를 지원하는지, ③ USB 3.2 데이터를 함께 쓰는 도크라서 DP가 2레인으로 줄지 않았는지입니다. 4K 120Hz 10bit 4:2:0(20.0Gbps)이면 HBR3 4레인 안에 들어갑니다.

**Q. 아이폰 15 프로인데 10Gbps가 안 나옵니다.**
상자에 든 USB-C 케이블은 USB 2 속도입니다. 10Gb/s를 지원하는 USB 3 케이블(예: 썬더볼트 4·5 케이블)을 써야 하고, 연결할 기기(맥 등)의 포트도 USB 3 10Gbps를 지원해야 합니다.

**Q. USB 3.2 Gen 2×2(20Gbps)와 USB4 20Gbps는 같은 건가요?**
다릅니다. 둘 다 '20Gbps'로 표기되지만 서로 다른 동작 모드이고 호환되지 않습니다. USB4는 USB-C에서만 동작하며 DP·PCIe·USB 3.2를 터널링하는 별도 구조입니다.

## 11. 참고 자료 (2026년 12월 24일 확인)

- USB-IF, USB Data Performance Language Usage Guidelines (2024-01) — USB 80/40/20/10/5Gbps 소비자용 이름, USB4 v2·USB 3.2·SuperSpeed는 소비자용 표기로 쓰지 않음 — https://usb.org/sites/default/files/usb_data_performance_language_usage_guidelines_jan_2024_0.pdf
- USB-IF, USB 3.2 Specification Language Usage Guidelines — Gen 1 5Gbps·Gen 2 10Gbps·Gen 2×2 20Gbps, USB-C 멀티레인, "USB 3.2는 USB Type-C도 USB PD도 아니다" — https://usb.org/sites/default/files/usb_3_2_language_product_and_packaging_guidelines_final.pdf
- USB-IF, USB4 Specification Announcement (2019-09-03) — 2레인 동작, 40Gbps 인증 케이블로 40Gbps, USB 3.2·2.0·TB3 하위 호환 — https://www.usb.org/sites/default/files/2019-09/USB-IF_USB4%20spec%20announcement_FINAL.pdf
- USB-IF, USB4 System Overview (USB Developer Days 2019) — 레인당 10·20Gbps, USB3·PCIe·DP 터널링, DP 터널링 HBR3 1·2·4레인, 호스트 20Gbps 필수·40Gbps 선택 — https://www.usb.org/sites/default/files/D1T1-3%20-%20USB4%20System%20Overview.pdf
- USB-IF, USB4 Version 2.0 / USB 80Gbps 발표 (2022-10-18) — 80Gbps·PAM3, 비대칭 120/40Gbps, 기존 40Gbps 패시브·새 80Gbps 액티브 케이블, DP 2.1·PCIe 4 정렬 — https://www.usb.org/sites/default/files/2022-10/USB-IF%20USB%2080Gbps%20Announcement_FINAL.pdf
- USB-IF, USB4 — 20·40·80Gbps 개요 — https://www.usb.org/usb4
- Intel, Thunderbolt 5 Technology Brief (2023-09) — TB5 80/120Gbps·PCIe 64Gbps·USB 3 10(20)Gbps·충전 140/240W, TB4 40Gbps·PCIe 32Gbps·듀얼 4K, PAM-3, Bandwidth Boost 120/40 — https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2023-09/thunderbolt-5-technology-brief.pdf
- Intel Newsroom, Intel Introduces Thunderbolt 5 Connectivity Standard (2023-09-12) — 80Gbps 왕복·120Gbps Boost, PAM-3, 패시브 케이블 최대 1m — https://www.intel.com/content/www/us/en/newsroom/news/intel-introduces-thunderbolt-5-standard.html
- Intel, Thunderbolt Technology Overview — TB5 80Gbps·240W·듀얼 8K, TB4 100W·듀얼 4K — https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/overview.html
- VESA, VESA Brings DisplayPort to New USB Type-C Connector (2014-09-22) — 고속 레인 4개, AUX는 SBU·HPD는 CC, 2레인 DP+USB 3.1 10Gbps, 4레인 DP+USB 2.0, 4레인 5.4Gbps로 4K 60Hz 30bit — https://vesa.org/featured-articles/vesa-brings-displayport-to-new-usb-type-c-connector/
- VESA, DisplayPort Alt Mode over USB Type-C (USB DevDays 2019) — HBR3 레인당 8.1Gbps, 데이터 25.92Gbps, 4레인 5K@60·2레인 4K@60·DSC 8K@60, "2레인은 USB-C DP Alt Mode의 흔한 구성", "USB 2.0·PD는 모든 구성에서 가능" — https://vesa.org/wp-content/uploads/2019/10/USB-DevDays-2019-VESA-DP-Alt-Mode-over-USB-Type-C.pdf
- VESA, Seoul Workshop 2024 (DP 2.1a) — UHBR10·13.5·20, 4레인 80Gbps, 128b/132b, 4레인 10K@60·2레인 8K@30·DSC 16K@60 — https://vesa.org/wp-content/uploads/2024/10/VESA-Seoul-Workshop_October-2024.pdf
- Texas Instruments, TPS6598x DisplayPort Alternate Mode (Rev. B) — 핀 배치 A·C·E는 4레인 DP, B·D·F는 2레인 DP+USB 3 (MFDP) — https://www.ti.com/lit/an/slva844b/slva844b.pdf
- Keysight, USB 80Gbps: What's New in USB4 Version 2? (2022-11-08) — 레인당 40Gbps, PAM3 25.6Gbaud, 비대칭 3레인 120Gbps — https://www.keysight.com/blogs/en/tech/bench/2022/11/08/usb-80gbps-whats-new-in-usb4-version-2
- Apple, iPhone 모델 비교 — iPhone 15 Pro·16 Pro USB 3 10Gb/s(10Gb/s 케이블 필요), iPhone 15·16 USB 2 — https://www.apple.com/iphone/compare/
- Apple, 240W USB-C 충전 케이블(2m) — 최대 240W 충전, USB 2 속도 데이터 — https://www.apple.com/kr/shop/product/myqt3fe/a/240w-usb-c-%EC%B6%A9%EC%A0%84-%EC%BC%80%EC%9D%B4%EB%B8%942m
- Apple, Thunderbolt 5(USB-C) Pro 케이블(1m) — 120Gb/s TB5, 80Gb/s USB4·TB3/4, USB 3 10Gb/s, DP 2.1 UHBR20, 240W, 패시브 — https://www.apple.com/kr/shop/product/mdw94fe/a/thunderbolt-5usb-c-pro-%EC%BC%80%EC%9D%B4%EB%B8%941m
- Apple, Thunderbolt 4(USB-C) Pro 케이블(1.8m·3m) — 40Gb/s, USB 3.2 10Gb/s, DP HBR3, 100W, 액티브 — https://www.apple.com/kr/shop/product/MW5J3FE/A/thunderbolt-4usb-c-pro-%EC%BC%80%EC%9D%B4%EB%B8%9418m
- MacRumors, iPhone 15's USB-C Port: USB 3.2 Gen 2 for Pro Models (2023-09-16) — 10Gbps, 구성품 케이블 USB 2, 모든 15 모델 DP 4K HDR 출력 — https://www.macrumors.com/2023/09/16/iphone-15-usb-c-port-details/
- MacRumors, iPhone 16 USB-C Still Limited to USB 2 (2024-09-09) — 16·16 Plus 480Mbps, 16 Pro 10Gb/s, 아이패드 프로 썬더볼트 40Gb/s — https://www.macrumors.com/2024/09/09/iphone-16-usb-c-usb-2-speed/
- 9to5Mac, iPhone 15's new USB-C port unlocks external displays (2023-09-16) — 4K 60Hz HDR, USB 3.1 이상 케이블 조건, USB-C Digital AV Multiport Adapter 4K 60Hz — https://9to5mac.com/2023/09/16/iphone-15-usb-c-external-displays/
- Plugable Knowledge Base, Why do I not see any video when using a USB-C to DisplayPort cable — USB-C→DP 케이블 단방향, 양방향 케이블 필요 — https://kb.plugable.com/docking-stations-and-video/why-do-i-not-see-any-video-when-using-a-usb-c-to-displayport-cable
- Wikipedia, USB·USB4 — USB 3.2 Gen 1×2·Gen 2×2, USB4 20Gbps 모드와 USB 3.2 Gen 2×2 호환 안 됨 — https://en.wikipedia.org/wiki/USB4
- 픽얼리 확인 자료 — [PD·PPS 충전기 65W·100W·140W 차이와 5A 케이블 규격](/articles/usb-pd-pps-gan-charger-cable-guide), [4K 120Hz가 안 될 때 — HDMI 케이블과 포트 확인 순서](/articles/hdmi-cable-4k120-guide), [모니터 고르는 법 — IPS·VA·OLED 패널과 주사율·HDR](/articles/monitor-panel-buying-guide), [제우스랩 P16K 휴대용 모니터](/articles/zeuslap-p16k-portable-monitor), [LG 그램 AI 16](/articles/lg-gram-ai-16-16zb90s), [SSD 고르는 법](/articles/ssd-nvme-buying-guide)

※ 이 글은 일반 정보이며 특정 기기·케이블의 동작을 보장하지 않습니다. USB-C 포트의 지원 규격은 기기·펌웨어에 따라 다르고, 4K 120Hz 같은 모드는 화면·케이블·어댑터가 모두 지원해야 켜집니다.

---

### 태그
#USB-C케이블 #USB4 #썬더볼트4 #썬더볼트5 #USB3.2Gen2x2 #DPAltMode #DisplayPort21 #4K120Hz #USB-C영상출력 #240W케이블 #픽얼리가이드
