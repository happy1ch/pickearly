---
slug: ram-ddr4-ddr5-lpddr5x-upgrade-guide
cat: guide
title: "노트북·PC 램 고르는 법 — DDR4·DDR5·LPDDR5X와 듀얼채널"
short_title: |
  노트북·PC 램 고르는 법
  DDR4·DDR5·LPDDR5X
  듀얼채널·온보드 구분
excerpt: "램 성능은 'DDR5-5600' 한 줄로 정해지지 않습니다. DDR4(2133~3200 MT/s·1.2V·SODIMM 260핀)와 DDR5(4800~9200 MT/s·1.1V·SODIMM 262핀)는 노치가 달라 서로 꽂히지 않고, LPDDR5X는 최대 8533Mbps·64비트 68.3GB/s지만 대부분 메인보드에 납땜된 온보드입니다. MT/s×8바이트 대역폭 계산(DDR4-3200 25.6, DDR5-5600 44.8, 듀얼 DDR5-6400 102.4GB/s), 듀얼채널·2DPC 감속, 작업 관리자에서 속도·슬롯·폼팩터 확인법, Intel N95 1채널·최대 16GB와 LG 그램 온보드 16GB 사례, Windows 11 4GB·Copilot+ PC 16GB 기준까지 정리한 제휴 링크 없는 가이드입니다."
date: 2026-12-25
updated: 2026-12-25
thumb: assets/images/thumb-ram.png
thumb_alt: "노트북·PC 램 고르는 법 — DDR4·DDR5·LPDDR5X와 듀얼채널 (픽얼리 구매 가이드)"
og: assets/og/og-ram.png
tags:
  - "램 고르는 법"
  - "DDR4 DDR5 차이"
  - "LPDDR5X"
  - "듀얼채널"
  - "SODIMM 262핀"
  - "노트북 램 업그레이드"
  - "메모리 대역폭"
  - "작업 관리자 메모리"
  - "온보드 램"
  - "Intel N95"
  - "구매 가이드"
notice_label: "정보 안내"
notice: "이 글은 제휴 링크도 구매 버튼도 없는 정보성 가이드입니다. 기준일은 2026년 12월 25일이고, JEDEC DDR5·LPDDR5X 발표문, Intel Processor N95 사양, Kingston·Crucial 기술 문서, Microsoft Windows 11 사양 페이지를 확인해 정리했습니다. 대역폭·지연 계산값은 픽얼리 계산임을 본문에 밝혔습니다. 최대 용량과 지원 속도는 노트북·메인보드 제조사 사양을 우선하십시오."
takeaways_title: "이 글에서 먼저 확인할 세 가지"
takeaways:
  - "대역폭은 <b>MT/s × 8바이트</b>입니다. DDR4-3200은 1채널 <b>25.6GB/s</b>, DDR5-5600은 <b>44.8GB/s</b>, LPDDR5X-8533은 <b>68.3GB/s</b>. 같은 모듈 2개를 꽂으면 듀얼채널로 <b>대역폭이 2배</b>(DDR5-6400 ×2 = 102.4GB/s)가 됩니다."
  - "DDR4와 DDR5는 <b>노치·핀 수·전압이 달라 서로 꽂히지 않습니다</b>. 노트북 SODIMM은 DDR4 260핀·DDR5 262핀(1.2V vs 1.1V). LPDDR5X는 메인보드에 붙은 <b>온보드</b>라 나중에 용량을 늘릴 수 없습니다."
  - "사기 전에 <b>작업 관리자 > 성능 > 메모리</b>에서 속도·슬롯 사용·폼팩터를 먼저 봅니다. Windows 11 최소는 4GB, Copilot+ PC는 <b>16GB DDR5/LPDDR5</b>. Intel N95는 채널 1개·최대 16GB라 슬롯이 하나뿐인 미니PC의 상한을 정합니다."
featured: false
order: 0
draft: false
---

# 노트북·PC 램 고르는 법 — DDR4·DDR5·LPDDR5X와 듀얼채널

*기준일 2026년 12월 25일. JEDEC DDR5(2020-07-14)·LPDDR5X(2021-07-28) 발표문, Intel Processor N95 사양(ARK), Kingston·Crucial 기술 문서, Microsoft Windows 11 사양 페이지를 확인해 정리했습니다. 대역폭·지연은 픽얼리 계산임을 본문에 밝혔습니다. 이 글에는 제휴 링크가 없습니다.*

노트북이나 PC가 느려지면 가장 먼저 "램을 늘릴까"를 생각합니다. 그런데 상품 페이지에서 **DDR5-5600 16GB**를 사도, 내 노트북이 DDR4 슬롯이면 꽂히지 않고, **LPDDR5X 16GB**가 탑재된 노트북은 애초에 램을 늘릴 수 없습니다. 같은 16GB라도 **세대(DDR4·DDR5·LPDDR5X)와 패키지(SODIMM·온보드), 채널 구성**이 성능과 업그레이드 가능성을 가립니다.

이 글은 ① DDR4·DDR5·LPDDR5X를 스펙 표에서 구분하는 법, ② MT/s와 GB/s를 계산해 내 기기에 맞는 속도를 고르는 법, ③ 듀얼채널이 왜 같은 램 두 개여야 하는지, ④ 작업 관리자에서 내 PC 상태를 확인하는 순서, ⑤ 용도별 용량을 정하는 기준을 다룹니다. 저장장치는 [SSD 고르는 법 — PCIe 4.0·5.0·TLC·QLC·TBW·DRAM](/articles/ssd-nvme-buying-guide)에, 실제 기기의 램 구성은 [LG 그램 AI 16](/articles/lg-gram-ai-16-16zb90s)과 [GMKtec G3S 미니PC](/articles/gmktec-g3s-mini-pc) 글에서 볼 수 있습니다.

![DDR4·DDR5·LPDDR5X 비교 — 속도·전압·핀 수·대역폭·온보드 (도해 = 픽얼리)](ram-fig-spec.png)

## 1. 한눈에 — DDR4·DDR5·LPDDR5X

| 항목 | DDR4 | DDR5 | LPDDR5X |
|---|---|---|---|
| JEDEC 속도 | 2133~3200 MT/s | 4800~9200 MT/s | LPDDR5 6400 · LPDDR5X **8533 Mbps** |
| 전압 | 1.2V | 1.1V | 저전력(모바일·슬림 노트북) |
| 모듈 | SODIMM **260핀** · DIMM 288핀 | SODIMM **262핀** · DIMM 288핀 | 대부분 **온보드(납땜)** |
| 채널 구조 | 64비트 1채널 | 32비트 **2서브채널** | 통합 메모리(64비트) |
| 1모듈 대역폭 | 3200 × 8B = **25.6GB/s** | 5600 × 8B = **44.8GB/s** | 8533 × 8B = **68.3GB/s** |
| ODECC(온다이 ECC) | 없음 | 있음(칩 내부) | — |
| 업그레이드 | 슬롯 교체(모델에 따라 온보드) | 슬롯 교체(모델에 따라 온보드) | 불가(대부분) |

DDR5는 2020-07-14 JEDEC **JESD79-5**로 발표됐습니다. JEDEC은 "DDR4의 마지막 속도 3.2Gbps보다 50% 빠른 4.8Gbps로 출발하고, 대역폭은 DDR4의 두 배"라고 밝혔습니다. 전압은 1.2V에서 **1.1V**로 낮아졌고, 모듈에 **전원 관리 칩(PMIC)** 이 올라가고, **온다이 ECC(ODECC)** 가 칩 안의 비트 오류를 고칩니다.

주의할 점은 ODECC가 **서버·워크스테이션용 모듈 ECC와 다르다**는 것입니다. Kingston은 "온다이 ECC는 DRAM 칩 내부의 오류만 고치고, 칩 밖이나 모듈과 메모리 컨트롤러 사이 버스의 오류는 고치지 못한다"고 설명합니다. Crucial도 "모듈 수준 ECC와 혼동하지 말 것"이라고 적습니다. 일반 데스크톱용 DDR5는 여전히 비(非)ECC 메모리입니다.

LPDDR5X는 2021-07-28 JEDEC **JESD209-5B**에 포함된 **LPDDR5의 선택 확장**입니다. LPDDR5의 속도를 6400Mbps에서 **8533Mbps**로 올렸고(33% 향상), 64비트 기준 대역폭은 51.2GB/s에서 **68.3GB/s**가 됩니다. 모바일·슬림 노트북의 저전력 메모리라 대부분 메인보드에 납땜되어 있어, 노트북을 살 때 정한 용량이 마지막 용량이 됩니다.

## 2. 속도(MT/s)와 대역폭(GB/s) — 숫자 읽는 법

램의 "3200", "5600"은 MHz가 아니라 **MT/s(초당 메가 전송)** 입니다. DDR은 클럭마다 두 번 전송하므로 1600MHz 클럭의 DDR4-3200은 3200MT/s로 표기하고, 작업 관리자에는 1600MHz로 보일 수 있습니다. 대역폭은 1채널(64비트 = 8바이트) 기준으로 이렇게 계산합니다.

> **대역폭(GB/s) = MT/s × 8바이트 ÷ 1,000** (픽얼리 계산)

| 모듈 | MT/s | 1개(1채널) | 2개(듀얼채널) |
|---|---|---|---|
| DDR4-3200 | 3200 | **25.6GB/s** | **51.2GB/s** |
| DDR5-4800 | 4800 | **38.4GB/s** | **76.8GB/s** |
| DDR5-5600 | 5600 | **44.8GB/s** | **89.6GB/s** |
| DDR5-6400 | 6400 | **51.2GB/s** | **102.4GB/s** |
| LPDDR5X-8533(64비트) | 8533 | **68.3GB/s** | — |

Kingston의 표에도 6400MT/s DDR5 모듈이 **51.2GB/s/모듈**, 5600MT/s는 44.8GB/s/모듈, 3200MT/s DDR4는 25.6GB/s/모듈로 적혀 있어 같은 계산입니다. Kingston은 "DDR5-6400 모듈은 1채널에서 51.2GB/s, 동일한 두 개를 꽂으면 102.4GB/s"라고 예를 듭니다.

![메모리 대역폭 — DDR4-3200 25.6GB/s에서 듀얼 DDR5-6400 102.4GB/s까지 (도해 = 픽얼리)](ram-fig-bandwidth.png)

### 2-1. CL 숫자는 나노초로 바꿔 비교합니다

"DDR5-4800 CL40이 DDR4-3200 CL22보다 느리다"는 말은 반만 맞습니다. CL(CAS Latency)은 **사이클 수**이고, 실제 시간은 속도로 나눠야 합니다.

| 스펙 | 실제 지연(2000 ÷ MT/s × CL) |
|---|---|
| DDR4-3200 CL22 | **13.75ns** |
| DDR5-4800 CL40 | **16.67ns** |
| DDR5-5600 CL46 | **16.43ns** |
| DDR5-6400 CL52 | **16.25ns** |

CL 숫자만 보면 DDR5가 느려 보이지만, Crucial이 비교한 **시스템 지연**은 DDR4-3200 CL22가 90.0ns, DDR5-4800 CL40이 92.8ns로 사실상 같았습니다. 일상 사용에서 체감 차이보다 **용량과 채널 구성**이 먼저입니다.

### 2-2. 듀얼채널 — 같은 램 두 개가 128비트

Kingston은 "한 모듈(1채널)로 쓰는 PC에 **같은 모듈 하나**를 더해 듀얼채널이 되면 대역폭이 사실상 두 배가 된다"고 설명합니다. 64비트 버스 두 개를 동시에 쓰기 때문입니다. 그래서 램을 늘릴 때는 **같은 용량·속도의 2개(킷)** 를 사서, 메인보드 설명서가 지정한 슬롯(A2·B2 등)에 꽂는 편이 좋습니다.

반대로 조심할 점도 있습니다.

- **네 개를 꽂아도 쿼드채널이 아닙니다.** Kingston은 "4개를 꽂으면 쿼드채널이 아니라 오히려 2DPC(채널당 2개) 감속이 생긴다"고 적습니다.
- **2DPC 감속**: DDR5-5600은 1DPC에서 5600이지만, 2DPC에서 Intel Core Ultra 200·800시리즈는 4400, Z790은 4000(1R+1R)·3600(2R+2R), AMD 라이젠 9000(AM5)은 3600으로 내려갑니다(Kingston 표).
- **속도를 섞으면 가장 느린 쪽에 맞춰집니다.** Intel은 "속도를 섞으면 보드가 지원하는 가장 낮은 주파수로 내려간다"고 안내하고, Crucial도 "시스템은 설치된 가장 느린 모듈 속도로 동작한다"고 적습니다.

## 3. 내 PC·노트북 램 확인 — 작업 관리자 4단계

업그레이드 전에 새로 열어 볼 필요가 없습니다. Windows 11에서는 **작업 관리자**에서 대부분 확인됩니다.

1. `Ctrl+Shift+Esc` → **성능** → **메모리**. 오른쪽 위에 총 용량, 아래쪽에 **속도 / 슬롯 사용 / 폼팩터 / 하드웨어 예약**이 보입니다.
2. **슬롯 사용**이 `1 of 2`면 빈 슬롯이 하나. `0 of 0`이거나 슬롯 항목이 없으면 메모리가 메인보드에 납땜된 **온보드**일 가능성이 큽니다.
3. 슬롯별 용량·속도는 PowerShell에서 확인합니다.

```powershell
Get-CimInstance Win32_PhysicalMemory |
  Select-Object DeviceLocator, Capacity, Speed, ConfiguredClockSpeed
```

4. **속도가 라벨보다 낮다면** ① 섞인 모듈 중 가장 느린 속도 ② CPU·메인보드의 지원 한계 ③ 데스크톱의 XMP/EXPO 미설정 ④ MHz와 MT/s 혼동(1600MHz = DDR4-3200)을 차례로 봅니다.

![내 PC 램 확인 — 작업 관리자 성능 > 메모리와 PowerShell (도해 = 픽얼리)](ram-fig-check.png)

| 작업 관리자 항목 | 뜻 |
|---|---|
| 총 용량 | Windows가 쓸 수 있는 물리 메모리(하드웨어 예약만큼 설치량보다 조금 작음) |
| 속도 | 펌웨어(SMBIOS)에서 읽은 동작 속도 |
| 슬롯 사용 | 사용 중인 슬롯 수 / 전체 슬롯 수 |
| 폼팩터 | DIMM(데스크톱) 또는 SODIMM(노트북) |
| 하드웨어 예약 | 내장 그래픽·펌웨어 등이 가져간 메모리 |

작업 관리자가 펌웨어 값을 잘못 읽어 속도나 하드웨어 예약이 다르게 보일 수 있다고 Microsoft가 안내합니다. BIOS·PowerShell·작업 관리자의 값이 다르면 **BIOS와 제조사 사양**을 기준으로 봅니다.

## 4. DDR4·DDR5 SODIMM 구분 — 260핀 vs 262핀, 노치 위치

데스크톱 DIMM은 DDR4·DDR5 모두 288핀이지만 **노치 위치가 달라** 서로 꽂히지 않습니다. 노트북 SODIMM은 핀 수부터 다릅니다.

| 구분 | DDR4 | DDR5 |
|---|---|---|
| 노트북 SODIMM | **260핀** · 1.2V | **262핀** · 1.1V |
| 데스크톱 DIMM | 288핀 · 1.2V | 288핀 · 1.1V(노치 위치 다름) |
| 전원 관리 | 메인보드 | 모듈 위 PMIC |
| 최대 모듈 용량(UDIMM/SODIMM) | 최대 32GB | 최대 64GB |

플랫폼도 갈립니다. Kingston에 따르면 Intel 12~14세대(LGA 1700)는 **DDR4 보드와 DDR5 보드가 따로 있고**, 800시리즈(Arrow Lake·LGA 1851)는 DDR5 전용입니다. AMD는 AM4가 DDR4 전용, AM5(라이젠 7000·8000·9000)가 DDR5 전용입니다. 같은 CPU라도 메인보드가 어느 쪽을 지원하는지 먼저 봅니다.

노트북은 한 단계 더 까다롭습니다.

- **슬롯형 SODIMM**: 슬롯이 있으면 같은 세대(핀 수)의 SODIMM으로 교체·증설합니다. `1 of 2`면 빈 슬롯에 같은 용량·속도를 추가합니다.
- **온보드**: LPDDR5X처럼 메인보드에 붙은 메모리는 교체·증설이 불가능합니다. [LG 그램 AI 16 16ZB90S](/articles/lg-gram-ai-16-16zb90s)는 **16GB LPDDR5X 온보드**라 32GB가 필요하면 그 사양으로 사야 합니다.
- **CPU의 상한**: [GMKtec G3S](/articles/gmktec-g3s-mini-pc)의 Intel N95는 Intel ARK 기준 **메모리 채널 1개, 최대 16GB**(DDR4 3200·DDR5 4800·LPDDR5 4800). 8GB DDR4 SODIMM 1개가 들어 있고, 16GB로 바꿔도 여전히 1채널입니다.

## 5. 얼마나 필요할까 — 8·16·32GB와 Windows 기준

Microsoft의 공식 기준은 이렇습니다. Windows 11 최소 사양은 **RAM 4GB·저장장치 64GB**이고, **Copilot+ PC**는 NPU 40 TOPS 이상에 **16GB DDR5/LPDDR5**·256GB SSD/UFS를 요구합니다.

| 용도 | 권장 용량 | 이유 |
|---|---|---|
| 문서·웹 몇 탭·영상 | **8GB** | Windows 11 최소 4GB보다 여유. 브라우저 탭 수십 개는 빠듯 |
| 사무·탭 다수·라이트 편집 | **16GB** | Copilot+ PC 최소 기준. 2026년 노트북의 기본선 |
| 사진 편집·대용량 스프레드시트·가상머신 | **32GB** | 여러 작업을 동시에 띄우는 용도 |
| 로컬 AI·영상 편집 | **32GB 이상** | 모델·프로젝트가 RAM에 상주 |

작업 관리자의 **사용 중** 비율이 계속 80~90%에 머물거나, **커밋됨**이 설치된 물리 메모리를 크게 넘으면 용량이 부족하다는 신호입니다. 반대로 평소 40%대라면 램을 늘려도 체감은 작고, 저장장치(SSD)나 CPU가 병목일 수 있습니다. 램을 늘려도 저장 공간은 그대로이므로, 저장장치가 원인이라면 [SSD 고르는 법](/articles/ssd-nvme-buying-guide)의 슬롯·PCIe 세대·TLC/QLC를 먼저 봅니다.

![램 고르는 순서 — 폼팩터·세대, 용량, 짝, 확인 (도해 = 픽얼리)](ram-fig-pick.png)

## 6. 사기 전 체크리스트

1. **폼팩터**: 데스크톱은 DIMM, 노트북은 SODIMM인지 확인했다(작업 관리자 폼팩터).
2. **세대**: DDR4인지 DDR5인지 확인했다. 노트북 SODIMM은 DDR4 260핀·DDR5 262핀으로 서로 안 맞는다.
3. **온보드 여부**: 슬롯 사용이 `0 of 0`이면 납땜된 온보드. 증설이 불가능하다.
4. **최대 용량·속도**: CPU(Intel ARK 등)와 노트북·메인보드 제조사 사양의 ‘최대 메모리’를 확인했다. 예: N95는 최대 16GB·1채널.
5. **채널**: 같은 용량·속도의 **2개(킷)** 를 사서 듀얼채널로. 네 개를 꽂아도 쿼드채널이 아니다.
6. **속도**: 표시된 속도가 라벨보다 낮으면 혼용(가장 느린 모듈)·보드 한계·XMP 미설정·MHz/MT/s 혼동을 확인했다.
7. **용도**: 8GB는 문서·웹, 16GB는 사무·탭 다수, 32GB는 사진·영상·가상머신·로컬 AI.
8. **해외직구라면**: 전파·안전 인증(KC)과 관부가세를 확인했다. 조회법은 [알리 전자제품 KC 인증 조회 가이드](/articles/kc-cert-check-overseas-electronics)에 정리했다.

## 7. 자주 묻는 질문

**Q. DDR4와 DDR5를 같이 꽂아도 되나요?**
안 됩니다. Kingston은 전기적·신호 규격이 다르고 노치 위치도 달라 서로 호환되지 않는다고 밝힙니다. DDR4에서 DDR5로 가려면 메인보드와 CPU를 함께 바꿔야 합니다.

**Q. DDR5-5600과 DDR5-6400은 체감 차이가 큰가요?**
대역폭은 44.8GB/s에서 51.2GB/s로 약 14% 차이입니다(픽얼리 계산). 일상 사무·웹에서는 차이가 작고, 내장 그래픽·압축·대용량 처리처럼 메모리 대역폭을 쓰는 작업에서 차이가 납니다. 중요한 것은 속도보다 **듀얼채널(2개)** 과 **용량**입니다.

**Q. 램 8GB 하나를 16GB 하나로 바꾸면 빨라지나요?**
용량이 부족해서 느렸다면 좋아집니다. 다만 1채널 구성은 그대로라 대역폭은 오르지 않습니다. Intel N95처럼 채널이 1개인 CPU는 채널 수 자체를 늘릴 수 없습니다.

**Q. LPDDR5X가 DDR5보다 빠른가요?**
속도 숫자는 LPDDR5X-8533(68.3GB/s)이 DDR5-5600(44.8GB/s)보다 높습니다. 다만 LPDDR5X는 대부분 **온보드**라 용량을 바꿀 수 없고, 노트북 모델마다 메모리 버스 폭과 설정이 다릅니다. 대역폭만 보고 고르지 말고 용량(16GB·32GB)과 업그레이드 가능성을 함께 봅니다.

**Q. Windows 11에서 램 4GB면 쓸 수 있나요?**
Microsoft의 최소 사양은 4GB입니다. 다만 브라우저·문서·백그라운드 앱을 함께 쓰면 8GB 이상이 실사용 기준이고, Copilot+ PC 기능을 쓰려면 16GB DDR5/LPDDR5가 필요합니다.

**Q. 노트북 램을 늘릴 수 있는지 미리 알 수 있나요?**
작업 관리자 > 성능 > 메모리의 **슬롯 사용**이 `1 of 2`처럼 나오면 빈 슬롯이 있습니다. 슬롯 항목이 없거나 `0 of 0`이면 온보드일 가능성이 큽니다. 최종 확인은 노트북 제조사 사양표의 ‘메모리 슬롯 수·최대 용량’입니다.

## 8. 참고 자료 (2026년 12월 25일 확인)

- JEDEC, JEDEC Publishes New DDR5 Standard for Advancing Next-Generation High Performance Computing Systems (2020-07-14) — JESD79-5, 4.8Gbps 출발(3200 대비 50%), 대역폭 2배, 1.2V→1.1V, 온다이 ECC, 모듈 위 전압 레귤레이터, 두 개의 40비트 서브채널 — https://www.jedec.org/news/pressreleases/jedec-publishes-new-ddr5-standard-advancing-next-generation-high-performance
- JEDEC, JEDEC Publishes New and Updated Standards for Low Power Memory Devices Used in 5G and AI Applications (2021-07-28) — JESD209-5B, LPDDR5 6400→8533Mbps, LPDDR5X 선택 확장 — https://www.jedec.org/news/pressreleases/jedec-publishes-new-and-updated-standards-low-power-memory-devices-used-5g-and-ai
- Intel, Intel Processor N95 Product Specifications — 최대 16GB, DDR4 3200·DDR5 4800·LPDDR5 4800, 메모리 채널 1개, ECC 미지원 — https://www.intel.com/content/www/us/en/products/sku/231800/intel-processor-n95-6m-cache-up-to-3-40-ghz/specifications.html
- Crucial, DDR5 RAM: Everything you need to know (2025-10-13) — DDR4 1.2V·DDR5 1.1V, UDIMM 288핀·SODIMM 260/262핀, 64비트 1채널 vs 32비트 2서브채널, ODECC와 모듈 ECC 구분, 실제 지연 계산식·시스템 지연 90.0 vs 92.8ns — https://www.crucial.com/articles/about-memory/everything-about-ddr5-ram
- Crucial, RAM Memory Speeds And Compatibility — 가장 느린 모듈 속도로 동작, 세대 간 호환 안 됨 — https://www.crucial.com/support/memory-speeds-compatability
- Kingston, DDR4 vs DDR5 DRAM: The Differences in Performance, Compatibility, and Platform Support (2026-09) — 2133~3200 vs 4800~9200MT/s, 최대 모듈 32GB vs 64GB, 6400MT/s 51.2GB/s(1채널)·102.4GB/s(듀얼), 플랫폼(LGA 1700·800시리즈·AM4·AM5) — https://www.kingston.com/en/blog/pc-performance/ddr-memory-generation-differences
- Kingston, DDR4 and DDR5 Memory Population Rules — 듀얼채널, 4개를 꽂아도 쿼드채널 아님, 2DPC 감속(5600→4400·4000·3600), 모듈당 대역폭 표 — https://www.kingston.com/en/memory/memory-population-rules
- Kingston, Performance/Gaming Memory Support FAQ — 같은 모듈 2개로 듀얼채널 시 대역폭 2배, 혼용 시 위험 — https://www.kingston.com/en/support/technical/products/gaming-memory
- Kingston, DDR5 모듈 기술 소개(MKF_954) — DDR5 SODIMM 262핀, 온다이 ECC는 칩 밖 오류를 고치지 못함 — https://media.kingston.com/kingston/articles/MKF_954-DDR5-Collateral_us.pdf
- Intel Support, Will the Memory Frequency Downgrade When Installing More DIMMs on a Motherboard? (2025-03-24) — 속도를 섞으면 가장 낮은 주파수로 내려감 — https://www.intel.com/content/www/us/en/support/articles/000057048/processors.html
- Microsoft, Windows 11 Specs and System Requirements — 최소 RAM 4GB·저장장치 64GB, Copilot+ PC 16GB DDR5/LPDDR5·256GB SSD/UFS·NPU 40 TOPS — https://www.microsoft.com/en-us/windows/windows-11-specifications
- Microsoft Windows 학습 센터, How to Check PC Specs (2026-01-20) — 설정 > 시스템 > 정보, Ctrl+Shift+Esc 성능 탭 — https://www.microsoft.com/en-us/windows/learning-center/how-to-check-pc-specs
- How-To Geek, How to Check Your RAM Amount, Type, and Speed on Windows 11 (2024-07-20 갱신) — 성능 > 메모리의 속도·폼팩터·슬롯 사용 항목 — https://www.howtogeek.com/749327/how-to-check-your-ram-amount-type-and-speed-on-windows-11/
- iTechGuides, How to See How Much RAM Is in Your PC (and Its Speed) (2026-08-08) — 작업 관리자 항목(총 용량·속도·슬롯 사용·하드웨어 예약·커밋됨), SMBIOS 값 오류 가능성 — https://www.itechguides.com/how-to-see-how-much-ram-is-in-your-pc-and-its-speed/
- 픽얼리 확인 자료 — [LG 그램 AI 16 16ZB90S](/articles/lg-gram-ai-16-16zb90s), [GMKtec G3S 미니PC](/articles/gmktec-g3s-mini-pc), [SSD 고르는 법](/articles/ssd-nvme-buying-guide), [알리 전자제품 KC 인증 조회](/articles/kc-cert-check-overseas-electronics)

※ 이 글은 일반 정보이며 특정 기기의 호환성·성능을 보장하지 않습니다. 최대 메모리 용량과 지원 속도는 CPU·메인보드·노트북 제조사 사양이 기준입니다.

---

### 태그
#램고르는법 #DDR4DDR5차이 #LPDDR5X #듀얼채널 #SODIMM262핀 #노트북램업그레이드 #메모리대역폭 #작업관리자메모리 #온보드램 #IntelN95 #픽얼리가이드
