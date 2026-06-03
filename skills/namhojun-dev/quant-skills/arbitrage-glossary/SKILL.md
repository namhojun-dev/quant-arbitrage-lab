---
name: "arbitrage-glossary"
description: "금융 차익거래 조사 산출물에서 표기·용어 일관성을 보장하는 회사 공통 용어 사전. 비효율성 유형(거래소간·삼각·펀딩비·현물선물 베이시스·통계적·캘린더·ETF NAV) 표기, 거래소·도구 명칭(Binance USDT-M, Bright Data Web Unlocker·SERP API·Datasets), bps/펀딩비/연율화 단위 규약, Next.js + Tremor + ECharts 인터랙티브 보고서 형식 명칭을 통일한다. Quant Arbitrage Lab 모든 에이전트가 상속한다."
slug: "arbitrage-glossary"
key: "namhojun-dev/quant-skills/arbitrage-glossary"
---

# Arbitrage Glossary — 회사 공통 용어/표기 규약

모든 산출물(코멘트·CSV·보고서)에서 아래 표기를 강제한다. 표기 불일치는 done 이 아니다.

## 비효율성(차익거래) 유형 표기

| 표준 표기 | 영문 키 | 정의 (1줄) |
|---|---|---|
| 거래소간 차익거래 | `cross_exchange` | 동일 자산의 거래소 A·B 간 가격차 |
| 삼각 차익거래 | `triangular` | 한 거래소 내 3통화 사이클 곱 ≠ 1 |
| 펀딩비 차익거래 | `funding_rate` | 무기한 펀딩 수취/지불 + 헤지 |
| 현물선물 베이시스 | `cash_and_carry_basis` | (선물−현물)/현물, 연율화 |
| 통계적 차익거래 | `statistical` | 평균회귀 쌍/바스켓 (리서치 비중 큼) |
| 캘린더 스프레드 | `calendar` | 만기 다른 동일 기초자산 선물 스프레드 |
| ETF NAV 차익 | `etf_nav` | ETF 시장가 vs 기초 NAV 괴리 |

## 단위·수치 규약

- 스프레드/엣지: **bps**(basis point, 0.01%) 로 통일. % 병기 금지.
- 펀딩비: **%/funding interval** (예: 0.01%/8h) 로 표기하고 연율 환산 시 별도 컬럼.
- 베이시스: **연율화(%)** 로 표기.
- 시각: 전부 **UTC ISO8601** (예: 2026-06-03T04:00:00Z). 로컬시각 금지.
- gross/net 구분 필수: 비용 차감 전은 `gross`, 차감 후는 `net` 라벨.

## 거래소·도구 표기

- 거래소: `Binance USDT-M`, `OKX`, `Bybit` (대소문자 고정).
- Bright Data 제품: `Web Unlocker`, `SERP API`, `Datasets` (정확 명칭).
- 보고서 스택: `Next.js 15`, `Tremor`, `ECharts`, `Vercel`.

## 금지 어휘 (평가/보장)

"무위험", "확정 수익", "보장", "추천", "매수/매도 권유" 사용 금지.
→ 대체: "이론적 기회", "관측", "순엣지(net edge)", "비용 차감 후".

## 보고서 페이지 명칭 (5종 고정)

홈 · 기회매트릭스(Opportunity Matrix) · 차트(Charts) · 리스크/팩트체크(Risk & Fact-check) · 봇전략(Bot Strategy).
