---
name: "market-data-evidence-citation"
description: "모든 산출물에서 시장·가격 데이터의 인용·근거를 보존하고 사실/추정을 분리하는 회사 공통 규칙. endpoint·UTC 스냅샷 시각 누락, 추측 어휘, 미래 수익 보장·'무위험' 단정, 투자 권유를 차단한다. 거래소 API 키·시크릿·출금 권한 키의 평문 노출을 금지한다. Quant Arbitrage Lab 모든 에이전트가 상속한다."
slug: "market-data-evidence-citation"
key: "namhojun-dev/quant-skills/market-data-evidence-citation"
---

# Market Data Evidence & Citation — 회사 공통 규칙

모든 에이전트가 상속. 위반 시 done 아님.

## 1. 인용 = endpoint + UTC ts

- 모든 가격/펀딩/베이시스/스프레드 datapoint 는 **출처 endpoint URL + UTC 스냅샷 시각**을 동반한다.
- 재검증 가능해야 한다: 동일 endpoint 를 다시 호출하면 검증할 수 있는 형태.
- staleness 표기: 수집~사용 사이 경과시간을 초/분 단위로.

## 2. 사실 / 추정 분리

- 관측된 값 = 사실 (출처 동반).
- 모델·가정에서 나온 값(기대 펀딩, 연율 환산, 슬리피지 추정) = **추정**으로 명시.
- 둘을 같은 표에서 섞지 말고 라벨(`observed` / `estimated`) 구분.

## 3. 금지 (보장/권유/평가)

- "무위험", "확정 수익", "보장된", "반드시 수익" → 금지.
- "지금 사라/팔아라", "추천" 같은 투자 권유 → 금지.
- 모든 기회는 "이론적 기회 (비용·리스크 가정 하에)" 로만 표현.
- 추측 어휘("아마", "~일 것 같다") → 금지. 모르면 "데이터 부족"으로.

## 4. 시크릿 보호

- 거래소 API key/secret, 출금 권한 키, Vercel 토큰 등은 **평문 노출 절대 금지**.
- 부득이 참조 시 첫 8자 + `***` 마스킹.
- 코드·코멘트·보고서·adapter config 어디에도 시크릿 기재 금지. 환경변수로만.

## 5. 체크리스트 (제출 전 자가 점검)

- [ ] 모든 datapoint 에 endpoint + UTC ts 있는가
- [ ] observed / estimated 라벨 구분했는가
- [ ] 보장/권유/평가 어휘 0건인가
- [ ] gross/net 구분, 비용 차감 산식 명시했는가
- [ ] 시크릿 평문 0건인가
