# Quant Arbitrage Lab

## What's Inside

> This is an [Agent Company](https://agentcompanies.io) package from [Paperclip](https://paperclip.ing)

| Content | Count |
|---------|-------|
| Agents | 4 |
| Projects | 4 |
| Skills | 13 |

금융 차익거래 비효율성을 조사하고, 비효율성을 이용한 거래 아이디어(자동화 봇 스펙)와 임원용 인터랙티브 보고서를 4단계 자동 워크플로로 생성하는 Paperclip Agent Company. 1차 대상은 암호화폐(BTC/USDT, Binance USDT-M + 거래소간·펀딩·베이시스·삼각), ETH/USDT 로 변수 치환 재실행해 재현성을 검증한다.

> ⚠️ 모든 산출물은 미래 수익을 보장하지 않으며 "무위험"으로 단정하지 않는다. 모든 기회는 체결비용·슬리피지·리스크 가정을 명시한 **이론적 기회**다. 봇은 **스펙·페이퍼트레이딩 한정**이며 실거래 자금 집행은 보드의 별도 명시 승인이 필요하다.

### Agents

| Agent | Role | Reports To |
|-------|------|------------|
| 시장 데이터 리서처 | researcher | ceo |
| 차익거래 분석가 | general | ceo |
| 봇·슬라이드 제작자 | engineer | ceo |
| CEO | CEO | — |

### Projects

- **Onboarding**
- **시장 데이터 수집 시스템** — 거래소 API·공시·공개 데이터셋·Bright Data 게이트를 통합해 {ASSET} + {VENUES} 의 가격·펀딩비·베이시스·스프레드·호가 스냅샷을 한 task 안에서 UTC 동기화 수집·구조화하는 파이프라인.
- **비효율성 분석 + 기회 매트릭스 + 팩트체크** — pandas/numpy/plotly로 정제·통합·분석. 비효율성(거래소간·펀딩비·베이시스·삼각·통계적) 자동 식별 + 체결비용·슬리피지·리스크 차감 순엣지 산출 + 기회/리스크 매트릭스 + 원본 재fetch 팩트체크.
- **봇 설계 + 보고서 빌더** — 비효율성별 봇 로직(트리거·가드레일) 스펙 설계 + Next.js 15 + Tremor + ECharts 인터랙티브 보고서 5개 페이지(홈·기회매트릭스·차트·리스크/팩트체크·봇전략) → Vercel 배포.

### Skills

| Skill | Description | Source |
|-------|-------------|--------|
| arbitrage-glossary | 차익거래 조사 산출물의 표기·용어·단위(bps/펀딩/UTC) 일관성을 보장하는 회사 공통 사전. 모든 에이전트 상속. | local (namhojun-dev/quant-skills) |
| arbitrage-opportunity-matrix | 수집 신호 → 비효율성 식별 → 비용 차감 순엣지 → 기회/리스크 매트릭스 도출 분석 패턴. 차익거래 분석가가 사용. | local (namhojun-dev/quant-skills) |
| market-data-evidence-citation | endpoint+UTC 인용 보존, 사실/추정 분리, 보장·권유 어휘 및 시크릿 평문 차단. 모든 에이전트 상속. | local (namhojun-dev/quant-skills) |
| nextjs-tremor-report | Next.js 15 + shadcn/ui + Tremor + ECharts 인터랙티브 보고서 빌드 + Vercel 배포 (재사용 빌더). 봇·슬라이드 제작자가 사용. | local (namhojun-dev/quant-skills) |
| brightdata-cli / scrape / search / bright-data-best-practices | 거래소 공지·규제 뉴스·차단 페이지 우회용 데이터 수집 CLI. 시장 데이터 리서처가 사용. | [github](https://github.com/brightdata) |
| paperclip 외 6종 | paperclip 공식 운영 스킬 (heartbeat·delegation·memory 등). | [github](https://github.com/paperclipai/paperclip/tree/master/skills) |

## Getting Started

```bash
# 한 줄로 회사 + 4 agents + 4 projects + skills 셋업
paperclipai company import https://github.com/namhojun-dev/quant-arbitrage-lab --ref main --yes
```

### Import 가 채우지 않는 것 — VERCEL_API_TOKEN secret

회사 import 후 봇·슬라이드 제작자가 인터랙티브 보고서를 Vercel 에 배포하려면 `VERCEL_API_TOKEN` 이 필요하다.

1. [Vercel Tokens 페이지](https://vercel.com/account/tokens) 에서 새 토큰 발급
2. paperclip 콘솔 → Settings → Secrets → New Secret → name=`VERCEL_API_TOKEN`
3. 봇·슬라이드 제작자가 다음 wake 시 자동 사용 (컨테이너 `.env` inherit)

### Import 가 채우지 않는 것 — 거래소 데이터 접근

단계 1 의 시장 데이터 수집은 **거래소 공개 REST API(읽기 전용)** 와 **brightdata CLI** 만 사용한다. 거래소 API 키는 필요하지 않다(공개 마켓데이터 엔드포인트만 사용). brightdata 는 `scripts/setup.sh` 가 CLI 를 설치하고, 컨테이너에서 `brightdata login --device` 로 1회 OAuth 인증한다.

> **읽기 전용 / 페이퍼트레이딩 원칙**: 이 회사는 실거래 주문 라우팅·출금 권한 키·실거래 자금 집행을 하지 않는다. 봇은 로직·트리거·가드레일 스펙까지만 산출한다.

### Import 가 채우지 않는 것 — Goals

> 현재 `paperclipai/v1` 매니페스트 schema 는 Goals 트리를 portable 하게 표현하지 못한다. import 는 회사·에이전트·프로젝트·스킬만 셋업하고 goals 는 비어 있는 상태로 시작한다. 콘솔 GUI 또는 POST API 로 목표 트리를 만들고, 각 Project 를 `PATCH /api/projects/{id}` 의 `goalId` 로 연결한다.

See [Paperclip](https://paperclip.ing) for more information.

---
Adapted for quant arbitrage research from the Paperclip Agent Company template.
