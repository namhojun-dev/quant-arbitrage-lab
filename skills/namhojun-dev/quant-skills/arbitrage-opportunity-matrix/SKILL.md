---
name: "arbitrage-opportunity-matrix"
description: "시장 데이터 리서처가 수집한 가격·펀딩비·베이시스·스프레드 신호로부터 차익거래 기회/리스크 매트릭스를 도출하는 분석 패턴. 각 비효율성을 유형·gross→net edge·capacity·decay·dominant risk 로 분류하고, 모든 항목에 근거 endpoint+UTC ts 또는 시그널 값을 명시한다. 원시 스프레드를 수익으로 단정하지 않고 비용 스택을 전부 차감한다. Quant Arbitrage Lab 의 차익거래 분석가 에이전트가 사용한다."
slug: "arbitrage-opportunity-matrix"
key: "namhojun-dev/quant-skills/arbitrage-opportunity-matrix"
---

# Arbitrage Opportunity / Risk Matrix — 분석 패턴

수집 신호 → 비효율성 식별 → **비용 차감 순엣지** → 기회/리스크 매트릭스. 이 순서를 건너뛰지 않는다.

## 1. 비효율성 식별 (유형별 gross 산식)

- `cross_exchange`: gross_bps = (best_bid_venueB − best_ask_venueA) / mid × 10000
- `triangular`: gross = (leg1 × leg2 × leg3) − 1, bps 환산
- `funding_rate`: 기대 펀딩 수취(보유기간 합) − 헤지 비용
- `cash_and_carry_basis`: ((futures − spot) / spot) × (365 / days_to_settle) → 연율 %

## 2. 순엣지(net edge) — 비용 스택 전부 차감 (반드시 표로)

```
net = gross
      − maker_fee − taker_fee          (양 레그 합)
      − slippage(현실 체결 size, 호가뎁스 기반)
      − funding_cost(보유기간)
      − transfer/settle_latency_cost   (출금/정산 지연 동안의 가격리스크·기회비용)
      − financing                       (담보/차입 비용)
```

각 차감 항목의 출처(수수료 티어 endpoint, 호가뎁스 ts)를 명시. **gross 를 net 으로 둔갑시키지 않는다.**

## 3. 매트릭스 컬럼 (항목당)

| 필드 | 설명 |
|---|---|
| type | 위 유형 키 |
| gross_bps | 비용 차감 전 |
| cost_stack | 차감 산식 요약 |
| net_bps | 비용 차감 후 (이론적) |
| capacity | 체결가능 규모 (호가뎁스 기반 USD) |
| decay | 엣지 반감기 (관측된 지속시간) |
| dominant_risk | 청산 / 카운터파티 / 출금중단 / 디페그 / 체결 / 레짐 중 |
| evidence | endpoint + UTC ts |

## 4. 규칙

- net_bps ≤ 0 이면 "이론적 기회 없음(비용에 잠식)"으로 명시 — 억지로 양수로 만들지 않는다.
- 단일 틱이 아니라 다중 동기화 스냅샷으로 확인된 것만 "관측된 비효율성".
- 모든 항목에 dominant_risk 1개 이상. 리스크 빈칸 금지.
- "무위험"·"확정" 표현 금지. 전부 이론적·비용/리스크 가정 동반.
