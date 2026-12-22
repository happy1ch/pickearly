---
slug: bluetooth-audio-codec-guide
cat: guide
title: "블루투스 코덱 — SBC·AAC·aptX·LDAC와 LE Audio 차이"
short_title: |
  블루투스 코덱 차이
  아이폰은 왜 AAC일까
  LDAC·LE Audio 고르기
excerpt: "블루투스 이어폰의 음질은 드라이버만이 아니라 코덱이 정합니다. A2DP 의무 코덱 SBC(44.1kHz 328kbps·48kHz 345kbps)부터 아이폰의 AAC, aptX(48kHz 384kbps)·aptX HD(576kbps)·aptX Adaptive(276~420kbps), 소니 LDAC(최대 990kbps), LC3 기반 LE Audio(16~320kbps)까지 공식 수치로 비교했습니다. 안드로이드 개발자 옵션에서 코덱을 바꾸는 법, 아이폰에 LDAC이 없는 이유, CD 1,411kbps·96/24 4,608kbps와 블루투스 약 1Mbps 한계 계산, 끊길 때 점검 순서까지 정리한 제휴 링크 없는 가이드입니다."
date: 2026-12-22
updated: 2026-12-22
thumb: assets/images/thumb-bt-codec.png
thumb_alt: "블루투스 코덱 — SBC·AAC·aptX·LDAC와 LE Audio 차이 (픽얼리 구매 가이드)"
og: assets/og/og-bt-codec.png
tags:
  - "블루투스 코덱"
  - "LDAC"
  - "AAC"
  - "aptX"
  - "LE Audio LC3"
  - "SBC"
  - "아이폰 블루투스 코덱"
  - "블루투스 오디오 코덱 설정"
  - "개발자 옵션"
  - "무선 이어폰 음질"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 22일이고, Bluetooth SIG의 A2DP 1.4.1·LC3 명세와 LC3 백서, Apple Support(2026-09-29), Sony LDAC 공식 안내, Qualcomm aptX 공식 페이지, 삼성전자 SSC 안내, Android Developers(Android 13 기능)를 확인해 정리했습니다. 코덱 지원과 설정 화면 이름은 기기·소프트웨어 버전에 따라 다를 수 있습니다."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "블루투스 오디오(A2DP)가 의무로 정한 코덱은 <b>SBC 하나</b>입니다. SBC는 44.1kHz 328kbps·48kHz 345kbps(스테레오 상한 512kbps)이고, AAC·aptX·LDAC은 폰과 이어폰이 <b>함께 지원할 때만</b> 쓰입니다."
  - "아이폰은 <b>AAC와 SBC만</b> 쓰고 설정에서 코덱을 바꿀 수 없습니다. 애플은 에어팟이 Apple AAC 블루투스 코덱을 쓴다고 밝힙니다. LDAC(최대 990kbps)·aptX 계열은 안드로이드폰의 개발자 옵션에서 고릅니다."
  - "코덱 숫자가 높다고 무손실은 아닙니다. CD 원본은 <b>1,411kbps</b>, 96kHz/24bit는 <b>4,608kbps</b>인데 블루투스 한계는 약 1Mbps(LDAC 990kbps)입니다. 연결 안정성·음원·이어폰 성능이 함께 음질을 정합니다."
featured: false
order: 0
draft: false
---

# 블루투스 코덱 — SBC·AAC·aptX·LDAC와 LE Audio 차이

*기준일 2026년 12월 22일. Bluetooth SIG(A2DP 1.4.1·LC3), Apple Support, Sony LDAC, Qualcomm aptX, 삼성전자, Android Developers의 공식 자료를 확인해 정리했습니다. 픽얼리 계산값은 그 계산임을 본문에 밝혔습니다. 이 글에는 제휴 링크가 없습니다.*

5만 원짜리 LDAC 이어폰을 샀는데 아이폰에 붙이니 소리가 그대로인 것 같습니다. 흔히 있는 일이고, 이어폰 고장도 아닙니다. **아이폰은 LDAC을 지원하지 않아 AAC로 연결**되기 때문입니다. 반대로 안드로이드폰에서 LDAC을 켜 두지 않아 SBC로 듣는 경우도 많습니다.

코덱(Codec)은 음원을 블루투스로 보내기 전에 **압축(인코딩)** 하고 이어폰에서 **풀어내는(디코딩)** 방식입니다. 같은 이어폰도 코덱이 바뀌면 전송량이 3배까지 차이 납니다. 이 글은 세 가지를 정리합니다. ① 코덱마다 무엇이 얼마나 다른지, ② 내 폰에서 코덱을 어떻게 확인·변경하는지, ③ 코덱이 높으면 정말 음질이 좋아지는지. LDAC이 들어간 [에디파이어 EvoBuds](/articles/edifier-evobuds-ai-translator)나 [에어팟 프로 3](/articles/airpods-pro-3-mfhp4kha) 같은 실제 제품의 스펙을 읽는 기준으로도 쓰면 됩니다.

![블루투스 코덱별 최대 전송량 — SBC 328~345에서 LDAC 990·aptX Lossless 1,000까지 (도해 = 픽얼리)](bt-fig-bitrate.png)

## 1. 한눈에 — 코덱 비교표

| 코덱 | 최대 전송량 | 해상도·특징 | 주로 쓰는 곳 |
|---|---|---|---|
| **SBC** | 328kbps(44.1kHz) · 345kbps(48kHz), 스테레오 상한 512kbps | 48kHz/16bit | A2DP 의무 — 모든 기기 |
| **AAC** | 구현에 따라 다름 (애플 iTunes Plus 256kbps AAC) | 44.1/48kHz | iPhone·AirPods, 안드로이드도 지원 |
| **LC3** (LE Audio) | 16~320kbps(10ms) · 426.7kbps(7.5ms) | 8~48kHz, 16/24/32bit | LE Audio 기기, Android 13+ |
| **aptX** | 384kbps(48kHz) · 352kbps(44.1kHz) | 16bit | aptX 라이선스 기기 |
| **aptX Adaptive** | 276~420kbps 가변 | 24bit, 지연 약 50~80ms | Snapdragon Sound 계열 |
| **SSC** (삼성) | 88~512kbps 가변 | SSC-UHQ 24bit/96kHz | Galaxy폰 + Galaxy Buds |
| **aptX HD** | 576kbps(48kHz) · 529kbps(44.1kHz) | 24bit/48kHz | aptX HD 기기 |
| **LDAC** (소니) | 330 / 660 / 990kbps | 96kHz/24bit | 소니·안드로이드 |
| **aptX Lossless** | ~1Mbps | 16bit/44.1kHz CD 무손실 | Snapdragon Sound 계열 |

표의 숫자는 **같은 조건의 시험이 아닙니다**. SBC는 A2DP가 정한 규격의 권장 설정과 상한, LDAC은 최고 전송량(주변 전파에 따라 자동으로 330/660/990kbps를 오갑니다), AAC는 구현마다 다른 값입니다. 그러니 '어느 코덱이 몇 배 좋다'가 아니라 **어느 쪽이 더 많은 데이터를 보낼 수 있고, 내 기기 조합에서 켜지는가**로 읽으십시오.

## 2. 코덱은 어디에 끼어 있나 — 소리 경로와 A2DP

음원은 폰에서 코덱으로 압축돼 블루투스를 지나 이어폰에서 풀리고, 드라이버로 나옵니다. 이때 폰과 이어폰이 연결되는 규격이 **A2DP(Advanced Audio Distribution Profile)** 입니다.

Bluetooth SIG의 A2DP 1.4.1(2025년 6월 30일 채택)은 코덱 지원을 이렇게 나눕니다.

| 구분 | 코덱 | 의미 |
|---|---|---|
| 의무(M) | **SBC** | 모든 A2DP 기기가 인코더·디코더를 가져야 함 |
| 선택(O) | MPEG-1,2 Audio · **MPEG-2,4 AAC** · ATRAC · MPEG-D USAC | 양쪽이 지원하면 쓸 수 있음 |
| 제조사 규격 | aptX·LDAC·SSC 등 | Vendor Specific A2DP 또는 별도 규격 |

즉 아무리 좋은 이어폰이라도 **폰이 같은 코덱을 지원하지 않으면 한 단계 아래(대개 AAC 또는 SBC)로 내려갑니다**. '폰이 되는데 이어폰이 안 됨' 또는 그 반대의 경우가 생기는 이유입니다.

![코덱은 폰과 이어폰이 둘 다 지원해야 켜집니다 — SBC 의무와 자동 협상 (도해 = 픽얼리)](bt-fig-route.png)

예를 들어 이렇게 갈립니다.

- **iPhone + LDAC 이어폰** → AAC. 아이폰에 LDAC·aptX가 없기 때문입니다.
- **Galaxy폰 + Galaxy Buds** → SSC / SSC-UHQ. 삼성 기기끼리만 쓰는 코덱입니다.
- **안드로이드폰 + LDAC 이어폰** → LDAC. 단, 폰·이어폰 모두 LDAC을 지원하고 설정에서 켜져 있어야 합니다.

## 3. 코덱별로 무엇이 다른가

### 3-1. SBC — '일단 연결된다'의 기준

SBC는 A2DP의 의무 코덱으로, 모든 블루투스 오디오 기기에 들어 있습니다. A2DP 1.4.1이 권장하는 High Quality 설정은 **44.1kHz 조인트 스테레오 328kbps, 48kHz 345kbps**이고, 프로필의 상한은 스테레오 512kbps·모노 320kbps입니다. 48kHz/16bit까지 다루지만 구현이 단순해 고음의 결이 뭉개지기 쉽습니다. "연결은 되는데 소리가 밋밋하다"면 가장 먼저 의심할 자리입니다.

### 3-2. AAC — 아이폰의 기본값

AAC는 A2DP에서 선택 코덱(MPEG-2 AAC LC는 필수)이고, 애플 기기와 에어팟이 쓰는 코덱입니다. 애플은 지원 문서에서 "에어팟은 Apple AAC 블루투스 코덱을 사용하지만, 블루투스 연결은 무손실이 아니다"라고 밝힙니다. 애플이 파는 음원(iTunes Plus)은 **256kbps AAC**입니다.

아이폰은 설정에 코덱을 고르는 항목이 없고 **AAC와 SBC만** 씁니다. 그래서 LDAC 이어폰을 아이폰에 붙여도 AAC로 동작합니다. (What Hi-Fi·SoundGuys도 아이폰은 AAC·SBC이며 사용자가 바꿀 수 없다고 정리합니다.)

### 3-3. aptX — 퀄컴 계열 네 가지

퀄컴 공식 페이지(aptx.com) 기준으로 aptX 계열은 이렇게 나뉩니다.

| 코덱 | 비트레이트 | 비트 깊이·샘플링 | 메모 |
|---|---|---|---|
| aptX | 384kbps(48kHz) · 352kbps(44.1kHz) | 16bit | 기본형 |
| aptX HD | 576kbps(48kHz) · 529kbps(44.1kHz) | 24bit/48kHz | 고음질형 |
| aptX Adaptive | 276~420kbps 가변 | 24bit | 지연 약 50~80ms, 게임·영상용 |
| aptX Lossless | ~1Mbps | 16bit/44.1kHz | CD 무손실(bit-for-bit exact), Snapdragon Sound |

aptX Adaptive는 주변 전파 상황과 콘텐츠에 따라 비트레이트를 조절하고, 제품 브리프에는 시스템 지연이 약 50~80ms로 적혀 있습니다. aptX Lossless는 2021년 8월 퀄컴 발표 기준 **CD(16bit/44.1kHz) 무손실**을 Bluetooth High Speed Link와 함께 ~1Mbps로 보내는 기능입니다. 다만 폰과 이어폰이 모두 Snapdragon Sound 계열이어야 합니다.

### 3-4. LDAC — 소니, 최대 990kbps

소니 LDAC 공식 사이트는 **최대 990kbps, 최대 96kHz/24bit**를 내세우며, SBC(328kbps·44.1kHz)보다 약 **3배 많은 데이터**를 보낸다고 설명합니다. 990kbps는 'Hi-Res Audio Wireless' 인증 요건이기도 합니다.

전송 품질은 **Best Effort** 방식으로 주변 전파에 따라 **330 / 660 / 990kbps** 사이를 자동으로 오갑니다. 그래서 안드로이드 개발자 옵션에서 LDAC을 골랐더라도 실제로는 660이나 330kbps로 떨어져 있을 수 있습니다. 끊김이 잦으면 990에 집착하기보다 660·330이나 다른 코덱이 낫습니다.

### 3-5. LC3와 LE Audio — 블루투스의 다음 세대

지금까지의 블루투스 오디오는 'Classic Audio'(BR/EDR) 위에 있었고, **LE Audio**는 블루투스 저전력(Low Energy) 라디오 위에서 동작하는 새 오디오 구조입니다. 여기에 들어가는 코덱이 **LC3**입니다.

- LC3 명세(v1.0, 2020-09-15) 기준 한 채널 비트레이트는 **16~320kbps(10ms 프레임), 21.3~426.7kbps(7.5ms 프레임)**, 샘플링은 8~48kHz, 비트 깊이는 16/24/32bit입니다.
- Bluetooth SIG는 "LC3가 **SBC보다 50% 낮은 비트레이트에서도 음질이 더 낫다**"는 청취 시험 결과를 소개합니다.
- LE Audio에는 **Auracast(하나의 소스를 여러 이어폰·보청기로 방송)**, **Multi-Stream Audio**, 보청기 지원이 더해집니다.
- Android는 **Android 13부터 LE Audio를 시스템에 내장**합니다(기기가 지원해야 함).

다만 LE Audio는 폰·이어폰이 모두 지원해야 하고, 제품에 따라 Classic Audio의 LDAC·aptX와 어느 쪽을 켤지 골라야 하는 경우도 있습니다. 'LC3 지원'이라는 문구만 보고 모든 기기에서 자동으로 켜진다고 기대하지는 마십시오.

### 3-6. SSC — 삼성 기기끼리의 코덱

삼성은 자체 코덱 **Samsung Scalable Codec(SSC)** 을 Galaxy폰과 Galaxy Buds에 넣었습니다. 삼성 공식 안내(2020년) 기준으로 주변 Wi-Fi 간섭을 살펴 **88~512kbps** 사이에서 비트레이트를 바꾸며, UHQ 오디오로 **24bit/96kHz**까지 보냅니다.

Galaxy Buds3의 스펙 표에는 오디오 코덱이 **AAC·SBC·SSC·SSC-UHQ**로 적혀 있고, 2026년 Galaxy Buds4 안내에서는 SSC-UHQ(24bit/96kHz)가 **One UI 6.1.1 이상의 해당 Galaxy 기종**에서만 되고 기본은 꺼져 있으며 One UI 8.0부터는 폰 설정에서, 그 이전은 Galaxy Wearable 앱에서 켠다고 적습니다. 다른 제조사 폰에 붙이면 AAC로 동작합니다.

## 4. 블루투스는 왜 무손실이 안 되나 — 대역폭 계산

소니 LDAC 안내문은 **블루투스 전송 한계가 약 1Mbps**라고 못 박습니다. 원본 음원은 그보다 훨씬 큽니다.

| 음원 | 계산 | 비트레이트 |
|---|---|---|
| CD (44.1kHz/16bit, 2채널) | 44,100 × 16 × 2 | **1,411kbps** |
| Hi-Res (96kHz/24bit, 2채널) | 96,000 × 24 × 2 | **4,608kbps** |
| 블루투스 한계 (소니 안내) | — | **약 1Mbps** |
| LDAC 최고 | — | **990kbps** |

4,608 ÷ 990 ≈ **4.65**입니다. LDAC 990kbps로도 96kHz/24bit 원본의 약 1/4.65만 보냅니다. 그래서 LDAC과 aptX HD는 '하이레조를 손실 압축으로 보내는' 코덱이고, 무손실 그 자체는 아닙니다. CD(1,411kbps)조차 SBC(345)나 LDAC(990)로는 원본 비트레이트에 못 미칩니다.

애플도 지원 문서에서 "**블루투스 연결은 무손실이 아니다**"라고 적습니다. 무손실로 들으려면 유선이 필요하고, AirPods Max(USB-C)는 USB-C 케이블로 유선 무손실이 되며, AirPods Pro 3·AirPods 4는 Apple Vision Pro와의 독점 무선 프로토콜에서만 무손실입니다. ApTX Lossless(~1Mbps)가 유일하게 CD 무손실을 표방하지만, 위 표처럼 1Mbps 안팎을 요구해 Snapdragon Sound 조합이 필요합니다.

![CD 1,411kbps와 96/24 4,608kbps, 블루투스 약 1Mbps 한계 (도해 = 픽얼리)](bt-fig-lossless.png)

## 5. 내 폰에서 코덱 확인과 변경

### 5-1. 안드로이드 — 개발자 옵션

안드로이드는 **이어폰을 연결한 상태**에서만 코덱을 고를 수 있고, 폰과 이어폰이 함께 지원하는 코덱만 활성화됩니다.

1. 이어폰을 블루투스로 먼저 연결합니다.
2. `설정 > Bluetooth > 연결된 기기의 톱니바퀴`에서 **HD 오디오** 항목을 확인합니다(제조사에 따라 이름이 다르거나 없습니다).
3. `설정 > 휴대전화 정보 > 빌드 번호`를 **7번 연속 탭**해 개발자 옵션을 엽니다.
4. `개발자 옵션 > Bluetooth 오디오 코덱`에서 SBC·AAC·aptX·aptX HD·LDAC·LC3 등 지원 목록 중 하나를 고릅니다.
5. LDAC을 골랐다면 `Bluetooth 오디오 LDAC 코덱: 재생 품질`에서 **330/660/990kbps 또는 최적(적응형)** 을 고를 수 있습니다.

목록에 없거나 회색으로 비활성화된 코덱은 그 조합이 지원하지 않는 것입니다. 이어폰 전용 앱에서 HD 오디오·LDAC을 따로 켜야 하는 모델도 있습니다(예: 에디파이어는 앱의 HD 오디오 설정에서 켜고 다시 페어링하는 경우가 있다고 안내합니다).

### 5-2. 아이폰 — 고를 수 없습니다

아이폰에는 블루투스 코덱을 고르는 화면이 없습니다. 애플은 에어팟이 AAC를 쓰며 블루투스 연결은 무손실이 아니라고 밝힙니다. 제3자 이어폰도 iPhone에서는 AAC·SBC 중 자동으로 연결되고, LDAC 이어폰이라 해도 AAC로 동작합니다.

### 5-3. Galaxy + Galaxy Buds — SSC/UHQ

Galaxy폰과 Galaxy Buds를 쓰면 SSC가 쓰입니다. SSC-UHQ(24bit/96kHz)는 기본값이 꺼져 있고 **One UI 8.0**부터는 `설정 > 연결 > 연결된 Buds > 음질과 효과 > 고급 음질 옵션 > UHQ 오디오`, 그 이전 버전은 **Galaxy Wearable 앱**에서 켭니다(2026년 3월 삼성 일본 안내 기준).

![아이폰은 코덱을 못 고르고, 안드로이드는 개발자 옵션에서 (도해 = 픽얼리)](bt-fig-settings.png)

## 6. 코덱 숫자가 높으면 무조건 좋은가

아닙니다. 코덱 하나만 바꿔도 좋아질 수 있지만, 실제 체감은 여러 조건이 겹칩니다.

1. **음원의 질.** 애플뮤직 일반 스트리밍은 256kbps AAC, 유튜브 뮤직은 저용량 AAC 계열입니다. 원본이 그 수준이면 LDAC 990을 켜도 늘어나는 데이터는 없습니다. 무손실(ALAC·FLAC) 원본이 있어야 코덱 차이가 드러납니다.
2. **전파 환경.** LDAC 990kbps는 전파에 민감합니다. 실제로는 Best Effort가 330/660으로 내려가는 경우가 많습니다. 2.4GHz Wi-Fi와 전자레인지·무선 도킹이 같은 대역을 쓰니, 공유기 채널은 [와이파이 채널·공유기 위치 가이드](/articles/wifi-channel-router-placement-guide)를 보고 확인하십시오.
3. **이어폰의 완성도.** 드라이버·디코더·튜닝·피팅이 큽니다. 퀄컴이 인용한 살포드대 시험(2018)은 "aptX Adaptive 420kbps와 24bit/96kHz 선형 오디오 사이에 통계적으로 유의미한 차이가 없었다"고 적습니다. 이는 퀄컴이 공개한 시험 결과이고, 역으로 말하면 **코덱 숫자만으로 들리는 소리가 결정되지는 않는다**는 뜻입니다.
4. **지연과 배터리.** 높은 비트레이트는 배터리를 더 쓰고, 게임·영상에서는 지연이 커질 수 있습니다. 영상 동기화가 필요하면 게임 모드·저지연 코덱(aptX Adaptive·LC3)을 봅니다.
5. **연결 안정성.** 990kbps에서 끊김이 잦으면 660·330으로 낮추거나 AAC가 더 낫습니다.

## 7. 끊김·지연이 생기면 — 점검 순서

1. **코덱을 한 단계 낮춥니다.** LDAC 990 → 660/330 또는 적응형, aptX HD → aptX Adaptive.
2. **폰과 이어폰 사이를 비웁니다.** 2.4GHz Wi-Fi·전자레인지·무선 수신기와 거리를 두고, 공유기는 [와이파이 채널 가이드](/articles/wifi-channel-router-placement-guide)대로 채널을 옮깁니다.
3. **이어폰 앱·펌웨어를 업데이트**하고, 앱에서 HD 오디오·LDAC 설정을 확인합니다.
4. **멀티포인트를 끄거나 다른 기기 연결을 해제**합니다. 폰과 노트북을 동시에 물리면 끊김·음질 저하가 생기기 쉽습니다.
5. **지연 모드·게임 모드**를 켭니다.
6. **페어링을 지우고 다시 연결**하거나 초기화합니다.
7. 차량에서 **무선 카플레이 동글**을 쓴다면 블루투스가 아니라 와이파이 대역폭 문제인 경우가 많습니다. [무선 카플레이 동글 끊김 가이드](/articles/wireless-carplay-dongle-disconnect-guide)를 보십시오.

## 8. 스펙 표에서 볼 것 — 이어폰 고르기 체크리스트

1. **Bluetooth codec 항목**: SBC·AAC는 기본이고, **LDAC·aptX·LC3**가 적혀 있는지 봅니다. 폰과 같은 코덱이 있어야 켜집니다.
2. **블루투스 버전(5.3·6.0)보다 코덱·LE Audio(Auracast) 지원 여부**가 음질에 직접 영향을 줍니다.
3. **멀티포인트**: 폰과 노트북을 번갈아 쓰는지 여부.
4. **지연시간·게임 모드**: 영상·게임을 주로 보는지.
5. **배터리**: 단독·케이스 합계 시간과 ANC 켰을 때의 감소분.
6. **KC 인증**: 블루투스 이어폰은 전파 적합성평가 대상입니다. 조회법은 [알리 전자제품 KC 인증 조회 가이드](/articles/kc-cert-check-overseas-electronics)에 정리했습니다.
7. **실제 제품 예시**: [에디파이어 EvoBuds](/articles/edifier-evobuds-ai-translator)는 LDAC·블루투스 6.1·멀티포인트를 5만 원대에 담았고, [에어팟 프로 3](/articles/airpods-pro-3-mfhp4kha)는 Bluetooth 5.3에 Apple AAC 조합입니다. 같은 LDAC 이어폰도 아이폰에서는 AAC, 안드로이드에서는 LDAC이 된다는 점을 기억하십시오.

## 9. 자주 묻는 질문

**Q. 아이폰에 LDAC 이어폰을 연결하면 어떻게 되나요?**
AAC로 연결됩니다. 아이폰은 LDAC·aptX를 지원하지 않고, 설정에서 바꿀 수도 없습니다. 소니 LDAC은 안드로이드폰에서만 켜집니다(애플 기기는 AAC·SBC).

**Q. 안드로이드 개발자 옵션에 LDAC이 안 보입니다.**
이어폰을 먼저 연결한 뒤 다시 확인하십시오. 연결 전에는 목록이 비어 있거나 흐리게 보입니다. 연결한 뒤에도 없으면 폰 또는 이어폰이 LDAC을 지원하지 않는 조합입니다. 삼성폰은 SSC, 픽셀·일부 제조사는 aptX가 빠져 있는 등 폰마다 지원 목록이 다릅니다.

**Q. 코덱을 바꿨더니 소리가 끊깁니다.**
한 단계 낮추십시오. LDAC 990kbps는 전파 간섭에 약해 660/330이나 적응형이 오히려 안정적입니다. 폰과 이어폰의 거리, 2.4GHz Wi-Fi 혼잡도 확인은 [와이파이 가이드](/articles/wifi-channel-router-placement-guide)를 보십시오.

**Q. 블루투스로 무손실 음악을 들을 수 없나요?**
애플은 "블루투스 연결은 무손실이 아니다"라고 밝히고, 소니도 블루투스 한계를 약 1Mbps로 적습니다. CD(1,411kbps)·하이레조(4,608kbps)를 그대로 보낼 수 없습니다. 무손실은 유선(USB-C 등)이나, AirPods Max(USB-C)·Vision Pro 같은 별도 경로가 필요합니다. aptX Lossless는 CD(16bit/44.1kHz) 무손실을 ~1Mbps로 표방하지만 Snapdragon Sound 조합이 필요합니다.

**Q. aptX와 LDAC 중 뭐가 좋나요?**
둘 다 지원되는 이어폰이라면 LDAC(최대 990kbps)의 전송량이 더 큽니다. 다만 주변 전파가 나쁘면 LDAC이 330/660으로 내려가거나 끊기고, aptX Adaptive는 276~420kbps로 유연하게 조절합니다. 폰과 이어폰이 둘 다 지원하는 것 중에서 연결이 안정적인 쪽을 고르십시오.

**Q. LC3·LE Audio를 꼭 사야 하나요?**
Android 13부터 LE Audio가 내장되지만, 폰과 이어폰이 모두 지원해야 켜집니다. Auracast(여러 이어폰에 동시 방송)·게임 지연·배터리에서 이점이 있고, SBC보다 낮은 비트레이트로 같은 음질을 목표로 합니다. 아직은 제품별 지원이 갈리므로 '있으면 좋은 옵션'으로 보되, 코덱 이름보다 현재 쓰는 폰과의 조합을 우선 확인하십시오.

**Q. 멀티포인트와 코덱은 관계가 있나요?**
별개 기능입니다. 멀티포인트는 두 기기에 동시에 연결해 두는 기능이고, 코덱은 한 연결의 압축 방식입니다. 멀티포인트를 켜면 일부 제품에서 고음질 코덱이 제한되는 경우가 있으니 메뉴얼을 확인하십시오.

## 10. 참고 자료 (2026년 12월 22일 확인)

- Bluetooth SIG, Advanced Audio Distribution Profile 1.4.1 (2025-06-30) — SBC 의무(Table 4.1), SBC 권장 설정 비트레이트 328/345kbps(Table 4.7), 상한 스테레오 512·모노 320kbps — https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/a2dp_v1-4-1_1752513648/A2DP_v1.4.1/out/en/index-en.html
- Bluetooth SIG, Low Complexity Communication Codec 1.0.1 (2024-07-02) — LC3 명세, 16~320kbps(10ms)·21.3~426.7kbps(7.5ms), 8~48kHz — https://www.bluetooth.com/specifications/specs/low-complexity-communication-codec-1-0-1/
- Bluetooth SIG, Performance Characterization of the Low Complexity Communication Codec (2023-06-13) — LC3 비트레이트 16~320kbps — https://www.bluetooth.com/wp-content/uploads/2023/07/LC3Characterization_WP.pdf
- Bluetooth SIG, LE Audio — LC3, Auracast 방송, Multi-Stream, 보청기, "SBC보다 50% 낮은 비트레이트" — https://www.bluetooth.com/learn-about-bluetooth/recent-enhancements/le-audio/
- Bluetooth SIG Blog, A technical overview of LC3 (2020-11-02) — LC3 샘플링 8~48kHz, 비트 깊이 16/24/32bit — https://www.bluetooth.com/blog/a-technical-overview-of-lc3/
- Android Developers, Features and APIs Overview (Android 13) — Android 13 LE Audio 내장 — https://developer.android.com/about/versions/13/features
- Android Authority, Android's hidden Bluetooth codec menu explained (2026-09-15) — 개발자 옵션 Bluetooth audio codec·LDAC 재생 품질, 기기별 코덱 차이 — https://www.androidauthority.com/android-hidden-bluetooth-codec-menu-explained-3701480/
- XDA Developers, How to check supported Bluetooth Audio Codecs on Android (2022-07-04) — HD 오디오 토글, 개발자 옵션 경로 — https://www.xda-developers.com/how-to-check-and-change-bluetooth-codec-android/
- Apple Support, About lossless audio in Apple Music (2026-09-29) — 에어팟 AAC, 블루투스는 무손실 아님, AirPods Max USB-C 유선 무손실, AirPods 4/Pro 3 Vision Pro 무손실 — https://support.apple.com/en-gb/118295
- Apple Support, Play lossless audio in Music on iPhone — 에어팟 AAC·블루투스 무손실 불가 — https://support.apple.com/guide/iphone/play-lossless-audio-iph14e213417/ios
- Apple Support, Intro to the iTunes Store — iTunes Plus 256kbps AAC — https://support.apple.com/guide/music/intro-to-the-itunes-store-mus3e2346c2/mac
- Sony, LDAC developer site — 최대 990kbps, 96kHz/24bit, SBC 328kbps 대비 약 3배, Best Effort 330/660/990 — https://www.sony.co.jp/en/Products/LDAC/
- Sony, LDAC site for end-users — 블루투스 한계 약 1Mbps, Hi-Res 4.6Mbps, 330/660/990 — https://www.sony.co.jp/en/Products/LDAC/info/
- Qualcomm, How Qualcomm aptX Audio Works — aptX 384kbps@48kHz·325kbps@44.1kHz, aptX Low Latency 352kbps, aptX HD 570kbps, aptX Adaptive 276~420kbps — https://www.aptx.com/about-aptx
- Qualcomm, aptX HD — 576kbps(48kHz), 24bit/48kHz — https://www.aptx.com/aptx-hd
- Qualcomm, aptX Adaptive — 지연 약 80ms, 279~420kbps — https://www.aptx.com/aptx-adaptive
- Qualcomm, aptX Adaptive product brief — 시스템 지연 약 50~80ms, 279~420kbps — https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/aptx-adaptive-product-brief_87-ce932-1.pdf
- Qualcomm Newsroom, Qualcomm adds Bluetooth Lossless Audio Technology to Snapdragon Sound (2021-08-31) — aptX Lossless ~1Mbps, 16bit/44.1kHz CD 무손실 — https://www.qualcomm.com/news/releases/2021/09/qualcomm-adds-bluetooth-lossless-audio-technology-snapdragon-sound
- Samsung India, What is scalable codec? (2020-10-29) — SSC 88~512kbps, UHQ 24bit/96kHz — https://www.samsung.com/in/support/mobile-devices/what-is-scalable-codec/
- Samsung UK, What are scalable audio codes and UHQ audio options? (2020-12-18) — SSC Wi-Fi 간섭 분석·가변 비트레이트 — https://www.samsung.com/uk/support/mobile-devices/what-are-scalable-audio-codes-and-ultra-high-quality-audio-options/
- Samsung UK, Galaxy Buds3 사양 — Audio Codec AAC, SBC, SSC, SSC-UHQ, 24bit/96kHz — https://www.samsung.com/uk/audio-sound/galaxy-buds/galaxy-buds3-silver-sm-r530nzaaeua/
- Samsung Malaysia, Galaxy Buds4 FAQ — SSC-UHQ 24bit/96kHz, One UI 6.1.1+, 기본 꺼짐, One UI 8.0부터 폰 설정 — https://www.samsung.com/my/audio-sound/galaxy-buds4-pro/buy/
- Samsung Japan, ハイレゾとは？スマホで音楽を楽しむ方法 (2026-03-17) — SSC-UHQ 96kHz/24bit, Galaxy S23 이후 LE Audio·Auracast — https://www.samsung.com/jp/explore/special/smartphone-music/
- What Hi-Fi?, What are the best Bluetooth codecs? (updated 2024-11-15) — 아이폰 AAC·SBC, 전환 불가 — https://www.whathifi.com/advice/what-are-the-best-bluetooth-codecs-aptx-aac-ldac-and-more-explained
- SoundGuys, Bluetooth codec support on headphones (2022-10-21) — iOS는 코덱 변경 불가 — https://www.soundguys.com/bluetooth-codec-support-headphones-61989/
- 픽얼리 확인 자료 — [에디파이어 EvoBuds](/articles/edifier-evobuds-ai-translator), [에어팟 프로 3](/articles/airpods-pro-3-mfhp4kha), [알리 KC 인증 가이드](/articles/kc-cert-check-overseas-electronics), [와이파이 채널·공유기 가이드](/articles/wifi-channel-router-placement-guide), [무선 카플레이 동글 끊김 가이드](/articles/wireless-carplay-dongle-disconnect-guide)

※ 이 글은 일반 정보이며 특정 기기의 음질을 보장하지 않습니다. AAC 비트레이트와 제조사 시험 결과는 구현·시험 조건에 따라 다르고, 코덱 이름과 설정 경로는 기기·OS 버전에 따라 다르니 내 기기의 설정 화면에서 확인하십시오.

---

### 태그
#블루투스코덱 #LDAC #AAC #aptX #LEAudio #LC3 #SBC #아이폰블루투스코덱 #블루투스오디오코덱 #개발자옵션 #무선이어폰 #픽얼리가이드
