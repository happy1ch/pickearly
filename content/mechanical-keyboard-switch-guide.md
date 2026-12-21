---
slug: mechanical-keyboard-switch-guide
cat: guide
title: "기계식 키보드 스위치 고르는 법 — 적축·갈축·청축·은축과 핫스왑"
short_title: |
  적축·갈축·청축·흑축
  45~60cN과 2mm의 차이
  핫스왑·폴링 8kHz까지
excerpt: "체리 MX 공식 스펙으로 보면 적축(Red)은 45cN·2.0mm, 갈축(Brown)은 55cN, 청축(Blue)은 60cN·2.2mm, 흑축(Black)은 60cN입니다. 은축(Speed)은 1.2mm에서 눌려 최대 40% 빠르고, 2023년 MX2A는 공장 윤활·배럴 스프링으로 1억 회를 보증합니다. 핫스왑 3핀·5핀 구분, 폴링레이트 1,000Hz(1ms)·8,000Hz(0.125ms), 홀 이펙트 0.1mm 조절, 1억 회를 입력량으로 환산한 연수를 정리했습니다. 제휴 링크 없는 가이드입니다."
date: 2026-12-21
updated: 2026-12-21
thumb: assets/images/thumb-kb-switch.png
thumb_alt: "기계식 키보드 스위치 고르는 법 — 적축·갈축·청축·은축과 핫스왑 (픽얼리 구매 가이드)"
og: assets/og/og-kb-switch.png
tags:
  - "기계식 키보드 축"
  - "적축 갈축 차이"
  - "청축"
  - "흑축"
  - "은축"
  - "체리 MX"
  - "MX2A"
  - "키보드 핫스왑"
  - "3핀 5핀"
  - "폴링레이트"
  - "8000Hz"
  - "홀 이펙트"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 21일이고, 체리(CHERRY) MX2A·MX Low Profile 공식 제품 페이지와 데이터시트, 체리 보도자료·블로그, Gateron 공식 스펙표와 블로그, Wooting·Razer·Keychron·Glorious·Kailh 공식 안내를 확인해 정리했습니다. 판매 페이지의 축 표기와 실제 스위치·펌웨어는 제품마다 다를 수 있습니다."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "색이 아니라 <b>구조</b>가 먼저입니다. 적축·흑축은 <b>리니어(걸림 없음)</b>, 갈축은 <b>택타일(걸림 있음)</b>, 청축은 <b>택타일+클릭 소리</b>입니다. 동작 힘은 적축 45cN, 갈축 55cN, 청축·흑축 60cN입니다(체리 MX 공식)."
  - "<b>은축(Speed)</b>은 45cN에 <b>1.2mm</b> 만에 눌려(일반 2.0mm) 체리는 MX Red보다 <b>최대 40% 빠르다</b>고 설명합니다. 2023년 <b>MX2A</b>는 공장 윤활·배럴 스프링으로 <b>1억 회</b>를 보증하고, 청축만 윤활 없이 클릭을 유지합니다."
  - "<b>핫스왑</b>은 보드가 <b>3핀인지 5핀인지</b> 확인해야 하고, <b>폴링레이트 1,000Hz는 1ms, 8,000Hz는 0.125ms</b>입니다. 8,000Hz와 Rapid Trigger는 홀 이펙트 같은 <b>아날로그 스위치</b>에서 의미가 큽니다."
featured: false
order: 0
draft: false
---

# 기계식 키보드 스위치 고르는 법 — 적축·갈축·청축·은축과 핫스왑

*기준일 2026년 12월 21일. 체리·Gateron·Wooting·Razer·Keychron·Glorious·Kailh 공식 자료를 확인해 정리했습니다. 픽얼리 계산값은 그 계산임을 본문에 밝혔습니다. 이 글에는 제휴 링크가 없습니다.*

기계식 키보드 상세 페이지에는 '적축', '45g', '2.0mm', '핫스왑', '8,000Hz'가 한꺼번에 적혀 있습니다. 그런데 이 숫자들은 **서로 다른 층**의 이야기입니다. 색 이름이 가리키는 것은 **구조(리니어·택타일·클리키)** 이고, 그 위에 **힘(cN)과 이동 거리(mm)**, **연결 방식(핫스왑·폴링레이트)** 이 얹힙니다.

이 글은 체리가 공개한 MX2A 공식 스펙을 기준표로 삼아, ① 적축·갈축·청축·흑축·은축이 실제로 어떻게 다른지, ② 2023년 MX2A에서 무엇이 바뀌었는지, ③ 핫스왑 3핀·5핀과 폴링레이트·홀 이펙트를 어떻게 읽는지, ④ 1억 회 내구성이 내 입력량으로 몇 년인지 정리합니다.

![체리 MX 공식 스펙 — 적축 45cN, 갈축 55cN, 청축·흑축 60cN (도해 = 픽얼리)](kbd-fig-switches.png)

## 1. 한눈에 — 체리 MX 공식 스펙 표

체리 MX2A 제품 페이지가 밝히는 수치는 이렇습니다. **1cN ≈ 1gf**로 보면 됩니다(체리 블로그도 45cN을 "45 grams"로 설명합니다).

| 축 | 구조 | 동작 힘 | 프리트래블 | 토탈 트래블 | 내구성 |
|---|---|---|---|---|---|
| **Red 적축** | 리니어 | 45cN | 2.0mm | 4.0mm | > 1억 회 |
| **Brown 갈축** | 택타일 | 55cN | 2.0mm | 4.0mm | > 1억 회 |
| **Blue 청축** | 택타일+클릭 | 60cN | 2.2mm | 4.0mm | > 5,000만 회 |
| **Black 흑축** | 리니어 | 60cN | 2.0mm | 4.0mm | > 1억 회 |
| **Speed Silver 은축** | 리니어 | 45cN | 1.2mm | 3.4mm | > 1억 회 |
| **Silent Red 저소음 적축** | 리니어·저소음 | 45cN | 1.9mm | 3.7mm | > 5,000만 회 |
| **Low Profile Red** | 리니어 | 45cN | 1.2mm | 3.2mm | > 1억 회 |
| **Low Profile Speed** | 리니어 | 45cN | 1.0mm | 3.2mm | > 1억 회 |

표를 읽을 때 한 가지 조심할 점이 있습니다. **체리 제품 페이지의 '동작 힘'과 데이터시트의 '작동 힘·압력점 힘'이 같은 항목이 아닙니다.** 갈축은 페이지에 55cN으로 적히지만 데이터시트에는 작동(접점) 힘 45cN·압력점 힘 55cN으로 나뉘어 있고, 청축도 페이지 60cN·데이터시트 작동 50cN·압력점 60cN입니다. 다른 브랜드와 비교할 때는 **같은 항목의 숫자**를 맞춰야 합니다.

클론 브랜드는 gf 단위와 공차를 함께 표기합니다. Gateron G Pro 3.0 공식 표는 White 38±15gf, Silver 45±15gf(1.2mm), Red 45±15gf(2.0mm), Yellow 50±15gf(2.0mm), Brown 55±15gf(택타일), Blue 60±15gf(클리키, 2.3mm), Black 60±15gf이고, Blue를 뺀 나머지는 공장 윤활이 되어 있습니다.

## 2. 색이 아니라 구조 — 리니어·택타일·클리키

| 구조 | 누를 때 느낌 | 체리 대표 축 | 어울리는 용도 |
|---|---|---|---|
| **리니어** | 걸림 없이 일직선으로 내려감 | Red(적), Black(흑), Speed Silver(은), Silent Red | 게임 전반, 조용한 타이핑 |
| **택타일** | 중간에 작은 걸림(범프)이 손끝에 느껴짐 | Brown(갈) | 사무실, 게임과 타이핑 겸용 |
| **클리키** | 걸림 + '찰칵' 소리 | Blue(청) | 소리가 나도 되는 개인 공간 |
| **저소음** | 리니어·택타일에 댐퍼를 넣어 소음을 줄임 | Silent Red, Silent Black | 도서관·공용 사무실 |

체리의 2017년 블로그는 네 가지 인기 축을 이렇게 소개합니다. **MX Red**는 "게이머에게 인기 있는 리니어, 45cN에 2mm에서 작동", **MX Brown**은 "걸림은 있지만 클릭은 없는 택타일, 55cN·2mm, 조용해서 사무용으로 선호", **MX Blue**는 "소리가 나는 택타일, 60cN·2.2mm, 오픈 오피스에는 최적이 아님", **MX Black**은 "리니어지만 60cN으로 무거워 정확성을 중시하는 RTS 게이머·매장용"이라고 적습니다.

**Low Profile(로우 프로파일)** 은 구조라기보다 높이입니다. 전체 높이가 **11.9mm**로 표준 MX보다 약 **35% 얇아** 노트북과 슬림 키보드에 들어갑니다.

**Gateron(가테론)** 같은 클론에서는 색 이름이 조금 다릅니다. 대표적인 **Yellow(옐로우)** 는 리니어 50±15gf로 적축(45gf)보다 살짝 무겁고, White는 38±15gf로 더 가볍습니다. 이름이 같아도 브랜드마다 스프링과 하우징이 달라 손맛이 같지 않다고 Gateron도 밝힙니다.

## 3. 힘과 이동 거리 — 45cN, 55cN, 60cN과 2.0·1.2·1.0mm

**프리트래블(pre-travel)** 은 키가 내려가기 시작해 접점이 닿기(작동하기)까지의 거리, **토탈 트래블(total travel)** 은 끝까지 눌렀을 때의 거리입니다. 표준 MX는 **2.0mm에서 작동하고 4.0mm까지** 내려갑니다.

- **MX Speed Silver(은축)**: 45cN, **1.2mm** 작동·3.4mm 토탈. 체리는 "MX Red보다 최대 **40% 빠르다**"고 설명합니다.
- **MX Silent Red**: 45cN, 1.9mm 작동·3.7mm 토탈. 댐퍼로 소음을 줄인 저소음 리니어.
- **MX Low Profile Red**: 45cN, 1.2mm 작동·3.2mm 토탈, 높이 11.9mm.
- **MX Low Profile Speed**: 45cN, **1.0mm** 작동·3.2mm 토탈. 체리 제품군에서 가장 짧은 작동점입니다.

![프리트래블과 토탈 트래블 — 표준 2.0/4.0mm부터 로우프로파일 1.0/3.2mm까지 (도해 = 픽얼리)](kbd-fig-travel.png)

| 상황 | 먼저 볼 것 | 추천 축 |
|---|---|---|
| FPS 게임, 빠른 반응 | 짧은 프리트래블·리니어 | Speed Silver(은축), 홀 이펙트 |
| 문서·사무, 공용 공간 | 소음·가벼운 무게 | Brown(갈축), Silent Red, Red(적축) |
| 타건 소리를 즐기는 개인 공간 | 클릭감 | Blue(청축) |
| 실수로 누르는 게 잦다 | 무거운 리니어 | Black(흑축) 60cN |
| 노트북·슬림 키보드 | 높이 | Low Profile Red·Speed |

다만 Gateron의 설명처럼 **동작 힘 하나가 전체 느낌을 결정하지는 않습니다.** 같은 50gf라도 스프링 강성이 다르면 끝까지 눌렀을 때의 힘(바텀아웃)이 달라지고, 공차 ±15gf 안에서 스위치마다 조금씩 다릅니다. 숫자는 출발점이고, 최종 판단은 타건 샘플이나 리뷰로 하는 편이 정확합니다. 특히 **1.0~1.2mm 은축**은 손가락이 스치기만 해도 눌릴 수 있어 오타가 늘 수 있습니다.

## 4. 2023년 MX2A — 체리가 바꾼 것

체리는 2023년 8월 24일 **MX2A** 세대를 발표했습니다. 기존 MX의 외형과 골드 크로스포인트 접점은 유지하면서 내부를 다듬었습니다.

- **공장 윤활**: 곡면을 다듬고 다이아몬드 연마한 소켓 돔에 고급 윤활유를 자동으로 링 도포해, 스프링 소음과 걸림을 줄였습니다.
- **배럴 스프링**: 원통형에서 배럴(통) 형태로 바꿔 스프링이 거의 접촉 없이 움직이고 변형·긁힘을 줄였습니다.
- **크라운 리브 줄기**: 스프링을 가운데로 잡아 주는 리브를 더해 누를 때의 일관성과 소리를 맞췄습니다.
- **다이아몬드 연마 슬라이딩 면**: 상·하우징의 줄기 안내면을 연마해 부드러움을 높였습니다.
- **내구성**: 선택한 변형에서 **1억 회 이상** 키 입력을 보증합니다.
- **청축은 예외**: MX Blue는 기술적인 이유로 윤활과 배럴 스프링을 적용하지 않고 기존의 클릭 특성을 유지합니다.

MX2A 첫 탑재 키보드는 체리 XTRFY K5V2였고, 적용 축은 MX Red·Brown·Black·Speed Silver·Silent Red와 RGB 변형입니다. 제품명에 'MX2A'를 붙이지 않고 'MX Red'처럼 색 이름만 쓰는 경우도 있으니(체리의 MX2A 스위치는 제품명에서 2A를 드러내지 않습니다), 상세 페이지의 데이터시트로 세대를 확인하는 편이 안전합니다.

## 5. 핫스왑 — 3핀·5핀부터 확인합니다

**핫스왑**은 납땜 없이 스위치를 뽑고 끼우는 소켓 구조입니다. 스위치를 다른 축으로 바꾸거나, 불량 스위치를 교체할 수 있습니다. MX 호환 스위치는 아래쪽 생김새로 두 가지가 있습니다.

| 구분 | 생김새 | 보드 요구 |
|---|---|---|
| **3핀** (플레이트 마운트) | 금속 핀 2개 + 가운데 플라스틱 기둥 1개 | 대부분의 핫스왑 보드가 받음 |
| **5핀** (PCB 마운트) | 3핀 + 양옆 플라스틱 다리 2개 | 보드에 해당 구멍이 있어야 그대로 장착 |

![3핀과 5핀 스위치 — 보드에 맞게 다리를 자를지 결정합니다 (도해 = 픽얼리)](kbd-fig-hotswap.png)

실전 규칙은 이렇습니다.

- **5핀 보드 + 3핀 스위치** → 그대로 꽂습니다. 다만 키캡을 뺄 때 스위치가 소켓과 함께 더 쉽게 빠질 수 있다고 Glorious는 안내합니다.
- **3핀 보드 + 5핀 스위치** → 옆 플라스틱 다리 2개만 잘라 장착합니다. **금속 핀은 절대 자르지 않습니다.**
- **핀 수는 타건감을 바꾸지 않습니다.** 지지력만 다릅니다(Gateron). Kailh 소켓 보드는 보드 아래쪽 간섭으로 PCB 마운트 다리가 걸려 다리를 자르는 경우가 있고, 스위치를 꽂을 때 금속 핀이 휘지 않았는지 확인해야 합니다.
- Gateron은 2023년 G Pro 3.0에서 금속 핀을 더 단단하게 바꿔 핫스왑 시 핀이 휘는 문제를 줄였다고 밝힙니다. 체리 MX2A도 3핀(MX2A-…NN)·5핀(MX2A-…NW) 두 가지로 나옵니다.

픽얼리가 12월 9일 확인한 [AJAZZ AK820 유선 기계식 키보드](/articles/ajazz-ak820-gasket-keyboard)는 알리 상품 속성에 **핫스왑 Yes**, **Red Switch(적축)**, 75% 배열·PBT 키캡을 표기한 2만 원대 모델입니다. 값이 낮은 제품에서 핫스왑이 가장 큰 장점인 이유가 여기 있습니다. 축이 안 맞으면 키보드를 새로 사는 대신 스위치만 사면 됩니다.

## 6. 폴링레이트·NKRO·홀 이펙트

### 폴링레이트 — 1,000Hz는 1ms, 8,000Hz는 0.125ms

**USB 폴링**은 PC가 키보드에 새 입력이 있는지 묻는 간격입니다. 1,000Hz면 **1ms마다**, 8,000Hz면 **0.125ms마다** 묻습니다. Wooting은 80HE에서 "USB 폴링과 키보드 내부 스캔이 같은 0.125ms 주기로 돌아야 'True 8K'"라고 설명하며, USB 2.0 포트 이상이면 된다고 밝힙니다. Razer Huntsman V3 Pro 8KHz는 0.1mm 작동점·8,000Hz 조건에서 스위치가 눌린 순간부터 USB 포트까지 **평균 0.48ms**라고 주장합니다.

주의할 점은 **폴링레이트만 높다고 빨라지지 않는다**는 것입니다. Wooting의 설명처럼 PC가 자주 물어도 키보드가 그 속도로 스캔하지 못하면 소용이 없습니다. 또 1ms와 0.125ms의 차이는 사람이 체감하기 어려운 영역이라, 일반 사무·타이핑에서는 1,000Hz면 충분합니다.

### NKRO와 6키 롤오버

**NKRO(N-key rollover)** 는 여러 키를 동시에 눌러도 모두 인식되는 성질입니다. USB 키보드는 BIOS 같은 환경을 위해 **부팅 프로토콜**을 지원하는데, 이 형식은 수정키 8개와 일반키 **6개**까지만 담습니다. 운영체제가 쓰는 **HID 보고서 프로토콜**은 제한이 없어 NKRO를 구현할 수 있습니다. Corsair는 6키 롤오버와 NKRO를 구분해 설명하고, Keychron은 블루투스 모드에서 모델에 따라 **5키·6키 롤오버**, 유선 모드에서는 NKRO라고 안내합니다.

### 홀 이펙트 — 작동점을 고릅니다

**홀 이펙트 스위치**는 줄기 안의 자석과 보드 위의 자력 센서로 눌린 깊이를 아날로그로 읽습니다. Wooting Lekker 스위치 기준으로 **키마다 작동점을 0.1~4.0mm에서 0.1mm 단위로** 조절할 수 있고, 손을 되돌리는 순간 바로 리셋되는 **Rapid Trigger**는 최소 **0.1mm**까지 설정합니다. 내구 1억 회, 토탈 4.0mm, 선형(리니어)이며, 핫스왑은 **다른 Lekker 스위치끼리만** 됩니다. Razer의 아날로그 광학 스위치도 같은 계열의 기능을 제공합니다.

![폴링레이트 1,000Hz(1ms)와 8,000Hz(0.125ms), 홀 이펙트 0.1~4.0mm (도해 = 픽얼리)](kbd-fig-polling.png)

## 7. 내구성 1억 회 — 하루 1만 타면 27.4년

체리가 말하는 1억 회는 **스위치 하나**가 품질 저하 없이 견디는 키 입력 횟수입니다. 픽얼리가 하루 입력량으로 환산해 보면 이렇습니다(365일 기준, 하루 타수를 그대로 반복한다는 가정).

| 하루 입력량 | 연간 | 1억 회까지 | 5,000만 회까지 |
|---|---|---|---|
| 5,000타 | 182만 5,000타 | 54.8년 | 27.4년 |
| 10,000타 | 365만 타 | **27.4년** | 13.7년 |
| 20,000타 | 730만 타 | 13.7년 | 6.8년 |

분당 200타로 하루 50분을 치면 10,000타, 365일이면 365만 타라 1억 회까지 약 27.4년입니다. **청축과 저소음 적축은 5,000만 회** 기준이라 이 계산의 절반입니다. 다만 이 숫자는 실험실 값이고 스위치 하나에 대한 보증입니다. 실제로 먼저 닳는 것은 스위치보다 **키캡 각인·스태빌라이저·스프링**이고, 핫스왑 보드는 스위치를 반복해 뽑을 때 금속 핀이 휘는 쪽이 먼저 걱정입니다. 청축 5,000만 회도 하루 1만 타 기준 13.7년이라, 일반 사용에서 스위치 수명이 실제 교체 이유가 되는 경우는 드뭅니다.

## 8. 사기 전 10분 체크리스트

1. 원하는 느낌이 **리니어·택타일·클리키** 중 무엇인지 정했다.
2. 무게(cN·gf)를 확인했다. 적축 45cN · 갈축 55cN · 청축·흑축 60cN.
3. **프리트래블**(2.0mm / 1.2mm / 1.0mm)과 토탈 트래블을 봤다.
4. **배열**(60%·65%·75%·TKL·풀배열)과 방향키·펑션키 필요 여부를 정했다.
5. 핫스왑이면 보드가 **3핀·5핀**을 모두 받는지 확인했다.
6. **유선·2.4GHz·블루투스** 연결 방식과, 블루투스 모드의 롤오버(5~6키)를 확인했다.
7. **폴링레이트**(1,000Hz 1ms / 8,000Hz 0.125ms)가 내 용도에 필요한 숫자인지 냉정하게 봤다.
8. 키캡 재질(**PBT**가 ABS보다 번들·유분에 강함)과 한글 각인 여부를 확인했다.
9. 해외직구 키보드·스위치는 **KC 인증(R-R-)과 국내 A/S**를 확인했다 — 조회 방법은 [알리 전자제품 KC 인증 조회](/articles/kc-cert-check-overseas-electronics)에 정리했습니다.
10. 구매평에서 **채터링(한 번 누른 키가 두 번 입력됨)·인식 불량·핀 휨**을 검색했다.

PC 본체·모니터를 함께 맞추는 중이라면 [GMKtec G3S 미니PC](/articles/gmktec-g3s-mini-pc)와 [모니터 고르는 법](/articles/monitor-panel-buying-guide)도 함께 보십시오.

## 9. 자주 묻는 질문

**Q. 적축과 갈축 중 처음 사는 사람에게 뭐가 좋나요?**
취향의 문제입니다. 체리는 MX Red를 "기계식 키보드 입문자에게 첫 선택"으로 소개하고, MX Brown은 "걸림이 있어 입력이 확인되고 조용해 사무용으로 선호"한다고 설명합니다. 게임 비중이 크면 적축, 문서·업무 비중이 크면 갈축이 무난합니다.

**Q. 은축은 무조건 더 빠른가요?**
작동 거리가 2.0mm에서 1.2mm로 짧아져 체리는 MX Red보다 "최대 40% 빠르다"고 말합니다. 다만 손이 키를 스치기만 해도 눌리는 쪽이라, 빠른 반응이 필요하지 않다면 오타가 늘 수 있습니다.

**Q. 청축은 사무실에서 쓰면 안 되나요?**
체리의 2017년 안내는 MX Blue를 "소리가 나는 택타일"이라며 "오픈 오피스에는 최적이 아닌 해법"으로 꼽습니다. 공용 공간이라면 갈축이나 저소음 적축이 안전합니다.

**Q. 1억 회면 평생 쓰는 건가요?**
하루 1만 타 기준 27.4년이라는 계산이지만 실험실 값입니다. 키캡 각인, 스태빌라이저, 스프링, 핫스왑 핀 휨이 먼저 올 수 있습니다. 청축·저소음 적축은 5,000만 회 기준으로 절반입니다.

**Q. 핫스왑 키보드면 아무 스위치나 꽂아도 되나요?**
MX 호환 스위치면 대부분 됩니다. 다만 보드가 3핀만 받는 경우 5핀 스위치의 플라스틱 다리를 잘라야 하고, 홀 이펙트 키보드(Wooting)는 **다른 Lekker 스위치끼리만** 핫스왑됩니다. 꽂을 때 금속 핀이 휘지 않았는지도 확인합니다.

**Q. 8,000Hz 폴링레이트는 체감이 되나요?**
1ms와 0.125ms의 차이는 사람이 느끼기 어려운 수준입니다. 8,000Hz·Rapid Trigger가 의미 있게 작동하려면 홀 이펙트·아날로그 스위치가 받쳐 줘야 합니다(Wooting·Razer 아날로그 모델). 일반 사무·타이핑이면 1,000Hz면 충분합니다.

**Q. 같은 이름인데 값이 너무 다릅니다. 왜인가요?**
같은 '적축'이라도 체리 MX·MX2A·Gateron·저가 클론이 섞여 있고, 키캡(PBT/ABS)·보드 구조(가스켓)·핫스왑 여부·연결 방식이 다릅니다. 판매 페이지의 **스위치 브랜드와 데이터시트**를 확인하십시오.

## 참고 자료 (2026년 12월 21일 확인)

- CHERRY MX2A RED 공식 제품 페이지 — 리니어, 45cN, 2.0mm 프리·4.0mm 토탈, >1억 회 — https://www.cherry.de/en-us/product/mx2a-red
- CHERRY MX2A BROWN 공식 제품 페이지 — 택타일, 55cN, 2.0/4.0mm, >1억 회 — https://www.cherry.de/en-us/product/mx2a-brown
- CHERRY MX2A BROWN 데이터시트(사본) — 작동 45cN·압력점 55cN, 바운스 5ms, 3핀/5핀 — https://cdn.sparkfun.com/assets/6/b/7/9/b/MX2A_BROWN-Datasheet-EN_US.pdf
- CHERRY MX2A BLUE 공식 제품 페이지 — 택타일+클릭, 60cN, 2.2/4.0mm, >5,000만 회 — https://www.cherry.de/en-us/product/mx2a-blue
- CHERRY MX2A BLUE 데이터시트(사본) — 작동 50cN·압력점 60cN, 3핀(MX2A-E1NN)·5핀(MX2A-E1NW) — https://cdn-reichelt.de/documents/datenblatt/E500/CHERRY_MX2A-E1NW_DB-EN.pdf
- CHERRY MX2A BLACK 공식 제품 페이지 — 리니어, 60cN, 2.0/4.0mm, >1억 회 — https://www.cherry.de/en-us/product/mx2a-black
- CHERRY MX2A SPEED SILVER 공식 제품 페이지 — 리니어, 45cN, 1.2/3.4mm, >1억 회 — https://www.cherry.de/en-us/product/mx2a-speed-silver
- CHERRY MX2A SILENT RED 공식 제품 페이지 — 저소음 리니어, 45cN, 1.9/3.7mm, >5,000만 회 — https://www.cherry.de/en-us/product/mx2a-silent-red
- CHERRY MX LOW PROFILE 2.0 RED 공식 제품 페이지 — 45cN, 1.2/3.2mm, 높이 11.9mm, >1억 회 — https://www.cherry.de/en-us/product/mx-low-profile-2-0-red
- CHERRY MX LOW PROFILE 2.0 SPEED 공식 제품 페이지 — 45cN, 1.0/3.2mm, >1억 회 — https://www.cherry.de/en-us/product/mx-low-profile-2-0-speed
- CHERRY, CHERRY MX2A: EXCEEDING EXPECTATIONS (2023-08-24) — 공장 윤활·배럴 스프링·크라운 리브·다이아몬드 연마·1억 회·청축 예외 — https://www.cherry.de/en-us/company/news/press/article/cherry-mx2a-exceeding-expectations
- CHERRY, CHERRY MX SWITCHES AT A GLANCE (2017) — Red 45cN·2mm, Brown 55cN·2mm, Blue 60cN·2.2mm, Black 60cN·2mm, 오픈 오피스 주의 — https://www.cherry.de/en-us/company/news/cherry-blog/article/cherry-mx-switches-at-a-glance
- CHERRY, [HOW TO] DIY KEYBOARD - PART 3: CHERRY MX ORIGINAL OVERVIEW (2020) — Speed Silver "최대 40% 빠름", Low Profile 11.9mm·35% 얇음, LP Speed 1.0mm — https://www.cherry.de/en-us/company/news/cherry-blog/article/how-to-diy-keyboard-part-3-cherry-mx-original
- GATERON, G PRO 3.0 Switch Set — White 38·Red 45·Yellow 50·Brown 55·Blue 60·Black 60±15gf, 3핀/5핀, 2023년 핀 업그레이드 — https://www.gateron.com/products/gateron-g-pro-30-switch-set
- GATERON, G Pro 3-Pin Switch Features — Blue 제외 공장 윤활 — https://www.gateron.com/products/gateron-g-pro-3-pin-switch-features
- GATERON, Myth or Magic? 3 Pin vs. 5 Pin Normal Profile Switches (2026-03-27) — 핀 수는 타건감이 아니라 지지력 차이 — https://www.gateron.com/blog/detail/3-pin-normal-profile-switches
- GATERON, Best Gateron Switches for Typing (2026-10-22) — 동작 힘은 힘-변위 곡선 전체를 말하지 않는다, ±15gf 공차 — https://www.gateron.com/blog/detail/best-gateron-switches-for-typing
- Wooting, Wooting 80HE - The True Polling Rate (2024-02-15) — 1kHz=1ms, 8kHz=0.125ms, 스캔 동기화 — https://wooting.io/post/wooting-80he-the-true-polling-rate
- Wooting, Wooting 80HE — True 8kHz, 0.125ms, USB 2.0 이상 — https://wooting.io/wooting-80he
- Wooting, Wooting Two HE 제품 페이지 — Lekker 스위치 0.1~4.0mm, 1억 회, 토탈 4.0mm, 다른 Lekker끼리 핫스왑 — https://checkout-apac.wooting.io/products/wooting-two-he-full-size-analog-keyboard-1
- Wooting, Rapid Trigger — 최소 0.1mm — https://wooting.io/rapid-trigger
- Wooting, How to Set Up Rapid Trigger (2025-01-05) — 민감도 0.1mm·작동점 이후 동작 — https://help.wooting.io/article/102-how-to-set-up-rapid-trigger
- Razer, Huntsman V3 Pro 8KHz — 8,000Hz HyperPolling, 평균 0.48ms(0.1mm·8kHz, 스위치 접점~USB 포트) — https://www.razer.com/gaming-keyboards/razer-huntsman-v3-pro-8khz
- Keychron Support, Does the K7 support 6-key rollover (6KRO) in Bluetooth mode? — 블루투스 5·6키 롤오버, 유선 NKRO — https://keychronsupport.zendesk.com/hc/en-us/articles/12768852053655-Does-the-K7-support-6-key-rollover-6KRO-in-Bluetooth-mode
- Corsair Community, Common Corsair Keyboard Questions — 6-key rollover와 N-key rollover — https://forum.corsair.com/blog/gaming-keyboards/common-corsair-keyboard-questions/
- Wikipedia, Key rollover — USB HID 부팅 프로토콜 6키+수정키 8개, 보고서 프로토콜 NKRO — https://en.wikipedia.org/wiki/Key_rollover
- Kailh, Mechanical keyboard switches Kailh PCB Socket CPG151101S11 — 핫스왑 소켓·PCB 마운트 다리 간섭 — https://www.kailhswitch.com/info/mechanical-keyboard-switches-kailh-pcb-socket-30847668.html
- Glorious, Mistakes to Avoid When Installing Switches Into a Hotswap Mechanical Keyboard (2021-07-27) — 3핀·5핀, 플라스틱 다리만 자르기 — https://www.gloriousgaming.com/blogs/guides-resources/mistakes-to-avoid-when-installing-switches-into-a-hotswap-mechanical-keyboard
- 픽얼리 확인 자료 — [AJAZZ AK820 유선 기계식 키보드](/articles/ajazz-ak820-gasket-keyboard), [모니터 고르는 법](/articles/monitor-panel-buying-guide), [GMKtec G3S 미니PC](/articles/gmktec-g3s-mini-pc)

※ 이 글은 일반 정보이며 특정 제품의 성능을 보장하지 않습니다. 내구성 환산은 픽얼리가 공개 수치로 계산한 이론값입니다. 축 이름·스펙은 제조사와 판매처마다 표기가 다를 수 있으니, 구매 전 판매 페이지의 데이터시트를 확인하십시오.

---

### 태그
#기계식키보드축 #적축갈축차이 #청축 #흑축 #은축 #체리MX #MX2A #키보드핫스왑 #3핀5핀 #폴링레이트 #8000Hz #홀이펙트 #픽얼리가이드
