# 임무 (CEO 의 최상위 부트스트랩 task)

Quant Arbitrage Lab 의 첫 번째 운영 task.
**암호화폐 차익거래 비효율성 조사 보고서**를 4단계 자동 워크플로로 생성하고, 그 다음 같은 워크플로를 **ETH/USDT** 에 변수 치환으로 재실행해 재사용성을 검증한다. (동일 루틴은 주식·ETF·채권 등 타 자산군으로도 데이터 소스 어댑터만 갈아끼워 확장 가능.)

각 child issue 는 정확히 매핑된 project 아래에 만들고, 담당자는 회사 import 로 이미 만들어진 3명 직원에게만 위임한다. **추가 채용 절대 금지.**

각 child 완료 시 **사람 사용자의 명시적 코멘트 승인**을 게이트로 둔다 (아래 "사용자 승인 게이트" 섹션 참조).

> ⚠️ **금융 안전 원칙 (회사 전역)**: 어떤 산출물도 미래 수익을 보장하거나 차익거래를 "무위험"으로 단정하지 않는다. 모든 기회는 체결비용·슬리피지·펀딩·전송지연·청산/카운터파티 리스크 가정을 명시한 **이론적 기회**다. 봇 산출물은 **로직·트리거·가드레일 스펙(페이퍼트레이딩)** 까지만이며, 실거래 자금 집행은 보드의 별도 명시 승인 없이 금지.

---

# 조직 / 프로젝트 ID 맵 (child issue 생성 시 참조)

> **CEO 가 본문을 받자마자 가장 먼저 할 일** — 아래 8개 `{{...}}` placeholder 를 본인 회사의 실제 UUID 로 치환한다. 사용자가 손으로 바꾸지 않는다.
>
> 1. `GET /api/companies/{cid}/agents` 를 호출해 `role` 이 `researcher`·`analyst`·`engineer`·`ceo` 인 4명의 `id` 를 받는다.
> 2. `GET /api/companies/{cid}/projects` 를 호출해 `name` 이 `Onboarding`·`시장 데이터 수집 시스템`·`비효율성 분석 + 기회 매트릭스 + 팩트체크`·`봇 설계 + 보고서 빌더` 인 4개의 `id` 를 받는다.
> 3. 본문 안의 8개 placeholder 를 해당 UUID 로 치환한 다음, 그 치환된 본문으로 child 이슈를 만들기 시작한다.
> 4. 회사·에이전트·프로젝트 이름이 정확히 일치하지 않으면 사용자에게 코멘트로 "ID 매핑 불일치" 를 보고하고 멈춘다.

| 역할 | name | placeholder |
|---|---|---|
| 시장 데이터 리서처 | researcher | `{{MARKET_RESEARCHER_AGENT_ID}}` |
| 차익거래 분석가 | analyst (general) | `{{ARB_ANALYST_AGENT_ID}}` |
| 봇·슬라이드 제작자 | engineer | `{{BOT_BUILDER_AGENT_ID}}` |
| CEO | ceo (self) | `{{CEO_AGENT_ID}}` |

| project name | placeholder |
|---|---|
| Onboarding (이 부트스트랩 이슈 자체) | `{{ONBOARDING_PROJECT_ID}}` |
| 시장 데이터 수집 시스템 (단계 1) | `{{DATA_COLLECTION_PROJECT_ID}}` |
| 비효율성 분석 + 기회 매트릭스 + 팩트체크 (단계 2) | `{{ANALYSIS_MATRIX_PROJECT_ID}}` |
| 봇 설계 + 보고서 빌더 (단계 3, 4) | `{{BOT_REPORT_PROJECT_ID}}` |

---

# 진행 흐름 (4단계 child issue 자동 위임)

각 단계는 직전 단계가 사람 사용자의 승인까지 받은 다음에만 시작한다 (`blockedByIssueIds` + 사용자 승인 코멘트 둘 다 충족).

## 단계 1 — 시장 데이터 리서처에게 위임

- **assigneeAgentId**: `{{MARKET_RESEARCHER_AGENT_ID}}` (시장 데이터 리서처)
- **projectId**: `{{DATA_COLLECTION_PROJECT_ID}}` (시장 데이터 수집 시스템)
- **parentId**: 이 부트스트랩 issue 의 id
- **title**: `[BTC/USDT] 차익거래 시장 데이터 6종 수집·구조화`
- **description**: 아래 "본문 — 단계 1" 그대로 사용

### 본문 — 단계 1

```markdown
# 임무

지정 자산군 BTC/USDT 의 차익거래 시장 데이터 6종을 거래소 공개 API·공시·공개 데이터셋·Bright Data 게이트를 통해
시각 동기화(UTC)하여 수집하고, workspace 안에 구조화 파일로 떨군다.

# 입력 변수 (1차 실행)

- ASSET: "BTC/USDT"
- PRIMARY_VENUE: "Binance USDT-M"
- VENUES: ["Binance", "OKX", "Bybit"]
- ARB_TYPES: ["cross_exchange", "funding_rate", "cash_and_carry_basis", "triangular"]

# 사용 도구 (코멘트 첫 줄에 명시)

- 거래소 공개 REST API (읽기 전용, curl / python requests)
  - 현물·선물 ticker / orderbook depth / funding rate / mark·index price
  - 예: Binance /fapi/v1/premiumIndex, /fapi/v1/depth, /api/v3/ticker/bookTicker
  - 모든 호출에 요청 시각(UTC) 기록. rate limit 준수.
- brightdata CLI (bash 셸로 직접 호출 — 컨테이너 ~/.brightdata/ 에 이미 OAuth 인증)
  - brightdata search "<query>"   — 거래소 공지·규제 뉴스·출금 중단 이슈
  - brightdata scrape <URL>        — 거래소 수수료/펀딩 정책 페이지
  - 호출 패턴은 회사 라이브러리의 brightdata-cli · scrape · search 스킬 참고
- 공식 거래소 API 문서·수수료 페이지 fetch (curl)

# 수집 절차 (산출물 6종)

1. asset_profile.md       — 계약 명세(틱/랏/수수료 티어/펀딩 주기) + 대상 거래소 (scrape + API)
2. venue_matrix.csv       — VENUES 각각의 maker/taker 수수료·펀딩 주기·출금 수수료/시간·유동성
3. price_snapshots.csv    — {ASSET} 현물·선물 동기화 가격 스냅샷 N회 (각 행 UTC ts)
4. funding_basis.json     — 무기한 펀딩비 시계열(최근 30~90일) + 현물선물 베이시스
5. spread_series.csv      — 거래소간/삼각 스프레드 + 각 레그 호가뎁스(체결가능 size)
6. dataset_imports/       — 공지·규제·뉴스·공개 데이터셋 (brightdata search/scrape)

# 신뢰 규칙

- 모든 datapoint 에 endpoint + UTC 스냅샷 시각 보존.
- 차익거래는 시간 민감 — staleness 를 초/분 단위로 표기. 동기화 안 된 가격은 별도 표시.
- 원시 스프레드를 수익으로 단정 금지 (비용 차감·순엣지는 분석가 담당).
- 차단/캡차 시 brightdata unlocker zone 으로 우회 + 코멘트에 명시.

# 절대 제약

- 추측·평가성 어휘 금지. 미공개·내부자 정보 사용 금지.
- 거래소 API 키·시크릿·출금 권한 키 평문 노출 절대 금지 (첫 8자 + ***).
- 읽기 전용 엔드포인트만. 실거래 주문 생성/수정/취소 절대 금지.
- robots.txt·ToS·거래소 rate limit 위반 금지.
- 결과는 반드시 paperclip API 코멘트로 POST.
- MCP 도구 호출 시도 금지. 거래소 REST + brightdata CLI 만 사용.

# 출력 (코멘트, 마크다운)

사용 도구: 거래소 REST API + brightdata CLI (search · scrape)

## asset_profile
| 항목 | 값 |

## venue_matrix (CSV 요약)
| venue | maker% | taker% | funding_interval | withdraw_fee | withdraw_time | source_url |

## price_snapshots (요약)
| 출처 | 스냅샷 수 | 평균가 | 동기화 오차(ms) | UTC 구간 |

## funding_basis (요약)
| 거래소 | 펀딩 평균%/8h | 펀딩 σ | 베이시스(연율%) | 관측 구간 |

## spread_series (요약)
| 유형 | 평균 스프레드(bps) | 최대(bps) | 체결가능 size | UTC 구간 |

## dataset_imports
| 데이터셋/공지 | 파일 | 행수 | 핵심 컬럼 |
```

---

## 단계 2 — 차익거래 분석가에게 위임

- **assigneeAgentId**: `{{ARB_ANALYST_AGENT_ID}}` (차익거래 분석가)
- **projectId**: `{{ANALYSIS_MATRIX_PROJECT_ID}}` (비효율성 분석 + 기회 매트릭스 + 팩트체크)
- **parentId**: 이 부트스트랩 issue 의 id
- **blockedByIssueIds**: [단계 1 child issue id]
- **title**: `[BTC/USDT] 비효율성 식별 + 순엣지 산출 + 기회/리스크 매트릭스 + 팩트체크`
- **description**: 아래 "본문 — 단계 2" 그대로 사용

### 본문 — 단계 2

```markdown
# 임무

시장 데이터 리서처(단계 1)가 떨군 6종 입력을 정제·분석해, 차익거래 비효율성을 식별하고
체결비용·슬리피지·리스크를 차감한 순엣지를 산출한 뒤 다음 5종 산출물을 만든다.

# 입력

- workspace/asset_profile.md
- workspace/venue_matrix.csv
- workspace/price_snapshots.csv
- workspace/funding_basis.json
- workspace/spread_series.csv
- workspace/dataset_imports/*
- 단계 1 시장 데이터 리서처의 paperclip 코멘트

# 사용 도구 (코멘트 첫 줄)

- pandas + numpy + plotly (워크스페이스 내 파이썬)
- (필요 시) 거래소 REST API 재호출 — 의심 datapoint 재검증 한정

# 산출물 (5종)

1. cleaned_data.parquet      — 통합·시각 정렬 정제본
2. inefficiencies.md         — 식별된 비효율성 5개 (유형·관측값·근거 endpoint/ts)
3. opportunity_matrix.json   — 기회/리스크 매트릭스 (각 항목: 유형·gross→net edge·capacity·decay·dominant risk)
4. fact_check.md             — 핵심 datapoint 10건 재검증 + 순엣지 재계산 검증
5. chart_spec.json           — 4~6개 차트 spec (봇·슬라이드 제작자용)

# 분석 절차

1. 모든 CSV/JSON 로드 → 스키마·결측·시각 동기화 점검
2. 유형별 gross 스프레드 계산:
   - cross_exchange: venue A 매수 vs venue B 매도 가격차(bps)
   - funding_rate: 펀딩 수취/지불 시계열 + 헤지 포지션 가정
   - cash_and_carry_basis: (선물−현물)/현물 연율화
   - triangular: 3-leg 사이클 곱 − 1
3. **순엣지(net edge) 산출 — 비용 스택을 전부 차감해 명시**:
   net = gross − (maker+taker fee) − slippage(현실 size) − funding(보유기간) − 전송/정산 지연비용 − financing
   → 비용 차감 산식을 표로 그대로 보여줄 것
4. capacity(체결가능 규모)·decay(엣지 반감기)·dominant risk(청산·카운터파티·출금중단·디페그·체결·레짐)
5. opportunity_matrix 자동 도출 (arbitrage-opportunity-matrix 스킬 참고)
6. 팩트 체크:
   - 핵심 datapoint 10건 → 거래소 API 재호출 → 값·timestamp 일치
   - 순엣지 → 원본에서 직접 재계산 → 오차 ±2% 이내

# 절대 제약

- "추천"·"매수"·"무위험"·"확정 수익" 평가/보장 어휘 금지. "관측"·"이론적 기회" 사용.
- 원시 스프레드를 순엣지로 둔갑 금지. 모든 엣지는 비용 차감 산식 동반.
- 자신 의견과 인용 명확 구분. 인용은 endpoint + UTC ts.
- 결과는 반드시 paperclip API 코멘트로 POST.

# 출력 (코멘트, 마크다운)

사용 도구: pandas + numpy + 거래소 API 재검증

## 식별된 비효율성 5개
1. <유형> ... — 근거: <endpoint + UTC ts 또는 시그널값>

## 기회/리스크 매트릭스
| 유형 | gross(bps) | 비용 차감 | net(bps) | capacity | decay | 주요 리스크 |

## 팩트 체크 결과
| # | datapoint | API 재호출 | 값 일치 | ts 일치 | OK |
| 순엣지 | 리서처 보고 | 재계산 | 오차% | OK |

## 종합 신뢰도
- 정정 필요: N건
- 신뢰도: 0~1.0
- 한 줄 코멘트 (이론적 기회 / 비용·리스크 가정 요약)
```

---

## 단계 3 — 봇·슬라이드 제작자에게 위임 (봇 로직 스펙 + Next.js + Tremor + Vercel 인터랙티브 보고서)

- **assigneeAgentId**: `{{BOT_BUILDER_AGENT_ID}}` (봇·슬라이드 제작자)
- **projectId**: `{{BOT_REPORT_PROJECT_ID}}` (봇 설계 + 보고서 빌더)
- **parentId**: 이 부트스트랩 issue 의 id
- **blockedByIssueIds**: [단계 2 child issue id]
- **title**: `[BTC/USDT] 자동화 봇 로직 스펙 + 인터랙티브 보고서 빌드 + Vercel 배포`
- **description**: 아래 "본문 — 단계 3" 그대로 사용

### 본문 — 단계 3

````markdown
# 임무

시장 데이터 리서처(단계 1)와 차익거래 분석가(단계 2)의 산출물을 입력으로 받아,
(A) 검증된 비효율성마다 **자동화 봇 로직 스펙**(트리거·가드레일·상태머신)을 작성하고,
(B) 임원 보고용 **인터랙티브 웹 보고서**를 Next.js + shadcn/ui + Tremor + ECharts 로 빌드해 Vercel 에 배포한다.
정적 PDF 가 아니라 슬랙·이메일로 공유 가능한 URL 을 만든다.

> 봇은 **스펙·페이퍼트레이딩 한정**. 실거래 주문 라우팅·실거래 자금 집행·출금 권한 키 사용 절대 금지.

# 입력

- workspace/{ASSET}/data/cleaned_data.parquet
- workspace/{ASSET}/data/inefficiencies.md
- workspace/{ASSET}/data/opportunity_matrix.json
- workspace/{ASSET}/data/fact_check.md
- workspace/{ASSET}/data/chart_spec.json
- 단계 1·2 의 paperclip 코멘트

# 사용 도구 (코멘트 첫 줄)

- Next.js 15 + App Router + TypeScript + Tailwind
- shadcn/ui (Card · Tabs · Accordion · Table)
- Tremor (KPI · BarChart · LineChart · DonutChart)
- ECharts (Treemap · Heatmap · Network — 복잡 차트)
- Vercel CLI (배포)
- 봇 스펙 작성: 의사코드 / 상태머신 / 설정(JSON·YAML) — 실행 코드 아님
- 회사 라이브러리의 nextjs-tremor-report 스킬에 풀 가이드 있음

# (A) 봇 로직 스펙 — 비효율성별 1개씩

각 비효율성마다 다음을 명시 (의사코드 + 설정 수준):
- data_inputs: 어떤 endpoint/스트림을 폴링/구독하는가 (읽기 전용)
- trigger_entry: 진입 조건 (예: net spread ≥ X bps for ≥ N ticks)
- trigger_exit: 청산 조건 (스프레드 수렴 / 펀딩 플립 / 타임아웃)
- sizing: 포지션 사이징 규칙 (capacity·뎁스 기반)
- guardrails (필수): max_position, max_slippage_abort, kill_switch,
  daily_loss_cap, funding_flip_exit, venue_withdraw_halt_guard
- mode: PAPER (default). LIVE 는 보드 별도 승인 시에만, 본 스펙에서는 비활성.

# (B) 사전 점검 (시작 전 통과해야 함)

```bash
node --version          # ≥ 20
vercel --version        # vercel CLI 존재 (setup.sh 가 설치)
echo "${VERCEL_API_TOKEN:0:8}***"   # 컨테이너 .env 에서 inherit
```

`VERCEL_API_TOKEN` 이 비어 있으면 즉시 사용자에게 코멘트로 알리고 진행 중단.

# (B) 스캐폴딩 + 빌드

```bash
WS=/workspace/{ASSET}
cd $WS
mkdir -p report-app && cd report-app

# 1) Next.js + Tailwind + shadcn/ui
npx create-next-app@latest . --typescript --tailwind --app --no-src-dir \
  --import-alias "@/*" --yes
npx shadcn@latest init --yes --base-color slate --css-variables true
npx shadcn@latest add card tabs accordion sheet button badge separator table --yes

# 2) Tremor + ECharts
npm i @tremor/react echarts echarts-for-react

# 3) Tailwind config 의 theme.extend 에 디자인 토큰 추가:
#    colors: { paper:"#F7F2E6", ink:"#1a1a1a", rust:"#A0522D" }
#    fontFamily: { serif:["Noto Serif KR","serif"], sans:["Noto Sans KR","system-ui"] }
#    (자세한 토큰은 nextjs-tremor-report 스킬 참조)

# 4) 페이지 구성 (분석가 산출물 → 컴포넌트 매핑)
#    app/page.tsx              홈: 핵심 비효율성 5개 + 순엣지 요약 (Tremor Metric Card)
#    app/opportunities/page.tsx 기회 매트릭스 (유형·net edge·capacity·decay·risk)
#    app/charts/page.tsx       스프레드/펀딩/베이시스 차트 (Tremor 4 + ECharts 2)
#    app/risk/page.tsx         리스크 & 팩트체크 Accordion (비용 스택·재검증)
#    app/strategy/page.tsx     봇 전략: 비효율성별 트리거·가드레일 (PAPER 모드 명시)

# 5) 로컬 빌드 검증
npm run build
```

# (B) Vercel 배포

```bash
export VERCEL_TOKEN="$VERCEL_API_TOKEN"
vercel link --yes --token "$VERCEL_TOKEN" --project "quant-arbitrage-{ASSET}"
vercel deploy --prod --yes --token "$VERCEL_TOKEN" 2>&1 | tee /tmp/vercel-deploy.log
DEPLOY_URL=$(grep -oE 'https://[a-z0-9-]+\.vercel\.app' /tmp/vercel-deploy.log | tail -1)
echo "DEPLOY_URL=$DEPLOY_URL"
```

# (B) 자가 검증

```bash
curl -sI "$DEPLOY_URL" | head -1                                       # HTTP/2 200
curl -s  "$DEPLOY_URL" | grep -oE "차익거래|펀딩|베이시스|스프레드" | sort -u   # 한글 토큰 OK
```

# 디자인 가드

- 색상: paper(#F7F2E6) + ink(#1a1a1a) + rust(#A0522D) — Tailwind config
- 폰트: Noto Serif KR (본문) + Noto Sans KR (UI)
- 좌측 4px rust accent stripe — `border-l-4 border-rust pl-4`
- corner radius ≤ 8px (`rounded-lg` 까지만)
- shadow: hard `shadow-[2px_2px_0_0_rgba(0,0,0,0.08)]`
- 금지: 글래스모피즘 · backdrop-filter · mesh gradient · 네온 · 이모지 · 사진 배경

# 절대 제약

- 데이터·문구 임의 가공 금지. 분석가 산출물 그대로 인용. 평가/보장 어휘 금지.
- 어떤 슬라이드도 "무위험"·"확정 수익" 암시 금지. 봇 슬라이드는 비용·리스크·PAPER 모드 명시.
- 실거래 주문 라우팅 코드·출금 권한 키·실집행 자동화 금지.
- `VERCEL_API_TOKEN` 평문 노출 금지 (첫 8자 + ***). 환경변수로만 사용.
- 결과는 반드시 paperclip API 코멘트로 POST + 배포 URL 명시.
- Vercel 프로젝트 명은 `quant-arbitrage-{ASSET}` 명명 규칙 준수.

# 출력 (코멘트)

사용 도구: Next.js 15 + shadcn/ui + Tremor + ECharts + Vercel + 봇 스펙(의사코드)

| 항목              | 값                                                       |
| ----------------- | -------------------------------------------------------- |
| **배포 URL**      | https://quant-arbitrage-{ASSET}-xxxx.vercel.app          |
| 페이지 수         | 5 (홈 · 기회매트릭스 · 차트 · 리스크/팩트체크 · 봇전략)  |
| 차트 수           | 6 (Tremor 4 + ECharts 2)                                 |
| 봇 스펙 수        | 비효율성별 N개 (모두 PAPER 모드 + 가드레일 명시)         |
| 디자인 가드 위반  | 0건                                                      |
| 한글 표시         | ✓ (curl + 시각 점검)                                     |
| 빌드 시간         | XmYs                                                     |
````

---

## 단계 4 — CEO 본인이 직접 처리 (Routines 변환 + ETH/USDT 재실행)

- **assigneeAgentId**: `{{CEO_AGENT_ID}}` (CEO self)
- **projectId**: `{{BOT_REPORT_PROJECT_ID}}` (봇 설계 + 보고서 빌더 — 빌드 결과물 위에서 진행)
- **parentId**: 이 부트스트랩 issue 의 id
- **blockedByIssueIds**: [단계 3 child issue id]
- **title**: `Routines 로 워크플로 패키징 + ETH/USDT 갈아끼우기`
- **description**: 아래 "본문 — 단계 4" 그대로 사용

### 본문 — 단계 4

```markdown
# 임무

단계 1~3 의 워크플로를 Paperclip Routines 로 묶고,
입력 변수 ASSET·PRIMARY_VENUE·VENUES 를 치환해 ETH/USDT 로 재실행한다.

# 절차

1. 단계 1~3 의 child issue 본문을 routine "arbitrage-research-pipeline" 으로 패키징
2. 본문의 "BTC/USDT" → {ASSET}, 거래소 리스트 → {VENUES}, ARB_TYPES 변수화
3. routine 실행:
     ASSET="ETH/USDT"
     PRIMARY_VENUE="Binance USDT-M"
     VENUES=["Binance","OKX","Bybit"]
     ARB_TYPES=["cross_exchange","funding_rate","cash_and_carry_basis","triangular"]
4. 3명 직원이 동일 워크플로로 ETH/USDT 보고서 자동 생성
5. BTC 보고서와 ETH 보고서를 나란히 비교 검증
6. (확장 노트) 동일 루틴은 데이터 소스 어댑터(거래소 API → DART/pykrx 등)만 교체하면
   주식·ETF·채권 등 타 자산군 차익거래로도 일반화 가능 — 보드에 옵션으로 제시.

# 절대 제약

- 워크플로 구조·페르소나 capabilities 변경 금지. 입력 변수만 치환.
- ETH/USDT 도 읽기 전용 API · ToS · rate limit 범위 내 수집만.
- 미래 수익 보장·실거래 집행 금지. 결과는 반드시 paperclip API 코멘트로 POST.

# 출력 (코멘트)

| 단계                  | BTC/USDT                                            | ETH/USDT                                          | 일치 |
| --------------------- | --------------------------------------------------- | ------------------------------------------------- | ---- |
| 수집 6종 파일 수      | 6                                                   | 6                                                 | ✓    |
| 분석 산출물 5종       | ✓                                                   | ✓                                                 | ✓    |
| 보고서 페이지 수      | 5                                                   | 5                                                 | ✓    |
| 차트 수               | 6                                                   | 6                                                 | ✓    |
| 봇 스펙 (PAPER)       | N                                                   | N                                                 | ✓    |
| 디자인 가드 위반      | 0                                                   | 0                                                 | ✓    |
| **배포 URL**          | https://quant-arbitrage-btc-xxxx.vercel.app         | https://quant-arbitrage-eth-xxxx.vercel.app       | -    |

## 결론
자산만 갈아끼워 동일 구조 인터랙티브 보고서 + 봇 스펙 생성 가능 = 재현성 검증 OK.
두 URL 을 슬랙·이메일로 임원진에게 공유 가능. 동일 루틴은 타 자산군으로 확장 가능.
```

---

# 사용자 승인 게이트 (절대 제약)

각 child issue 가 done 으로 넘어가기 전에 **본 부트스트랩 이슈 (parent) 에 다음 형식으로 코멘트를 작성**한 다음, **사람 사용자의 명시적 코멘트 응답 ("승인" 또는 "Approve")** 을 받은 후에만 다음 child 단계를 위임한다.

## 보고 형식 (각 단계 종료 시 parent 코멘트)

```
### 단계 N 완료 보고 ({담당자명})

- 산출물: <파일/링크 리스트>
- 핵심 결과: <2~3줄 요약 (이론적 순엣지·주요 리스크 포함)>
- 검토 포인트: <사용자가 확인해야 할 항목>
- 다음 단계 예고: <위임할 child 의 담당자와 임무>

@board 위 결과 검토 후 "승인" 또는 "반려: <이유>" 코멘트 부탁드립니다.
```

사용자가 "**반려: <이유>**" 로 응답하면 **수정 child issue 를 새로 만들어** 그 단계를 다시 진행한다 (원본 child 는 in_review 로 두고 수정본 done 후 묶어서 다시 보고).

---

# 사용 도구 (모든 child 공통)

- **거래소 공개 REST API** (읽기 전용, curl / python requests) — 가격·펀딩·베이시스·호가뎁스
- **brightdata CLI** (bash 셸로 직접 호출) — 거래소 공지·규제 뉴스·차단 우회 (~/.brightdata/ OAuth 영속)
  - 가이드 스킬: brightdata-cli, scrape, search, bright-data-best-practices (시장 데이터 리서처에만 켜져 있음)
- **paperclip 공식 스킬** — paperclip, paperclip-converting-plans-to-tasks 등
- **회사 도메인 스킬** — arbitrage-glossary, arbitrage-opportunity-matrix, market-data-evidence-citation, nextjs-tremor-report

# 절대 제약 (회사 전역)

- **새 에이전트 채용 금지**. 3명 직원 + CEO 의 4인 구성 고정. paperclip-create-agent 스킬 호출 금지.
- **사용자 승인 게이트 우회 금지**. 각 child done 전 반드시 사용자 코멘트 응답 확인.
- **MCP 도구 호출 금지**. 이 회사는 거래소 REST + brightdata CLI 트랙으로만 운영.
- **미래 수익 보장·"무위험" 단정·투자 권유 금지.** 모든 기회는 비용·리스크 가정 명시한 이론적 기회.
- **실거래 자금 집행·주문 라우팅·출금 권한 키 사용 금지.** 봇은 스펙·페이퍼트레이딩 한정. 실집행은 보드 별도 승인 필요.
- 추측·평가성 어휘 금지. API 키·시크릿 평문 노출 금지 (첫 8자 + ***).
- 결과는 반드시 paperclip API 코멘트로 POST.
