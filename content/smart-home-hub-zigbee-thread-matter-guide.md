---
slug: smart-home-hub-zigbee-thread-matter-guide
cat: guide
title: "스마트홈 허브와 Zigbee·Thread·Matter — 센서가 허브를 요구하는 이유"
short_title: |
  Zigbee는 코디네이터,
  Thread는 보더 라우터,
  Matter는 컨트롤러입니다
excerpt: "5,940원짜리 투야 재실감지 센서를 사고 앱에 기기가 뜨지 않으면, 대개 허브가 없기 때문입니다. Zigbee와 Thread는 2.4GHz IEEE 802.15.4의 무선 네트워크이고 Matter는 그 위에서 쓰는 앱 언어입니다. 투야 Zigbee 게이트웨이의 2.4GHz Wi-Fi 조건, Zigbee 코디네이터·라우터·엔드 디바이스 구조, Thread 보더 라우터가 필요한 이유, Matter 1.5(카메라)·1.6(NFC·Joint Fabric), 스마트싱스·애플 홈·구글 홈·홈어시스턴트가 요구하는 허브, Zigbee 채널 11~26과 Wi-Fi 1·6·11이 겹치는 표를 정리했습니다. 제휴 링크 없는 가이드입니다."
date: 2026-12-19
updated: 2027-01-01
thumb: assets/images/thumb-smart-home-hub.png
thumb_alt: "스마트홈 허브와 Zigbee·Thread·Matter — 센서가 허브를 요구하는 이유 (픽얼리 구매 가이드)"
og: assets/og/og-smart-home-hub.png
tags:
  - "스마트홈 허브"
  - "Zigbee 허브"
  - "Thread 보더 라우터"
  - "Matter"
  - "투야 Zigbee 게이트웨이"
  - "스마트싱스 스테이션"
  - "애플 홈 허브"
  - "구글 홈 허브"
  - "Zigbee 채널 15 20 25"
  - "IEEE 802.15.4"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 19일입니다. Zigbee 규격은 Connectivity Standards Alliance의 Zigbee FAQ·Zigbee 사양과 Silicon Labs 문서를, Thread는 Thread Group의 공식 FAQ·백서를, Matter는 CSA 발표문(1.5·1.5.1·1.6)과 Matter 사양을, 플랫폼별 허브 조건은 삼성 스마트싱스·애플·구글·홈어시스턴트의 공식 지원 문서를 확인했습니다. 투야 게이트웨이 조건은 Tuya Smart 게이트웨이 문서와 픽얼리가 12월 10일 확인한 알리 판매 페이지를 따랐습니다. 플랫폼의 지원 기기와 기능은 펌웨어 업데이트로 바뀌므로 구매 전에 각 플랫폼의 지원 목록을 다시 확인하십시오."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "Zigbee 센서는 <b>허브(코디네이터) 없이는 네트워크에 참여하지 못합니다.</b> 투야 게이트웨이도 2.4GHz Wi-Fi에 연결한 뒤에야 Zigbee 기기를 받습니다."
  - "Thread는 <b>보더 라우터</b>가 필요하고, Matter는 무선 규격이 아니라 <b>Wi-Fi·이더넷·Thread 위에서 도는 앱 언어</b>입니다. 세 이름은 같은 층이 아닙니다."
  - "Zigbee 채널 11~26은 Wi-Fi 1·6·11과 겹칩니다. Home Assistant가 권하는 Zigbee 채널은 <b>15·20·25</b> 셋이고, 2.4GHz Wi-Fi는 <b>20MHz 폭으로 1·6·11에 고정</b>하는 편이 낫습니다."
featured: false
order: 0
draft: false
---

# 스마트홈 허브와 Zigbee·Thread·Matter — 센서가 허브를 요구하는 이유

*기준일 2026년 12월 19일. Zigbee·Thread·Matter 규격은 각 표준화 기구의 공식 문서를, 허브 조건은 플랫폼 사업자의 지원 문서를 확인해 정리했습니다. 이 글에는 제휴 링크가 없습니다.*

알리에서 5,940원짜리 투야 재실감지 센서를 샀습니다. 앱에서 '기기 추가'를 눌러도 아무 일도 일어나지 않습니다. 설명서에는 "Zigbee 게이트웨이 별매"라고 적혀 있었습니다. 이 제품은 [투야 24GHz 재실감지 센서](/articles/tuya-mmwave-presence-sensor)인데, 같은 페이지에 있던 TYPE1~6 여섯 옵션이 모두 Zigbee 게이트웨이를 요구했습니다.

이유는 간단합니다. **Zigbee 센서는 공유기에 바로 붙지 않습니다.** Wi-Fi가 아니라 Zigbee라는 별도의 무선 네트워크에 참여하고, 그 네트워크를 만드는 장치가 허브입니다. 문제는 여기에 Thread와 Matter라는 이름이 함께 따라다녀서, "허브가 있는 줄 알았는데 Matter라며 허브가 필요 없다고 했다"는 혼란이 생긴다는 점입니다.

그래서 이 글은 세 이름을 한 층씩 나눠 놓습니다. ① Zigbee·Thread·Matter가 각각 무엇인지, ② 투야 센서가 허브를 요구하는 이유, ③ 내 플랫폼에는 어떤 허브가 필요한지, ④ Zigbee가 Wi-Fi와 겹치지 않게 채널을 고르는 법.

![세 이름은 같은 층이 아닙니다 (도해 = 픽얼리)](hub-fig-layers.png)

## 1. 한눈에 — 세 이름은 같은 층이 아닙니다

| 이름 | 정체 | 무선 | 속도 | 갖춰야 하는 것 |
|---|---|---|---|---|
| **Zigbee** | 무선 네트워크 규격 (IEEE 802.15.4 기반) | 2.4GHz · 16채널 | 250 kbps | 코디네이터(허브) 1대 |
| **Thread** | 무선 네트워크 규격 (IEEE 802.15.4 + IPv6) | 2.4GHz | 250 kbps | 보더 라우터(외부 연결) |
| **Matter** | 응용 계층 표준 (기기와 앱의 대화 규칙) | Wi-Fi · 이더넷 · Thread 위 | 매체에 따름 | Matter 컨트롤러(허브·스피커·TV·앱) |

Zigbee와 Thread는 **라디오(무선)** 이고, Matter는 그 위에서 쓰는 **언어**입니다. Matter 사양은 스스로를 "인터넷 프로토콜(IP) 위에서 스마트홈 기기를 상호 운용하는 응용 계층 솔루션"이라고 정의합니다. 그래서 "Matter 지원"이라고 쓰인 제품도 **Wi-Fi로 도는지 Thread로 도는지**에 따라 필요한 장치가 달라지고, **Zigbee 센서는 Matter 제품 옆에 두어도 저절로 Matter가 되지 않습니다.**

세 이름을 이렇게 구분하면 대부분의 혼란이 풀립니다. 아래에서는 하나씩 봅니다.

## 2. 투야 센서는 왜 허브를 요구하나

Tuya Smart 앱의 게이트웨이 사용 설명서는 Zigbee 기기를 추가하기 전에 게이트웨이부터 연결하라고 적습니다. 순서는 이렇습니다.

1. 게이트웨이에 전원을 넣고 공유기에 연결합니다.
2. 스마트폰과 게이트웨이를 **같은 LAN**에 둡니다. 이때 Wi-Fi는 **2.4GHz**여야 합니다.
3. 앱에서 게이트웨이를 먼저 등록합니다.
4. 그다음에야 Zigbee 기기를 게이트웨이에 붙입니다.

Tuya 공식 게이트웨이 문서도 "페어링은 2.4GHz Wi-Fi 네트워크에서만 가능하고 5GHz에서는 안 된다"고 적습니다. 같은 문서는 게이트웨이가 Zigbee 하위 기기를 묶어 장면·자동화를 **인터넷이 끊겨도 로컬에서** 실행할 수 있다고 안내합니다. 허브는 단순한 변환기가 아니라 작은 관제실인 셈입니다.

반대로 **Wi-Fi 제품은 허브가 필요 없습니다.** [투야 8-in-1 공기질 측정기](/articles/tuya-8in1-air-quality-monitor)처럼 기기 자체가 2.4GHz Wi-Fi에 붙는 제품은 공유기에 직접 연결됩니다. Smart Life 앱 안내도 "Wi-Fi 소켓·전구·카메라는 허브 없이 연결되고, 저전력 Zigbee·블루투스 센서는 게이트웨이가 필요하다"고 구분합니다.

| 기기 | 무선 | 허브 | 쓰는 앱 |
|---|---|---|---|
| 투야 mmWave 센서 (TYPE4) | Zigbee | **필요** (Zigbee 게이트웨이, 미포함) | Tuya / Smart Life |
| 투야 mmWave 센서 (TYPE3·5) | Zigbee | **필요** (ZHA·Zigbee2MQTT용 코디네이터) | Zigbee2MQTT |
| 투야 8-in-1 공기질 측정기 | Wi-Fi 2.4GHz | 불필요 | Tuya / Smart Life |

[투야 mmWave 센서 글](/articles/tuya-mmwave-presence-sensor)에서 확인했듯 **같은 상품인데 쓰는 앱이 Z2M과 Tuya 두 갈래**입니다. 허브를 고를 때 "Zigbee 허브면 다 된다"가 아니라 **내 허브가 어느 쪽인지**를 먼저 봐야 하는 이유입니다.

## 3. Zigbee — 코디네이터 1대, 라우터가 범위를 넓힌다

Zigbee의 2.4GHz 무선은 IEEE 802.15.4를 기반으로 하고, 초당 250kbps, 16채널(11~26번)을 씁니다. CSA는 "수백 개 노드를 지원하고, 여러 네트워크를 이어 극단적으로 큰 네트워크도 만들 수 있다"고 설명합니다. 통신은 AES-128로 암호화됩니다.

Zigbee 네트워크에는 역할이 셋 있습니다.

| 역할 | 누가 | 하는 일 |
|---|---|---|
| **코디네이터** | 허브 · USB 동글 | 네트워크를 만들고 채널을 정합니다. **네트워크당 1대** |
| **라우터** | 상시 전원 플러그 · 전구 · 스위치 | 다른 기기의 메시지를 중계하고 범위를 넓힙니다 |
| **엔드 디바이스** | 배터리 센서 · 리모컨 | 부모(라우터 또는 코디네이터)와만 통신합니다. 중계하지 않습니다 |

Home Assistant의 Zigbee 안내는 더 구체적입니다. "Zigbee 네트워크에는 코디네이터가 **하나만** 있을 수 있고", "전원이 항상 들어오는 플러그·전구 대부분은 자동으로 라우터 역할을 한다", "배터리로 도는 센서·리모컨은 엔드 디바이스"입니다. 그리고 이런 문장이 있습니다. **"Zigpy 라이브러리는 코디네이터에 직접 붙는 자식 기기를 32개로 제한하지만, 라우터를 거치면 전체 수백 개의 Zigbee 기기를 연결할 수 있다."**

그래서 실제로 자주 생기는 문제가 이렇습니다. 허브는 거실에 있고, 현관 센서가 자꾸 끊깁니다. **배터리 센서는 중계를 하지 않으므로** 센서를 하나 더 사도 해결되지 않습니다. 그 사이에 **상시 전원 Zigbee 플러그나 전구**를 하나 두면 그 기기가 라우터가 되어 범위를 이어 줍니다. Home Assistant는 "라우터 역할 기기는 꺼 두지 말고 항상 켜 둬야 한다"고도 적습니다.

![Zigbee는 코디네이터 1대와 라우터로 범위를 넓힙니다 (도해 = 픽얼리)](hub-fig-mesh.png)

주의할 점도 있습니다. CSA는 인증받은 Zigbee 제품끼리 같은 언어로 통신한다고 안내하지만, **모든 허브가 모든 제품의 모든 기능을 노출하는 것은 아닙니다.** 앞서 본 Z2M·Tuya 갈래가 대표적이고, 전구의 색·밝기 같은 기능도 허브 앱에 따라 다르게 보일 수 있습니다. "Zigbee 3.0 인증"은 출발점이지, 특정 허브와의 완전 호환 보장은 아닙니다.

## 4. Thread — 보더 라우터가 Wi-Fi와 다리를 놓는다

Thread도 IEEE 802.15.4의 2.4GHz, 250kbps 무선을 씁니다. Zigbee와 다른 점은 처음부터 **IPv6**를 기반으로 설계됐다는 것입니다. Thread Group은 "6LoWPAN 위에서 IPv6 패킷이 Thread 메시 안팎을 그대로 오간다"고 설명합니다. 그래서 Thread는 별도의 번역기 없이 Wi-Fi·이더넷 네트워크와 같은 IP 세계에 붙습니다.

Thread의 역할은 Zigbee와 비슷하지만 이름이 다릅니다.

| 역할 | 전원 | 하는 일 |
|---|---|---|
| **엔드 디바이스** | 배터리 | 부모 기기를 통해 통신합니다. 중계하지 않습니다 |
| **라우터(메시 확장기)** | 상시 전원 | 신호를 중계해 메시 범위를 넓힙니다 |
| **보더 라우터** | 상시 전원 | Thread 네트워크를 Wi-Fi·이더넷·인터넷에 연결합니다 |

Thread Group은 "Thread 네트워크는 250개 이상의 기기를 저전력 메시로 연결할 수 있다"고 안내합니다. 보더 라우터는 **제품 이름이 아니라 역할**입니다. Thread 백서는 "보더 라우터는 이름과 달리 메시 확장기 역할을 겸하지 않을 수도 있다"고 구분하고, "스마트폰·스피커·PC 대부분이 Thread 라디오를 갖고 있지 않기 때문에, Matter over Thread 기기를 쓰려면 보더 라우터가 사실상 필요하다"고 적습니다. 다른 백서에서는 "로컬 Thread 메시 자체를 만드는 데는 보더 라우터가 필수가 아니지만, 외부 세계와 연결하려면 필요하다"고 설명합니다.

그래서 스마트홈에서 Thread 기기를 사면 **보더 라우터가 내장된 허브·스피커·TV**를 먼저 확인해야 합니다. 보더 라우터는 여러 대를 같은 네트워크에 둘 수 있어, 하나가 꺼져도 다른 하나가 이어 줍니다.

## 5. Matter — 앱 언어이지 무선이 아니다

Matter 사양은 스스로를 "인터넷 프로토콜 위에서 스마트홈 기기를 상호 운용하는 **응용 계층**"이라고 정의합니다. 실제 무선은 **Wi-Fi, 이더넷, Thread** 중 하나입니다. SmartThings 지원 문서도 "Matter는 Wi-Fi, Thread, 이더넷을 쓰는 IP 기반 연결 프로토콜"이라고 적습니다.

여기서 가장 많이 생기는 오해가 **"Matter면 허브가 필요 없다"** 입니다. 정확히는 이렇습니다.

- Matter 기기를 추가할 때는 QR 코드(11자리 또는 21자리 설정 코드)를 쓰고, 그 과정에서 **컨트롤러(허브·스피커·TV·앱)** 가 필요합니다. SmartThings는 "Matter 사용자는 허브가 필요하냐"는 질문에 "**예, 다만 이미 갖고 있을 가능성이 큽니다**"라고 답합니다.
- 구글 홈은 "Matter 기기를 추가하려면 **Matter 지원 허브**가 먼저 있어야 한다"고 안내합니다.
- 애플 홈은 "Home 앱에 Matter 액세서리를 추가하려면 **홈 허브**를 설정해야 한다"고 안내합니다. 다만 iOS 18 이상 아이폰에서는 홈 허브 없이도 Matter 액세서리를 추가·제어할 수 있고, **iPhone 15 Pro 이상**은 Thread 기기를 로컬에서 페어링·제어할 수 있습니다. 자동화와 원격 제어에는 여전히 홈 허브가 필요합니다.

Matter 규격은 계속 늘고 있습니다. CSA가 공식 발표한 최근 버전은 이렇습니다.

| 버전 | 발표일 | 주요 내용 |
|---|---|---|
| Matter 1.5 | 2025-11-20 | **카메라**, 문·게이트·블라인드(closure), 토양 센서, 에너지 요금, TCP 전송 |
| Matter 1.5.1 | 2026-03-31 | 카메라 멀티스트림, HEIC 스냅샷, 초인종·차임·인터콤 개선 |
| Matter 1.6 | 2026-06-17 | NFC 커미셔닝, Joint Fabric(여러 생태계가 한 네트워크 공동 관리), 온도조절기 제안 — 새 기기 종류는 없음 |

CSA는 발표문마다 "규격에서 소비자 손에 들어오는 제품까지 걸리는 시간은 회사와 제품마다 다르다"고 적습니다. 실제로 애플 홈은 2026년 5월 기준 Home 앱이 지원하는 Matter 액세서리 종류를 **에어컨, 브리지, 조명, 도어록, 콘센트, 스위치, 온도조절기, 블라인드·셰이드, 센서(모션·주변광·접촉·온도·습도)** 로 안내합니다. **Matter 로고만 보고 사면 내 플랫폼이 그 종류를 지원하지 않을 수 있습니다.** 도어락의 배터리·비상전원·화재 안전·보안 기준은 [스마트 도어락 배터리·화재 안전 — 3만 회, 270℃ 10분](/articles/smart-doorlock-battery-emergency-fire-safety-guide)에 정리했습니다.

### Zigbee를 Matter처럼 쓰는 길 — 브리지

Matter 사양에는 **브리지(Bridge)** 가 있습니다. "Matter가 아닌 기기를 Matter 네트워크(Fabric)에 대신 나타내 주는 노드"입니다. 대표적인 예가 필립스 휴 브리지입니다. 휴 공식 안내는 "휴 브리지는 Matter를 지원하도록 업데이트됐고, 브리지에 연결된 휴 조명·액세서리는 자동으로 Matter를 지원한다"고 적습니다.

즉 **Zigbee 조명을 Matter 앱에서 쓰는 것은 가능하지만, 그 사이에 Matter 브리지를 제공하는 허브가 있어야 합니다.** 모든 Zigbee 허브가 브리지를 제공하는 것은 아니므로, 제품 설명에 "Matter bridge" 또는 "Matter 지원"이 있는지 확인해야 합니다. 투야 Zigbee 센서처럼 브리지 기능이 없는 게이트웨이에 물린 기기는 그 앱 안에서만 보입니다.

## 6. 플랫폼별 — 무엇을 사야 하나

| 플랫폼 | Matter 컨트롤러 | Thread 보더 라우터 | Zigbee |
|---|---|---|---|
| **스마트싱스** | 스마트싱스 스테이션, 허브 V3, Aeotec 허브, 허브 내장 TV·냉장고 일부 | 스테이션·최신 허브·일부 TV·Family Hub에 내장 | 스테이션·허브에 내장 |
| **애플 홈** | 홈 허브(HomePod·Apple TV) 또는 iOS 18 아이폰(제한) | HomePod mini, HomePod(2세대), Apple TV 4K(2세대), Apple TV 4K(3세대) Wi-Fi+이더넷 | 기기 내장 없음 → Matter 브리지 등 |
| **구글 홈** | Matter 지원 허브(스피커·디스플레이·라우터·스트리머) | Nest Hub(2세대), Nest Hub Max, Nest Wifi Pro, Google TV Streamer(4K), Google Home Speaker(2026) | 기기 내장 없음 → 브리지 |
| **홈어시스턴트** | 직접 구성(Matter 통합) | OpenThread 보더 라우터 별도 | ZHA·Zigbee2MQTT + USB 코디네이터 |

**스마트싱스.** 삼성 서비스 안내는 스마트싱스 스테이션에서 "허브에 연결된 지그비(Zigbee), 쓰레드(Thread), 매터(Matter) 기기 목록"을 볼 수 있다고 적습니다. SmartThings 블로그는 "최신 SmartThings 허브, SmartThings 스테이션, 삼성 TV, Family Hub 냉장고에 Thread 보더 라우터가 내장됐다"고 안내합니다. 허브 내장 모델은 TV의 경우 2023년 이후 일부 QLED·Neo QLED·OLED, The Frame·The Serif는 2024년 이후 일부 모델 등 **모델별**이라, 사기 전에 지원 목록을 확인해야 합니다. 국내에서는 ThingsOne Smart Home Hub도 판매됩니다.

**애플 홈.** Apple 지원 문서가 꼽는 Thread 지원 기기는 **HomePod mini, HomePod(2세대), Apple TV 4K(2세대), Apple TV 4K(3세대) Wi-Fi + 이더넷**입니다. **Wi-Fi 전용 Apple TV 4K(3세대)는 이 목록에 없습니다.** 같은 문서는 "Matter 액세서리를 추가하려면 홈 허브가 필요하다"고 안내하면서, iOS 18 이상 아이폰은 홈 허브 없이 Matter 액세서리를 추가·제어할 수 있고 iPhone 15 Pro 이상은 Thread 액세서리를 로컬에서 다룰 수 있다고 덧붙입니다.

**구글 홈.** 구글 지원 문서는 "Matter 기기를 추가하기 전에 Matter 지원 허브가 필요하다"고 명시합니다. Wi-Fi만 쓰는 Matter 기기는 Wi-Fi 허브로 되지만, **Thread 기기는 Thread 보더 라우터가 내장된 허브**가 따로 필요합니다. 같은 문서는 **공유기의 IPv6가 켜져 있어야** 한다고 경고합니다. IPv6가 없으면 설정은 되는 것처럼 보이다가 제어가 실패할 수 있습니다.

**홈어시스턴트.** Home Assistant의 ZHA 통합은 USB Zigbee 코디네이터(권장: Home Assistant Connect ZBT-2)로 자체 Zigbee 네트워크를 만듭니다. 허브를 사는 대신 직접 운영하는 방식이라, Zigbee·Thread·Matter를 한 화면에서 다루는 대신 코디네이터와 안테나 위치를 직접 관리해야 합니다.

![플랫폼마다 필요한 허브가 다릅니다 (도해 = 픽얼리)](hub-fig-platforms.png)

## 7. Zigbee 채널 11~26과 Wi-Fi 1·6·11

Zigbee 2.4GHz는 **11번부터 26번까지 16채널**이고, 채널 간격은 5MHz, 한 채널의 폭은 약 2MHz입니다. 중심 주파수는 `2405 + 5 × (채널 − 11)` MHz로, 11번이 2405MHz, 26번이 2480MHz입니다. Wi-Fi 채널은 폭이 20MHz라 Zigbee보다 훨씬 넓습니다.

Wi-Fi를 1·6·11번(20MHz 폭)에 고정했다고 할 때, 겹치는 Zigbee 채널은 이렇게 나뉩니다.

| Wi-Fi 채널 | 중심 | Wi-Fi가 덮는 범위(20MHz) | 겹치는 Zigbee 채널 |
|---|---|---|---|
| 1 | 2412MHz | 2401~2423MHz | **11 · 12 · 13 · 14** |
| 6 | 2437MHz | 2426~2448MHz | **16 · 17 · 18 · 19** |
| 11 | 2462MHz | 2451~2473MHz | **21 · 22 · 23 · 24** |

사이에 남는 자리가 **15번(2425MHz), 20번(2450MHz), 25번(2475MHz)** 입니다. Home Assistant의 ZHA 문서는 "상호 운용 문제와 Wi-Fi 간섭을 피하려면 **Zigbee 채널은 15·20·25만 쓰는 것이 일반 권장**이며, 일부 기기는 다른 채널을 지원하지 않는다"고 적습니다. Signify도 게이트웨이 채널로 15·20·25를 권하고, 높은 트래픽의 2.4GHz Wi-Fi 액세스 포인트와 **최소 3m** 거리를 두라고 안내합니다.

Silicon Labs의 간섭 시험은 왜 채널 분리가 중요한지 보여 줍니다. Wi-Fi와 Zigbee가 **같은 채널**(co-channel)이면 Wi-Fi가 켜져 있을 때 802.15.4 메시지 대부분이 막히고, 이웃 채널도 멀리 떨어진 채널보다 최대 20dB 더 나쁠 수 있습니다. 그래서 "Wi-Fi를 1·6·11 중 가장 한산한 번호에 20MHz 폭으로 고정하고, Zigbee는 그 틈(15·20·25)에 두라"는 결론이 나옵니다.

2.4GHz Wi-Fi 채널 폭과 5GHz 채널·공유기 자리에 대한 내용은 [와이파이가 끊기는 이유 — 2.4GHz·5GHz 채널과 공유기 자리](/articles/wifi-channel-router-placement-guide)에 더 자세히 정리했습니다. 2.4GHz를 40MHz 폭으로 쓰면 사이 틈까지 덮어 Zigbee를 밀어내므로, 스마트홈 기기가 많은 집은 20MHz로 두는 편이 좋습니다.

![Zigbee 채널 11~26과 Wi-Fi 1·6·11 (도해 = 픽얼리)](hub-fig-channels.png)

## 8. 사기 전 10분 체크리스트

1. 내가 쓸 플랫폼을 정했다. (스마트싱스 · 애플 홈 · 구글 홈 · 홈어시스턴트)
2. 그 플랫폼에 **Matter 컨트롤러(허브)** 가 이미 있는가. 스마트싱스 스테이션, 허브 내장 TV·냉장고, HomePod, Nest Hub(2세대) 등.
3. **Thread 기기**라면 보더 라우터가 있는가. 애플은 Wi-Fi 전용 Apple TV 4K(3세대)가 Thread 목록에 없다.
4. **Zigbee 기기**라면 Zigbee 허브·코디네이터가 있는가. 투야는 'Tuya Zigbee 게이트웨이'인지 'ZHA·Zigbee2MQTT'인지 갈래를 확인했다.
5. 투야 게이트웨이를 산다면 **2.4GHz Wi-Fi**에 연결할 수 있는가. 5GHz 전용 SSID에는 페어링되지 않는다.
6. **Matter 기기**라면 Matter 로고와 함께, 내 플랫폼의 지원 기기 종류 목록에 있는지 확인했다.
7. 그 Matter 기기가 **Wi-Fi용인지 Thread용인지** 제품 표기에서 확인했다.
8. Zigbee 채널을 **15·20·25** 중 하나로 두었고, 2.4GHz Wi-Fi는 **1·6·11 중 하나에 20MHz 폭**으로 고정했는가.
9. Zigbee 배터리 센서가 허브에서 멀다면, 사이에 **상시 전원 라우터(플러그·전구)** 를 둘 자리가 있는가.
10. 구글 홈을 쓴다면 공유기의 **IPv6**가 켜져 있는가.

해외직구 센서라면 KC 인증과 통관 기준도 함께 확인하십시오. 확인 순서는 [알리 전자제품 KC 인증 조회와 미끼 옵션·관부가세 계산](/articles/kc-cert-check-overseas-electronics)에 정리해 두었습니다.

## 9. 자주 묻는 질문

**Q. Matter 기기인데 허브 없이 쓸 수 있다고 들었습니다.**
Matter는 무선이 아니라 앱 언어이고, 제어에는 컨트롤러가 필요합니다. 스마트싱스는 "허브가 필요하다"고 답하며, 구글 홈도 Matter 지원 허브를 요구합니다. 다만 그 허브가 TV·스피커·냉장고에 이미 들어 있는 경우가 많아 "허브를 새로 사지 않아도 되는" 경우가 생깁니다. 애플은 iOS 18 아이폰으로 홈 허브 없이 추가·제어할 수 있지만, 자동화와 원격 제어에는 홈 허브가 필요합니다.

**Q. 투야 Zigbee 센서를 스마트싱스 허브에 붙일 수 있나요?**
투야 판매 페이지가 "Tuya Zigbee 게이트웨이 전용"이라고 적은 제품은 그 게이트웨이를 기준으로 설명된 것입니다. Z2M 버전은 Smart Life 앱에 뜨지 않고, Tuya 버전은 Zigbee2MQTT에서 별도 설정 없이 잡히지 않는다고 판매 페이지가 밝힙니다. 스마트싱스 허브의 Zigbee 라디오로 모든 Tuya 센서가 공식 지원된다는 보장은 없으므로, 판매 페이지의 호환 표기를 먼저 확인하십시오.

**Q. Zigbee 허브를 두 대 사면 범위가 넓어지나요?**
아닙니다. Home Assistant는 "Zigbee 네트워크에는 코디네이터가 하나만 있을 수 있고, 기기는 하나의 네트워크에만 연결된다"고 적습니다. 범위를 넓히려면 **허브를 추가하지 말고 라우터(상시 전원 플러그·전구)를 추가**하십시오.

**Q. Thread 보더 라우터가 두 대면 어떻게 되나요?**
Thread 기술 문서는 "하나의 Thread 네트워크에 보더 라우터가 여러 대 있을 수 있다"고 설명합니다. 같은 네트워크 자격 증명을 공유하면 서로 예비 역할을 해 하나가 꺼져도 연결이 이어집니다.

**Q. 왜 스마트홈 기기는 2.4GHz Wi-Fi만 지원하나요?**
Wi-Fi 센서·플러그처럼 저전력으로 동작하는 제품은 2.4GHz가 멀리 도달하고 전력을 적게 쓰기 때문입니다. 투야 게이트웨이도 "페어링은 2.4GHz Wi-Fi에서만 가능"하다고 적습니다. 5GHz 전용 공유기라면 2.4GHz SSID를 따로 열어야 합니다.

**Q. Matter 1.6이 나왔으면 카메라도 이제 다 되나요?**
Matter 1.5(2025-11-20)가 카메라를 추가했고, 1.5.1이 스트리밍을 다듬었습니다. 다만 CSA가 "제품과 플랫폼의 반영 시점은 각자 다르다"고 밝히듯, 내 플랫폼이 Matter 카메라를 지원하는지 별도로 확인해야 합니다.

**Q. 휴 브리지가 있으면 Zigbee 조명이 Matter로 보이나요?**
네. 휴 공식 안내는 휴 브리지에 연결된 조명과 액세서리가 브리지를 통해 Matter를 지원한다고 적습니다. 단, 브리지를 거쳐야 하므로 Matter 앱에서 보여도 고급 기능 일부(그라디언트 등)는 휴 앱에서만 될 수 있습니다.

## 참고 자료 (2026년 12월 19일 확인)

- Connectivity Standards Alliance, Zigbee FAQ — IEEE 802.15.4 2.4GHz 250kbps·16채널, 수백 개 노드, AES-128, 인증 제품 상호 운용 — https://csa-iot.org/all-solutions/zigbee/zigbee-faq/
- Connectivity Standards Alliance, Zigbee Specification (05-3474-23, 2023-03-15) — 스타·메시 토폴로지, 조정자(Coordinator), 라우터, 엔드 디바이스 — https://csa-iot.org/wp-content/uploads/2023/04/05-3474-23-csg-zigbee-specification-compressed.pdf
- Silicon Labs, Zigbee Fundamentals — 2.4GHz 250kbps, IEEE 802.15.4 기반 — https://docs.silabs.com/zigbee/latest/zigbee-fundamentals/01-overview
- Silicon Labs, Wi-Fi Impact on Bluetooth and 802.15.4 Radios — 16개 2MHz 채널·5MHz 간격, 같은 채널 차단과 이웃 채널 간섭, 채널 11~26 — https://docs.silabs.com/zigbee/latest/multiprotocol-wifi-coexistence-fundamentals/02-wi-fi-impact-on-bluetooth-and-802-15-4-radios
- Silicon Labs, Unmanaged Coexistence — 40MHz Wi-Fi의 3차 왜곡, 안테나 격리·거리 — https://docs.silabs.com/zigbee/latest/multiprotocol-wifi-coexistence-fundamentals/03-unmanaged-coexistence
- Home Assistant, Zigbee — 코디네이터 1대, 상시전원 라우터, 배터리 엔드 디바이스, Zigpy 직접 자식 32개와 라우터 경유 수백 개, 권장 채널 15·20·25 — https://www.home-assistant.io/connectivity/zigbee/
- Home Assistant, Zigbee Home Automation(ZHA) — ZHA가 단일 Zigbee 네트워크를 만들고 USB 코디네이터(권장 Connect ZBT-2)를 사용 — https://www.home-assistant.io/integrations/zha/
- Signify, Coexistence of Zigbee and Wi-Fi networks — 채널 11·15·20·25, 권장 15·20·25, Wi-Fi AP와 최소 3m — https://sme.interact-lighting.com/documentation/interact-pro/2.7/cloud-connectivity-guide/coexistence-of-zigbee-and-wifi-n.html
- IEEE 802.15.4 2.4GHz 채널 중심 주파수 — 채널 11=2405MHz … 26=2480MHz, 5MHz 간격 (Nordic Semiconductor nRF54L15 datasheet 표) — https://docs.nordicsemi.com/r/bundle/ps_nrf54l15/page/radio.html-ieee802154_freq
- Thread Group, Thread FAQ — IEEE 802.15.4·IPv6·6LoWPAN·메시, 250개 이상 기기, 보더 라우터는 역할 — https://threadgroup.org/resources/matter-thread-faq
- Thread Group, Thread in Homes — 엔드 디바이스·라우터·보더 라우터, 외부 연결에 최소 1대의 보더 라우터 — https://www.threadgroup.org/built-for-iot/smart-home
- Thread Group, Thread Network Fundamentals — 2.4GHz 250kbps, 보더 라우터 여러 대 가능 — https://threadgroup.org/Portals/0/documents/support/Thread%20Network%20Fundamentals_v3.pdf
- Thread Group, Thread Border Router White Paper — 보더 라우터는 Wi-Fi·이더넷과 Thread를 잇는 역할, Matter over Thread에서의 필요성 — https://www.threadgroup.org/Portals/0/documents/support/ThreadBorderRouterWhitePaper_07192022_4001_1.pdf
- Thread Group, Thread 1.2 in Commercial White Paper — 로컬 Thread 메시 형성에는 보더 라우터가 필수가 아니고 외부 연결에 필요 — https://www.threadgroup.org/Portals/0/documents/support/ThreadInCommercialWhitePaper_2542_1.pdf
- Connectivity Standards Alliance, Matter 1.5 발표(2025-11-20) — 카메라, closure, 토양 센서, 에너지 요금, TCP — https://csa-iot.org/newsroom/matter-1-5-introduces-cameras-closures-and-enhanced-energy-management-capabilities/
- Connectivity Standards Alliance, Matter 1.5.1 발표(2026-03-31) — 카메라 멀티스트림, HEIC 스냅샷, 초인종·차임·인터콤 — https://csa-iot.org/newsroom/matter-1-5-1-enhancing-camera-performance-and-expanding-device-flexibility/
- Connectivity Standards Alliance, Matter 1.6 발표(2026-06-17) — NFC 커미셔닝, Joint Fabric, 온도조절기 제안, 새 기기 종류 없음 — https://csa-iot.org/newsroom/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/
- Matter 1.2 Core Specification — 응용 계층 정의, Bridge·Bridged Device 정의 — https://csa-iot.org/wp-content/uploads/2023/10/Matter-1.2-Core-Specification.pdf
- Samsung SmartThings Support, SmartThings x Matter Integration — Matter는 Wi-Fi·Thread·이더넷 기반, 컨트롤러·Thread 보더 라우터, QR의 11/21자리 설정 코드 — https://support.smartthings.com/hc/en-us/articles/11219700390804-SmartThings-x-Matter-Integration
- SmartThings Blog, Everything you need to know about Matter — "Matter 사용에는 허브가 필요한가? 예, 이미 갖고 있을 가능성이 큽니다", SmartThings Station·삼성 TV·Family Hub의 Thread 보더 라우터 — https://blog.smartthings.com/matter/everything-you-need-to-know-about-matter/
- SmartThings Blog, Where did smart home hubs go? (2025-04-17) — 허브 내장 모델 목록, 일부 TV·냉장고·세탁기·프로젝터·모니터·사운드바, ThingsOne 국내 판매 — https://blog.smartthings.com/roundups/where-did-smart-home-hubs-go-everywhere/
- 삼성전자서비스, 스마트싱스 스테이션 허브에 연결된 기기 확인하기 — Zigbee·Thread·Matter 기기 목록 — https://www.samsungsvc.co.kr/solution/1292799
- Apple Support, Thread 지원 기기 목록(2026-01-13) — HomePod mini, HomePod(2세대), Apple TV 4K(2세대), Apple TV 4K(3세대) Wi-Fi+이더넷, iPhone 15 Pro 이상(iOS 18) — https://support.apple.com/en-us/102078
- Apple Support, 홈 허브 설정(2026-11-12) — Matter 액세서리에 홈 허브 필요, Thread 지원 허브 — https://support.apple.com/en-us/102557
- Apple Support, Matter 액세서리 페어링(2026-05-07) — Home 앱 지원 Matter 종류, iOS 18 홈 허브 없이 추가, iPhone 15 Pro 이상 Thread 로컬 제어 — https://support.apple.com/en-us/102135
- Google Home Help, Prepare your smart home for Matter — Matter 허브 필요, Wi-Fi+Thread 허브 목록, IPv6 필수 — https://support.google.com/googlehome/answer/12391458
- Google Help, Connect Thread smart devices with Google TV Streamer — Nest Hub(2세대)·Nest Hub Max·Nest Wifi Pro·Google TV Streamer(4K) — https://support.google.com/chromecast/answer/15178609
- Philips Hue, Philips Hue and Matter — 휴 브리지가 Matter를 지원해 연결된 조명·액세서리가 Matter 지원 — https://www.philips-hue.com/en-us/explore-hue/works-with/matter
- Tuya Smart User Manual V3.23.5 — ZigBee 기기 전에 게이트웨이 연결, 2.4GHz Wi-Fi, 같은 LAN — https://images.tuyacn.com/app/appguide/3.23.5.pdf
- Tuya Wireless Zigbee Gateway 문서(2024-06-14) — 2.4GHz Wi-Fi에서만 페어링, 게이트웨이 하위 기기 제어, 로컬 장면·자동화 — https://images.tuyacn.com/goat/pdf/1718366531882/Wireless%20Zigbee%20Gateway_Tuya%20Developer%20Platform_Tuya%20Developer%20Platform.pdf
- Smart Life FAQ — Wi-Fi 기기는 허브 불필요, Zigbee/블루투스 저전력 센서는 게이트웨이 필요 — https://smartlifeapp.org/smart-life-faq/
- 픽얼리 확인 자료 — [투야 mmWave 센서](/articles/tuya-mmwave-presence-sensor)(2026-12-10 알리 판매 페이지: TYPE1~6 전 버전 Zigbee 게이트웨이 필요, Z2M·Tuya 앱 구분), [투야 8-in-1 공기질 측정기](/articles/tuya-8in1-air-quality-monitor)(2.4GHz Wi-Fi)

※ 이 글은 일반 정보이며 특정 제품의 호환성을 보장하지 않습니다. 구매 전에 제품 설명서와 내 허브·플랫폼의 공식 지원 목록을 확인하십시오.

---

### 태그
#스마트홈허브 #Zigbee허브 #Thread보더라우터 #Matter #투야Zigbee게이트웨이 #스마트싱스스테이션 #애플홈허브 #구글홈허브 #Zigbee채널1525 #IEEE802154 #픽얼리가이드
