---
slug: hdmi-cable-4k120-guide
cat: guide
title: "4K 120Hz가 안 될 때 — HDMI 케이블과 포트 확인 순서"
short_title: |
  케이블 이름부터 확인
  48Gbps Ultra High Speed
  96Gbps 2.2는 아직
excerpt: "화면은 4K 120Hz라고 하는데 신호가 60Hz로 떨어지는 이유는 대개 네 곳 중 하나입니다. HDMI 포트 번호, 케이블 등급(Ultra High Speed 48Gbps), 사운드바·리시버 같은 중간 기기, TV의 입력 신호 설정입니다. 버전별 대역폭과 포맷별 필요 대역폭(4K 120Hz 10bit는 약 40Gbps), 인증 라벨을 확인하는 방법, HDMI 2.2·Ultra96(96Gbps)을 지금 살 필요가 있는지를 HDMI Licensing Administrator 공식 자료와 플레이스테이션 지원 안내로 정리했습니다. 제휴 링크 없는 가이드입니다."
date: 2026-12-16
updated: 2026-12-30
thumb: assets/images/thumb-hdmi-4k120.png
thumb_alt: "4K 120Hz가 안 될 때 — HDMI 케이블과 포트 확인 순서 (픽얼리 구매 가이드)"
og: assets/og/og-hdmi-4k120.png
tags:
  - "HDMI 2.1 케이블"
  - "4K 120Hz 안됨"
  - "Ultra High Speed HDMI"
  - "48Gbps 케이블"
  - "HDMI 2.2 Ultra96"
  - "96Gbps"
  - "VRR ALLM"
  - "eARC 케이블"
  - "PS5 120Hz"
  - "HDMI 인증 라벨"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 16일이고, HDMI Licensing Administrator(HDMI LA)의 HDMI 2.1·2.2 규격 안내와 Ultra High Speed·Ultra96 케이블 인증 자료, 플레이스테이션 공식 지원 문서를 확인해 정리했습니다. 대역폭 값은 CTA-861 타이밍으로 계산한 값이며, 실제 동작은 기기 조합에 따라 달라질 수 있습니다."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "4K 120Hz 10bit 4:4:4는 <b>약 40Gbps</b>가 필요합니다. HDMI 2.0의 18Gbps로는 보낼 수 없어, 기기가 주사율이나 색 정보를 낮춰 맞춥니다."
  - "케이블은 버전이 아니라 <b>이름</b>으로 고릅니다. 48Gbps면 <b>Ultra High Speed</b>, 96Gbps면 <b>Ultra96</b>입니다. 포장의 인증 라벨 QR로 정품을 확인할 수 있습니다."
  - "TV의 모든 HDMI 단자가 같은 기능을 갖지는 않습니다. 4K 120Hz는 보통 <b>한두 개 포트</b>뿐이고, 그 포트의 <b>입력 신호 확장</b> 설정을 켜야 하는 경우가 많습니다."
featured: false
order: 0
draft: false
---

# 4K 120Hz가 안 될 때 — HDMI 케이블과 포트 확인 순서

*기준일 2026년 12월 16일. 규격·케이블 정보는 HDMI Licensing Administrator 자료를, 점검 순서는 플레이스테이션 공식 지원 문서를 따랐습니다. 이 글에는 제휴 링크가 없습니다.*

새 TV나 모니터를 들이고 콘솔을 연결하면 한 번은 겪는 일이 있습니다. 화면 정보에는 4K라고 나오는데, 게임의 120Hz 모드가 켜지지 않습니다. 케이블을 바꿔도 그대로입니다.

원인은 대개 **대역폭**입니다. HDMI는 정해진 양만큼만 데이터를 보낼 수 있고, 넘치면 기기가 신호를 줄입니다. 이때 기기는 화면을 꺼 버리지 않고 **주사율을 낮추거나 색 정보를 줄여서** 맞춥니다. 그래서 화면은 나오는데 원하는 모드가 안 나오는 것입니다.

![48Gbps와 96Gbps 사이에서 무엇이 갈리나 (도해 = 픽얼리)](hd-fig-versions.png)

## 1. 한눈에 — 4K 120Hz의 조건 네 가지

4K 120Hz는 네 곳이 모두 준비돼야 켜집니다. 하나라도 빠지면 60Hz로 내려앉습니다.

| 확인할 곳 | 무엇을 보나 | 흔한 실패 |
|---|---|---|
| 화면의 포트 | 4K 120Hz를 지원하는 HDMI 단자 번호 | 옆 포트에 꽂음(같은 TV인데 포트마다 다름) |
| 케이블 | Ultra High Speed(48Gbps) 인증 여부 | 'HDMI 2.1'이라고만 적힌 케이블 |
| 중간 기기 | 사운드바·AV 리시버의 통과 대역폭 | 리시버를 거치며 18Gbps로 병목 |
| 설정 | TV 입력 신호 확장, 기기의 120Hz 출력 | 켜지 않은 채 화면만 확인 |

## 2. 버전별 대역폭 — 18Gbps와 48Gbps가 경계입니다

HDMI 규격은 버전이 올라갈 때마다 최대 대역폭을 두 배 가까이 늘려 왔습니다.

| 규격 | 최대 대역폭 | 케이블 이름 | 대표 해상도 |
|---|---|---|---|
| HDMI 1.4 | 10.2Gbps | High Speed | 4K 30Hz |
| HDMI 2.0 | 18Gbps | Premium High Speed | 4K 60Hz |
| HDMI 2.1 | 48Gbps | Ultra High Speed(2020년 출시) | 4K 120Hz, 8K 60Hz |
| HDMI 2.2 | 96Gbps | Ultra96 | 4K 240Hz, 8K 60Hz 4:4:4, 12K 120Hz, 16K 60Hz |

HDMI 2.1은 2017년 11월 발표 당시 **8K 60Hz와 4K 120Hz, 최대 10K 해상도, Dynamic HDR, 48Gbps**를 내세웠고, 그 48Gbps를 받치기 위해 Ultra High Speed HDMI 케이블이 나왔습니다. HDMI 2.2는 여기서 대역폭을 96Gbps로 두 배로 올리고, 8K 60Hz 4:4:4와 4K 240Hz 4:4:4를 10bit·12bit 색으로 압축 없이 보내는 규격입니다.

## 3. 포맷별 필요 대역폭 — 40Gbps에서 갈립니다

필요한 양은 셈으로 나옵니다. 픽셀을 초당 몇 개 보내는지(픽셀 클럭)에, 픽셀 하나에 담기는 비트 수를 곱하면 됩니다. 10bit 색은 8bit보다 픽셀당 데이터가 **약 25% 많습니다.**

![포맷별로 필요한 대역폭 (도해 = 픽얼리)](hd-fig-bits.png)

| 포맷 | 픽셀 클럭 | 비트/픽셀 | 계산값 | 여유 포함 | 필요한 케이블 |
|---|---|---|---|---|---|
| 4K 60Hz 8bit 4:4:4 | 594MHz | 24 | 14.3Gbps | 16.0Gbps | 2.0 · 18Gbps |
| 4K 60Hz 10bit 4:4:4 | 594MHz | 30 | 17.8Gbps | 20.0Gbps | 48Gbps |
| 4K 120Hz 8bit 4:4:4 | 1,188MHz | 24 | 28.5Gbps | 32.1Gbps | 48Gbps |
| 4K 120Hz 10bit 4:2:0 | 1,188MHz | 15 | 17.8Gbps | 20.0Gbps | 48Gbps |
| 4K 120Hz 10bit 4:4:4 | 1,188MHz | 30 | 35.6Gbps | 40.1Gbps | 48Gbps |

'여유 포함'은 전송 부호화에서 생기는 차이(18/16)를 더한 값입니다. 보시면 **4K 60Hz 10bit 4:4:4(20.0Gbps)부터 18Gbps를 넘습니다.** HDMI 2.0 케이블로 4K 60Hz를 쓰면서 색이 자꾸 4:2:2나 4:2:0으로 바뀐다면 이 경계에 걸린 것입니다.

HDMI 측도 같은 현상을 설명합니다. 대역폭이 모자라면 "시스템이 사용 가능한 데이터 전송률에 맞추기 위해 자동으로 주사율을 낮추거나 색 세부 정보를 줄일 수 있다"는 것이 공식 설명입니다.

## 4. 케이블은 이름으로 고릅니다

같은 'HDMI 2.1 케이블'이라도 등급이 다릅니다. HDMI는 케이블에 공식 이름과 등급을 붙여 왔고, 이름이 곧 대역폭입니다.

![케이블 이름과 인증 라벨 (도해 = 픽얼리)](hd-fig-cable.png)

- **Ultra96 HDMI Cable** — 최대 96Gbps, 등급 **Category 4**, HDMI 2.2의 모든 응용
- **Ultra High Speed HDMI Cable** — 최대 48Gbps, 등급 **Category 3**, 4K 50/60/100/120과 8K 50/60
- **Premium High Speed** — 18Gbps, HDMI 2.0 세대
- **High Speed** — 초기 규격(1080p·4K 30Hz)용

두 Ultra 케이블은 **의무 인증 프로그램**에 들어 있습니다. HDMI Forum 공인 시험소(Forum ATC)에서 시험을 통과해야 하고, 통과한 제품만 포장에 인증 라벨을 붙일 수 있습니다. 라벨의 **QR을 찍으면 브랜드·모델·길이**가 뜹니다. 같은 이름이 **케이블 외피에도 인쇄**돼 있어야 합니다.

그래서 케이블을 고를 때는 이렇게 확인합니다.

1. 포장에 **Ultra High Speed** 또는 **Ultra96** 인증 라벨이 있는가.
2. 라벨의 QR을 찍었을 때 **모델과 길이**가 뜨는가. 아무것도 뜨지 않으면 인증 제품이 아닙니다.
3. 케이블 외피에 같은 이름이 인쇄돼 있는가.

'HDMI 2.1 지원'이라는 문구만으로는 부족합니다. HDMI LA도 "제조사와 판매처가 공식 이름을 쓰지 않고 여러 마케팅 용어를 쓸 수 있으며, 일부는 위조품"이라고 밝히고 있습니다. 참고로 1080p·4K 화면이라도 Ultra 케이블을 쓰면 **전자파(EMI)가 낮아 무선 공유기·블루투스 간섭이 줄어드는** 이점이 있습니다.

## 5. 안 될 때 확인 순서 — 하나씩 지웁니다

플레이스테이션 공식 지원 문서가 4K 120Hz 문제에 대해 안내하는 항목은 다음입니다. TV·모니터에도 같은 순서로 적용됩니다.

![안 될 때는 이 순서로 (도해 = 픽얼리)](hd-fig-check.png)

1. **지금 신호를 적습니다.** 해상도·주사율·색 형식. 4K 60Hz인지 4K 120Hz인지부터 확인합니다.
2. **포트 번호를 봅니다.** 화면 설명서에서 4K 120Hz를 지원하는 HDMI 단자를 찾습니다. 같은 TV라도 포트마다 지원이 다릅니다.
3. **TV 입력 설정을 켭니다.** '입력 신호 확장', 'HDMI Enhanced', 'UHD Color' 같은 메뉴입니다. 이름은 제조사마다 다르고, HDMI 2.1을 쓰려면 이 설정을 직접 바꿔야 하는 경우가 있습니다.
4. **케이블을 봅니다.** Ultra High Speed 인증인지, 라벨 QR이 뜨는지.
5. **중간 기기를 뺍니다.** 사운드바나 리시버를 거쳤다면 기기와 화면을 직접 연결해 봅니다.
6. **펌웨어를 올립니다.** 120Hz 신호를 받지 못하는 TV가 있습니다.
7. **기기 설정을 되돌립니다.** 120Hz 출력 켜기, 해상도 '자동' 또는 2160p, 영상 전송 속도 '자동'.

특히 7번에서 조심할 것이 있습니다. 플레이스테이션의 '영상 전송 속도 -1/-2'는 **4K 120Hz 출력까지 제한하는 설정**입니다. 화면 깜빡임을 잡으려고 낮춰 놓은 것을 잊으면, 원인을 다 지우고도 120Hz가 안 나옵니다.

## 6. 사운드바·리시버를 거치면 한 번 더 확인합니다

기기 → 리시버 → TV로 이어지는 구성은 편하지만, **중간 기기가 통과시킬 수 있는 대역폭**이 전체의 한계가 됩니다. 4K 120Hz를 통과시키지 못하는 리시버를 거치면 그 뒤에서 아무리 좋은 케이블을 써도 60Hz입니다.

이때는 콘솔을 TV에 직접 연결하고, 소리는 **eARC**로 리시버에 넘기는 구성이 흔히 쓰입니다. eARC를 쓰려면 Ultra 케이블이 필요합니다. HDMI LA는 High Speed(이더넷) 케이블로 eARC가 되는 경우가 있지만 **eARC용으로 인증된 케이블은 아니라고** 밝히고 있습니다.

## 7. HDMI 2.2와 Ultra96 — 지금 살 필요가 있나

결론부터 적으면, **4K TV·PS5·엑스박스 조합이라면 아직 필요 없습니다.**

- HDMI 2.2(96Gbps)의 이점은 **8K 60Hz 4:4:4, 4K 240Hz 4:4:4, 12K 120Hz, 16K 60Hz** 같은 포맷에서 나옵니다.
- 4K 120Hz 10bit 4:4:4(40Gbps)는 48Gbps 케이블로 넉넉합니다.
- Ultra96은 HDMI 2.2의 64Gbps·80Gbps·96Gbps 제품에 붙는 기능 이름이고, 그런 제품에는 **Ultra96 케이블이 필요**합니다. 지금은 그 대역폭을 쓰는 기기가 드물어, 케이블만 미리 사 두면 체감할 것이 없습니다.

다만 **벽 속에 케이블을 매립**하거나 천장 배관으로 길게 빼 두는 공사라면 이야기가 다릅니다. 나중에 갈아 끼우기 어렵우니 그때는 상위 등급을 놓는 편이 낫습니다. HDMI LA도 매립처럼 손이 닿기 어려운 곳에는 낮은 EMI와 상위 등급 케이블을 권합니다. TV를 고를 때 화면 크기와 시청 거리, 4K 픽셀 한계는 [TV 크기와 시청 거리 가이드](/articles/tv-size-viewing-distance-guide)에 정리했습니다. 프로젝터에서 4K를 보낼 때의 투사 거리·밝기 계산은 [빔프로젝터 거리·밝기 가이드](/articles/projector-throw-distance-brightness-guide)에 있습니다.

## 8. '2.1'이라고 다 같은 2.1이 아닙니다

HDMI 2.1은 기능이 많은 규격이라, 제품마다 지원 범위가 다릅니다. HDMI LA도 "TV가 어떤 HDMI 2.1 기능을 지원하는지 살펴야 한다"고 안내합니다.

- 4K 120Hz가 되어도 **VRR**이 안 되는 TV가 있습니다.
- **ALLM**(자동 저지연 모드)은 2.1이 아닌 기기도 지원합니다.
- **eARC**는 오디오 포트 한 곳에만 붙는 경우가 많습니다.

그래서 스펙 표에서 'HDMI 2.1'만 보고 결정하지 말고, 4K 120Hz·VRR·ALLM·eARC 중 **내가 쓸 기능이 어느 포트에 있는지**를 확인해야 합니다. 모니터의 주사율이 HDMI로 안 나오는 경우도 같은 이유입니다. 144Hz 휴대용 모니터의 조건은 [제우스랩 P16K](/articles/zeuslap-p16k-portable-monitor) 글에서, 60Hz 화면의 한계는 [삼성 M7](/articles/samsung-m7-32-moving-stand) 글에서 확인했습니다. 모니터 스펙 표에서 패널·응답속도·HDR·대역폭을 읽는 순서는 [모니터 고르는 법 — IPS·VA·OLED 패널과 주사율·응답속도·HDR 읽기](/articles/monitor-panel-buying-guide)에 정리했습니다.

## 9. 자주 묻는 질문

**Q. 케이블만 바꾸면 120Hz가 되나요?**
네 곳이 모두 준비돼야 합니다. 화면 포트·케이블·중간 기기·설정 중 하나만 빠져도 60Hz입니다. 케이블은 그중 하나일 뿐입니다.

**Q. 비싼 케이블이 더 좋은 화질을 만드나요?**
디지털 신호는 되거나 안 되거나 둘 중 하나입니다. 다만 인증된 케이블은 **필요한 대역폭을 실제로 통과시키고 전자파가 낮다**는 점이 다릅니다. 3m가 넘는 길이, 좁은 배관, 매립은 인증 제품이 특히 중요합니다.

**Q. 8K TV인데 8K 60Hz가 안 나옵니다.**
8K 60Hz를 4:4:4로 보내려면 48Gbps로는 부족해 압축(DSC)이 필요합니다. 화면과 기기가 모두 DSC를 지원해야 하고, 플레이스테이션은 8K 출력을 켜 두어야 합니다. 이 조건이 맞지 않으면 8K 30Hz나 4K로 내려갑니다.

**Q. 2.2 케이블을 사 두면 오래 쓸 수 있나요?**
하위 기기와는 호환됩니다. 다만 지금 값을 치를 이유가 없다면, 4K 120Hz를 쓰는 동안은 Ultra High Speed로 충분합니다.

## 10. 5분 체크리스트

1. 화면 설명서에서 **4K 120Hz 지원 포트 번호**를 찾았다.
2. 그 포트에 꽂았다.
3. TV의 **입력 신호 확장** 설정을 켰다.
4. 케이블이 **Ultra High Speed** 인증인지 확인했다.
5. 라벨 **QR로 모델·길이**가 뜨는지 확인했다.
6. 사운드바·리시버를 **직결로 바꿔** 비교했다.
7. TV·콘솔 **펌웨어**를 올렸다.
8. 기기의 **해상도 자동, 120Hz 출력, 전송 속도 자동**을 확인했다.
9. 게임 자체에 **120Hz 모드**가 있는지 봤다.
10. 그래도 안 되면 **화면 모델·단자 번호·케이블 이름·중간 기기·게임 이름**을 적어 두었다.

## 참고 자료 (2026년 12월 16일 확인)

- HDMI Licensing Administrator 「HDMI 2.2 Specification Technology Overview」 — 96Gbps, 4K240·8K60 풀 크로마 10/12bit, 12K120·16K60, Ultra96 HDMI Cable, Ultra96 기능 이름(64/80/96Gbps), LIP·SBTM·eARC·VRR·ALLM·QFT·QMS, 2.1b를 대체 — https://www.hdmi.org/spec/hdmi2
- HDMI LA 「HDMI Ultra96 Feature Name」 — Ultra High Speed HDMI Cable은 최대 48Gbps 구성에 적용, Ultra96은 96Gbps와 모든 HDMI 2.2 응용 — https://www.hdmi.org/spec2sub/ultra96
- HDMI LA 「ULTRA HDMI CABLES」 — Ultra96(최대 96Gbps)와 Ultra High Speed(최대 48Gbps, 2020년 출시), 의무 인증 프로그램·Forum ATC 시험, 포장 인증 라벨 QR로 브랜드·모델·길이 확인, 외피에 이름 인쇄, **Category 3 = Ultra High Speed / Category 4 = Ultra96**, eARC는 Ultra 케이블 권장 — https://www.hdmi.org/spec2sub/ultrahdmicables
- HDMI LA 「HDMI 2.2 Specification: More Bandwidth for Richer Color and Immersive Entertainment」(2026-08-19) — 10bit는 8bit보다 픽셀당 약 25% 많은 데이터, 대역폭이 모자라면 기기가 주사율·색 세부 정보를 자동으로 낮춤, 12bit는 4,096단계 — https://www.hdmi.org/blog/detail/189
- HDMI LA 「HDMI FORUM RELEASES VERSION 2.1 OF THE HDMI SPECIFICATION」(2017-11-28) — 8K60·4K120·최대 10K, 48Gbps, Ultra High Speed HDMI Cable, Dynamic HDR, eARC, VRR·QMS·QFT·ALLM — https://www.hdmi.org/announce/detail/172
- HDMI LA 「Top Three Applications Driving the Need for HDMI 2.1 Products」(2020-12-14) — 48Gbps와 4K120·8K60 구현에 Ultra High Speed 케이블이 필요, TV마다 지원하는 2.1 기능이 다르므로 확인 필요 — https://www.hdmi.org/blog/detail/123
- 플레이스테이션 「PS5 콘솔 해상도 변경 방법」 — HDMI 2.1·4K 120Hz 지원, 4K 120Hz 문제 해결 점검 항목(TV 지원 여부·펌웨어·Ultra High Speed 케이블·직결 여부·HDMI 2.1 포트·해상도 자동/2160p·영상 전송 속도 자동), 전송 속도 -1/-2는 4K 120Hz 출력을 제한, 8K는 DSC 지원 TV 필요, 120Hz는 TV와 게임이 함께 지원해야 함 — https://www.playstation.com/ko-kr/support/hardware/ps5-4k-resolution-guide/
- 픽얼리 가이드 — [빔프로젝터 거리·밝기 — 투사비와 ANSI 루멘](/articles/projector-throw-distance-brightness-guide)
- 계산 — 필요 대역폭은 CTA-861 타이밍(4K 60Hz 픽셀 클럭 594MHz, 4K 120Hz 1,188MHz)에 픽셀당 비트(4:4:4 8bit 24, 10bit 30, 4:2:0 10bit 15)를 곱하고, 전송 부호화 여유(18/16)를 더해 구했습니다.

※ 이 글은 일반 정보이며 특정 기기의 동작을 보장하지 않습니다. 지원 여부는 화면·기기의 설명서와 제조사 안내로 확인하십시오.

---

### 태그
#HDMI2.1 #4K120Hz #UltraHighSpeedHDMI #48Gbps #HDMI2.2 #Ultra96 #96Gbps #VRR #eARC #PS5120Hz #HDMI인증라벨 #픽얼리가이드
