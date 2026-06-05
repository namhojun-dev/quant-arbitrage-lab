# USDT–원화 괴리율(김치 프리미엄) 차익거래 — 수학적 모델 & 실전 체결구조 리서치

> 작성 기준일: 2026-06-05 · 산출물 성격: **이론적 기회**에 대한 문헌·모델 조사
> ⚠️ 본 문서의 어떤 항목도 미래 수익을 보장하지 않는다. 모든 수치는 출처 기준 **관측치 또는 추정치**이며, 비용 차감 전후를 `gross`/`net`으로 구분한다. 실거래 자금 집행은 별도 승인 사안이다. 일부 절차(은폐 송금 등)는 한국에서 **형사 처벌 대상**이다(§4 참조).
>
> 방법론 주: 5개 앵글로 병렬 웹 리서치 후 교차검증. 학술 호스트(SSRN/ScienceDirect/arXiv/BIS) 다수가 직접 fetch 차단(HTTP 403)되어, 인용 수치는 검색 스니펫이 인용한 1차 출처 기준이다. 게재 전 PDF 원문 대조를 권장하는 항목은 신뢰도 `중`으로 표기했다.

---

## 0. 한 줄 결론

USDT/원화 괴리(=김치 프리미엄)와 원달러 외환 괴리는 **실재하고 반복되며 수학적으로 잘 모델링되는 평균회귀 현상**이지만, 그 괴리가 *지속되는 이유 자체가 자본통제·체결지연·법적 리스크라는 차익장벽*이다. 즉 모델은 명확해도 **순엣지(net edge)를 안정적으로 포획하는 합법·확장가능 경로는 구조적으로 막혀 있다.** 상대적으로 현실성이 높은 것은 (a) 거래소 내부에서 완결되는 **펀딩비/베이시스 델타중립 캐리**(국경·외환 이전 불필요)이며, 국경을 넘는 (b) **김치 프리미엄 송금 차익**과 (c) **은행 외환 vs USDT 합성 환차익**은 외국환거래법 한도·트래블룰·출금지연·법적 불확실성에 강하게 제약된다.

---

## 1. 문제 정의 — 두 종류의 "괴리"

요청한 두 아이디어는 사실상 **같은 차익 루프의 두 단면**이다.

| 괴리 | 정의 | 평균회귀 대상 |
|---|---|---|
| **김치 프리미엄** | 국내 거래소(Upbit/Bithumb) 가격 ÷ 해외 거래소 가격 − 1 | BTC·USDT의 원화 가격 괴리 |
| **외환(CIP) 괴리** | USDT 내재 USD/KRW(=USDT/KRW 호가) vs 은행 원달러(매매기준율) | 합성 달러 조달비용(cross-currency basis) |

핵심 실증(고빈도 한국 데이터, Kang et al. 2025): **BTC 김프와 USDT 김프의 상관 ρ = 0.9992**, 둘 다 평균 ≈ **1.31%**, 공적분 계수 −0.992(1:1 패리티와 통계적으로 구분 불가). 즉 **USDT가 국경 간 numeraire(기준 화폐)** 로 작동해 두 괴리는 함께 움직인다. → 동일한 수학 프레임(평균회귀 스프레드)으로 둘 다 다룰 수 있다. [신뢰도 高]
출처: *Stablecoin and cross-border crypto market integration*, Economics Letters 257 (2025) — https://www.sciencedirect.com/science/article/abs/pii/S0165176525005415

---

## 2. 학술 수학 모델 (괴리율 모델링의 코어)

### 2.1 Ornstein–Uhlenbeck(OU) 평균회귀 프로세스 — 스프레드의 기본 모형

스프레드(괴리율) $X_t$ 를 OU 프로세스로 모델링:

$$dX_t = \theta(\mu - X_t)\,dt + \sigma\,dW_t,\quad \theta>0$$

- $\theta$ = 평균회귀 속도, $\mu$ = 장기 평균, $\sigma$ = 변동성, $W_t$ = 브라운운동
- 조건부 평균/분산: $\mathbb{E}[X_t\mid X_0] = \mu + (X_0-\mu)e^{-\theta t}$, $\mathrm{Var}[X_t\mid X_0]=\frac{\sigma^2}{2\theta}(1-e^{-2\theta t})$
- 정상분포: $\mathcal{N}\!\left(\mu,\ \sigma^2/2\theta\right)$
- **반감기(half-life)**: $e^{-\theta t}=1/2 \Rightarrow\ t_{1/2}=\dfrac{\ln 2}{\theta}$ — 괴리가 절반 회귀하는 기대시간. [신뢰도 高]

> 김프 실증 대입: Kang et al.(2025)의 반감기 ≈ **24분**(구간당 ECM 보정 12.6–12.8%) → $\theta \approx \ln2/24\text{min}$. 회귀가 매우 빠르다 = 진입·청산 창이 좁다.

### 2.2 파라미터 추정 — 이산 데이터 ↔ AR(1)

OU를 간격 $\Delta t$로 샘플링하면 **정확히 AR(1)**:

$$X_{t+\Delta t} = \mu(1-e^{-\theta\Delta t}) + e^{-\theta\Delta t}X_t + \eta_t,\quad \eta_t\sim\mathcal N\!\Big(0,\tfrac{\sigma^2(1-e^{-2\theta\Delta t})}{2\theta}\Big)$$

OLS/MLE로 $X_{t+\Delta t}=a+\phi X_t+\eta$ 적합 후 역산:

$$\theta=-\frac{\ln\phi}{\Delta t},\quad \mu=\frac{a}{1-\phi},\quad \sigma^2=\mathrm{Var}(\eta)\frac{-2\ln\phi}{\Delta t(1-\phi^2)},\quad t_{1/2}=-\frac{\ln2\,\Delta t}{\ln\phi}$$

실무 단축: $\Delta S_t=\lambda S_{t-1}+c+u_t$ 회귀로 $t_{1/2}\approx-\ln2/\lambda$ (소 $\Delta t$ 근사). [신뢰도 高]

### 2.3 Bertram(2010) — 거래비용 하 최적 진입/청산 임계값

> W. Bertram, *Analytic Solutions for Optimal Statistical Arbitrage Trading*, Physica A 389 (2010) — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1505073

- 진입 하단 $a$, 청산 상단 $m$($a<m$). 거래비용 $c$ 차감 후 1회 손익: $r(a,m,c)=m-a-c$.
- **목적함수 = 단위시간당 기대수익** $\displaystyle \mu(a,m,c)=\frac{m-a-c}{\mathbb{E}[T]}$, $\mathbb{E}[T]$ = 전체 트레이드 사이클 기대 길이(첫통과시간, imaginary error function $\mathrm{Erfi}$ 급수로 표현).
- **결과**: 최적 임계값은 평균에 대해 **대칭**($\mu$=0 정규화 시 $a^\*=-m^\*$). $m^\*$ 는 $\partial\mu/\partial m=0$ 의 초월방정식 해이며, **거래비용 $c$가 클수록 최적 밴드가 넓어진다.**
- Sharpe 최대화는 별도(여전히 대칭) 최적 밴드를 준다.
- 독립 재기술: Kuo et al., arXiv:2003.10502; 응용(개방형): PLOS One 10.1371/journal.pone.0244541. [구조 高, 정확 급수형 中]

### 2.4 Leung & Li — 최적 이중 정지(optimal double stopping)

> T. Leung & X. Li, *Optimal Mean Reversion Trading with Transaction Costs and Stop-Loss Exit*, IJTAF 18(3) 2015 — arXiv:1411.5062

진입시점 $\nu$, 청산시점 $\tau$ 를 선택해 거래비용 $c$·할인율 $r$ 하에서:

$$V(x)=\sup_\tau \mathbb{E}[e^{-r\tau}(X_\tau-c)\mid X_0=x],\qquad J(x)=\sup_\nu \mathbb{E}[e^{-r\nu}(V(X_\nu)-X_\nu-c)\mid X_0=x]$$

- OU 생성자 $\mathcal L=\frac{\sigma^2}{2}\partial_{xx}+\theta(\bar\theta-x)\partial_x$ 의 증가/감소 기본해 $F,G$ 로 가치함수를 구성.
- **최적 청산(익절) 임계 $b^\*$** 는 smooth-pasting 조건 $F(b^\*)=(b^\*-c)F'(b^\*)$ 의 유일해; $V(x)=(b^\*-c)F(x)/F(b^\*)$ ($x<b^\*$).
- **정성적 핵심**: *진입은 구간(스톱로스 $d^\*$ 위의 유한 구간)에서, 청산은 단일 임계 $b^\*$ 에서*. 거래비용↑ ⇒ 진입–청산 간격↑. [정성 高, 상수 中]
- HJB 변분부등식: $\min\{rV-\mathcal LV,\ V-(x-c)\}=0$.

### 2.5 공적분 기반 페어 트레이딩 (괴리 스프레드 구성)

- **Engle–Granger 2단계**: ① $P^A_t=\alpha+\beta P^B_t+\varepsilon_t$ (헤지비율 $\beta$, 스프레드 $\varepsilon_t$) → ② $\varepsilon_t$ 에 ADF 단위근 검정. 기각 시 공적분 → 스프레드 평균회귀.
- **Johansen**(≥2 자산): VECM $\Delta Y_t=\Pi Y_{t-1}+\sum\Gamma_i\Delta Y_{t-i}+\varepsilon_t$, $\mathrm{rank}(\Pi)$=공적분 벡터 수. $\lambda_{\text{trace}}(r)=-T\sum_{i=r+1}^n\ln(1-\hat\lambda_i)$.
- **z-score 규칙**: $z_t=(S_t-\mu_S)/\sigma_S$ — $z\ge+z_{\text{entry}}$ 스프레드 매도, $z\le-z_{\text{entry}}$ 매수, $z=0$ 청산($z_{\text{entry}}$ 통상 2). 임계 낮추면 거래수↑·총수익↑이나 변동성·드로다운↑. [신뢰도 高]

### 2.6 김치 프리미엄 전용 실증 모델

- **임계(regime) 모델**: *Nonlinear dynamics of Kimchi premium* (Economic Modelling 2024) — 프리미엄은 **밴드 밖에서만 평균회귀, 밴드 안에서는 임의보행**(차익이 큰 괴리에서만 "켜짐"), BTC 장기 정상상태 ≈ **1.24%**, 임계값은 거래수수료와 양(+)의 상관 → "limits to arbitrage"의 수식화. [신뢰도 中高]
  https://www.sciencedirect.com/science/article/pii/S0264999324000828
- 도구 모음: 공적분/VECM, 임계 공적분, Markov 국면전환, GSADF 폭발버블 검정.

> **모델링 시사점**: 괴리율 자체는 OU·공적분으로 깔끔히 잡히고 최적 임계값(Bertram/Leung-Li)까지 닫힌형으로 존재한다. *수학은 친화적이다.* 문제는 §4의 마찰이 $E[T]$·비용 $c$·체결지연을 통해 이 모델의 순엣지를 잠식한다는 점이다.

---

## 3. 실전 체결구조 — 두 경로

### 3.1 경로 A — 펀딩비/베이시스 델타중립 캐리 (거래소 내부 완결, 국경 불필요)

가장 현실성 높은 경로. **현물 매수 + 무기한선물 매도** = 델타중립, 펀딩 수취.

**펀딩비 메커니즘 (Binance USDT-M)** [신뢰도 高]
$$\text{Funding Rate}=\text{Premium Index}+\mathrm{clamp}(\text{Interest Rate}-\text{Premium Index},\ -0.05\%,\ +0.05\%)$$
- 정산 8h마다(00:00·08:00·16:00 UTC, 3회/일). 양(+)이면 롱→숏 지불(거래소 수수료 아님, P2P 이전).
- 펀딩 지급액 = 명목 포지션가치 × 펀딩비.
- 기본 이자율 0.01%/8h → **연율 환산**: 단리 $0.0001\times3\times365=10.95\%$, 복리 $(1.0001)^{1095}-1\approx11.57\%$. 상승장 스파이크 0.1%/8h ≈ 연 ~109%(gross). 2026년 초 BTC 펀딩은 소폭 음(−)으로 관측.
출처: Binance Funding FAQ; arXiv:2506.08573; 산술은 결정론적.

**베이시스(현물선물) 연율화**: $\dfrac{\text{Futures}-\text{Spot}}{\text{Spot}}\times\dfrac{365}{\text{만기일수}}$. 1% 베이시스/30일 ≈ 연 12.2%. [신뢰도 高]

**학술 가격결정 (CIP 유사체)**
- *Crypto Carry* (Schmeling, Schrimpf, Todorov; BIS WP 1087 / Management Science 2024): 캐리(현물 롱·선물 숏 수익)가 **연 40% 초과**, 선물-현물 스프레드 **최대 연 60%**, 평균 **연 10%+** 관측(타 자산군 압도). 동인 = 레버리지 추종 리테일의 변동성 큰 편의수익률 + 희소한 차익자본. **높은 캐리는 향후 급락을 예측** = 무위험이 아니다. https://www.bis.org/publ/work1087.pdf [신뢰도 高]
- *Perpetual Futures Pricing* (Ackerer, Hugonnier, Jermann; NBER w32936 / Math Finance 2025): 무차익 무기한 가격 = 랜덤시점 현물의 위험중립 기대; basis≡0을 보장하는 펀딩 스펙의 이자항이 **두 통화 금리의 함수 = CIP와 직접 유비.** https://arxiv.org/abs/2310.11771 [신뢰도 高]
- *Fundamentals of Perpetual Futures* (arXiv:2212.06888): 거래비용 하 무차익 가격 **밴드**; 크립토 괴리는 전통 통화시장보다 크고, 통화 간 동조, 시간에 따라 감소. [신뢰도 高]

**순엣지 분해 & 리스크**
$$\text{net} \approx \underbrace{\text{수취 펀딩}}_{\text{gross}} - \text{조달/차입비} - \text{수수료} - \text{슬리피지}$$
- 정상장 ~8–20% APY 류 인용 多이나 경쟁이 펀딩을 0으로 압축. [신뢰도 中]
- 리스크: ① 펀딩 음전환(지불 전환) ② **숏 레그 청산**(주 손실원) ③ 베이시스 급확대 마크투마켓 손실 ④ 거래소/카운터파티 ⑤ 수수료·슬리피지.
- Binance 수수료(VIP0): 현물 0.10%/0.10%, USDT-M 선물 메이커 0.0200%/테이커 0.0500%. 진입·청산 왕복은 현물+선물 양쪽을 건드려 수 bps 선소진. [신뢰도 高, rate card는 변동]
- 청산가(USDT-M): 유지증거금 $=\text{Notional}\times\text{MMR(tier)}-\text{Maint.Amt(tier)}$; 마진잔고가 유지증거금 미만이면 청산. 숏은 마크 상승 시 청산가 접근, 레버리지↑로 버퍼 축소.

### 3.2 경로 B — 은행 원달러 외환 vs USDT 내재환율 (합성 환차익)

**두 개의 괴리가 겹쳐 있다:**

1. **전통금융 CIP/cross-currency basis 괴리**
   - CIP: $F/S=(1+i_{\text{dom}})/(1+i_{\text{for}})$. 베이시스 $x$ = 직접 달러금리 − (현지통화 차입 후 FX스왑한) 합성 달러금리. 비달러 통화는 통상 음(−).
   - Du–Tepper–Verdelhan(2018, JF): 2008년 이후 CIP 괴리는 신용·거래비용으로 설명 안 되는 **지속적 차익 wedge**; 은행 레버리지비율/대차대조표 비용이 원인. https://www.nber.org/papers/w23170 [신뢰도 高]
   - **원화 베이시스**: 구조적 음(−), 통상 ~45bps(달러조달 프리미엄). 스트레스 시 급확대 — Baba–Shim(BIS WP344): 2007.09 FX스왑 내재 달러금리 vs USD Libor 스프레드 40bps+, Lehman 후 폭발. https://www.bis.org/publ/work344.pdf [존재·부호 高, 정확 45bps 中(단일 비학술 출처)]

2. **크립토(USDT) 괴리 = 김치 프리미엄 그 자체** (§1, ~1.31% 최근 평균)
   - IMF WP2026/056 & BIS WP1340 (Aldasoro–Beltran–Grinberg): 스테이블코인 **순유입 +1% → FX 패리티 괴리 +40bps**, 현지통화 절하. 자본통제국일수록 효과 큼 = "USDT가 내재 환율을 담는다"를 인과 입증. https://www.bis.org/publ/work1340.pdf [신뢰도 高]
   - USDT는 자본통제국에서 병행시장(parallel-market) 달러를 추적(예: 베네수엘라·터키). [메커니즘 高, 국가별 수치 中]

**"공식 레그"의 실제 비용 (한국 은행 외환)** [신뢰도 高]
- 전신환(TT) 스프레드: 매매기준율 대비 편도 ~1%(왕복 ~2%), 현찰은 편도 ~1.75%.
- 환율우대 30–70% 적용 시 실효 편도 ~0.3–0.7% + 고정 전신료 ~5,000–8,000원.
- → **합성 환차익은 이 0.3–1.0% 편도 은행 스프레드 + USDT 디페그 꼬리리스크를 먼저 넘겨야** 순엣지가 생긴다.

**USDT 디페그(꼬리리스크) 모델·실측**
- *Stablecoin price dynamics* (JIMF 152, 2025): Krugman 타깃존 모형 — USDT는 $1 주변 좁은 밴드, 회귀강도 ∝ 시장유동성·BTC 변동성. [신뢰도 高]
- Lyons & Viswanath-Natraj (NBER w27136): 1차시장(AP mint/redeem) 차익이 페그 유지; 대형 괴리는 스트레스기에 집중(=기회가 큰 때가 체결이 가장 위험). [신뢰도 高]
- 실측 디페그: −10%→$0.90(2018.10), −2.3%→$0.977(2023.06), −3%(2022.11 FTX). 합성 FX/캐리의 USDT 레그 꼬리손실 경계.

---

## 4. 한국 규제·비용 스택 — 순엣지를 결정하는 실제 마찰

> 국경 경로(A 외)·외환 레그의 **수익성·합법성을 좌우하는 핵심 섹션.** 규칙은 2023(FX 한도)·2025–26(트래블룰)에 크게 바뀌어 날짜 민감.

### 4.1 외국환거래법 — 송금 한도(FX 레그의 상한)
- 거주자 무증빙 연간 해외송금 한도: **5만 USD → 10만 USD**(2023~). 비거주자(외국인 등)는 **5만 USD** 유지. [高 / 비거주자 中]
- 건당 ≤5,000 USD는 거래외국환은행 미지정·연한도 미산입(지정요건은 2026.1 폐지·통합 예정).
- 1만 USD 초과 국세청 통보, 은행은 2만 USD 초과 FX 매입 세정 보고 → **대형·구조화 흐름은 당국에 가시화.**
- 출처: KED Global(한도 상향), Woori Bank, Korea Times, easylaw.go.kr, PwC. [신뢰도 中–高]
- **함의**: 개인 1인 FX 레그는 연 ~5만–10만 USD에 구조적 상한. 규모를 내려면 다수 명의("환치기") 또는 무역대금 위장 — **둘 다 불법.**

### 4.2 트래블룰
- 2022.03.25 시행, VASP는 **≥100만원(~700–830 USD)** 이전 시 송수신자 신원 공유. 2026년 초 FSC가 **임계 0원(전건)** 으로 확대 → "100만원 미만 쪼개기" 루프 차단. [시행 高 / 2026 0원 中–高, 날짜민감]
- 출처: 21 Analytics, Shyft, Blockpass(2026.02), Coin360.
- **함의**: 해외→Upbit/Bithumb USDT 이전은 익명 불가·완전 추적.

### 4.3 실명계좌·외국인 접근
- 거래소는 제휴은행 **실명확인 입출금 계정** 필수(Upbit↔K-Bank). 계좌명=거래소 계정명 일치.
- **외국인은 사실상 원화 유동성에서 배제**(K-Bank는 통상 내국인; 외국인은 영주권/장기비자+외국인등록증 필요, 대부분 비거주 외국인은 실명계좌 불가). [신뢰도 高]
- **함의**: 김프 트레이드의 고가 KRW 레그는 *거주 한국인 신원 + 실명계좌* 필요 → 역외 퀀트펀드는 직접 접근 불가. **이것이 프리미엄이 사라지지 않는 이유.**

### 4.4 출금지연·AML 홀드 (트레이드를 죽이는 지연)
- Upbit: 신규 원화 입금액 한도 내 **암호화폐 출금 24h 지연**. Bithumb·Coinone: 최초 입출금 **72h 홀드**. 이상거래 시 거래소 전체 입출금 중단(예: 2025.11 Upbit Solana 토큰 동결). [신뢰도 高]
- **함의**: 프리미엄이 최대인 변동 구간에 24–72h 홀드·중단이 왕복을 막아, 결제 시점엔 프리미엄이 역전·소멸 가능. **지연 리스크가 사실상 최대 실무 킬러.**

### 4.5 합법성·집행 (실재하고 다툼 중)
- 2022.07 FSS: **~34억 USD(4.1조원)** 크립토 연계 "이상" FX 조사(우리 1.6조·신한 2.5조). 무역회사 계좌 경유 송금이 다수.
- 2022.08 관세청: **~2조7천억원(~20억 USD)** 불법 가상자산 연계 FX로 16명 검거(무역 위장→해외 OTC 매수→하드월렛 반입→국내 매도). **무등록 외국환업무/환치기** 적용. 2018–22 누적 10.3조원 적발.
- **법적 불확실성(중요)**: 2024.02 서울중앙지법 32억 USD 김프 사건 **16명 중 14명 무죄**(크립토 차익이 등록 요구 정의에 명확히 부합 안 함, 검찰 항소) — 그러나 별건은 **유죄·실형**(2025.1 등). 즉 **무역 위장 송금은 명백 불법, "순수" 차익은 법적으로 다툼 중·자산몰수 꼬리리스크.** [신뢰도 中–高]
- 출처: Bloomberg, Korea Times, CoinDesk, BeInCrypto, Cryptonews.

### 4.6 라운드트립 비용 스택 (순엣지가 넘어야 할 bps)

| 레그 | 비용(bps) |
|---|---|
| 해외 거래소 테이커(Binance ~0.075–0.10%) | ~7–10 |
| 크립토 네트워크/전송(USDT TRON/ETH) | ~1–5 |
| 국내 거래소 테이커(Upbit KRW 0.05% / Bithumb ~0.15%) | ~5–15 |
| 은행 KRW→USD TT 스프레드 + 송금료 | **~50–150** |
| 두 시장 레그 슬리피지(변동 구간) | ~10–50+ |
| **왕복 합계(지표)** | **~75–230 bps (≈0.75–2.3%)** |

- 지배 항목 = **은행 FX 스프레드(편도 ~50–150bps)**, 다음이 슬리피지. → **국경 경로의 net 손익분기 ≈ 1–2%+** (gross 프리미엄 기준), 그 위에 24–72h 지연·법적 꼬리리스크. 관측 김프(평소 2–5%, 2017/2021 스파이크 두 자릿수)는 *일시적으로만* 이를 초과하며, 정확히 그때 출금홀드·5만–10만 USD 한도가 규모 포획을 막는다. [신뢰도 中, 스프레드·슬리피지 불확실]

---

## 5. 수익성 종합 판단 (이론적 기회 관점)

| 경로 | 모델 명료성 | gross 엣지(관측) | 주요 마찰 | 현실 순엣지 평가 |
|---|---|---|---|---|
| **A. 펀딩/베이시스 캐리** (`funding_rate`/`cash_and_carry_basis`) | 高 (펀딩식·베이시스·CIP유비) | 정상 ~연 10%대, 스파이크 더 큼 | 펀딩 음전환, 숏 청산, 거래소 리스크, 경쟁 압축 | **상대적 최선.** 국경·외환 불필요, 단일 거래소 델타중립. net은 펀딩 변동·청산관리에 좌우 |
| **B-1. 김치 프리미엄 송금 차익** (`cross_exchange`) | 高 (OU·임계·VECM, 24분 반감기) | 평소 1.3–5%, 스파이크 두 자릿수 | 5만–10만 USD 한도, 트래블룰, 실명계좌(외국인 배제), 24–72h 홀드, **형사 리스크** | **합법·확장 경로 사실상 막힘.** 역사적 엣지는 *해외→한국 유입* 외국자본이 포획, 국내 retail 추출 불가 |
| **B-2. 은행 외환 vs USDT 합성 환차익** | 高 (CIP·타깃존) | KRW basis ~45bps + 김프 ~1.3% | TT 스프레드 0.3–1.0% 편도, USDT 디페그, B-1과 동일 자본통제 | net 마진 얇고 동일 규제벽. 디페그 꼬리리스크 |

**왜 괴리가 사라지지 않나 (모델이 답한다)**: 임계 모델(§2.6)이 보이듯 프리미엄은 *마찰이 정한 밴드 밖에서만* 차익이 켜진다. Choi–Lehar–Stauffer: 자본통제가 **비대칭**(한국으로 들어오긴 쉽고 나가긴 어려움)이라 차익이 단방향으로만 작동 → 평균 프리미엄 양(+) 유지(2016–18 평균 **4.73%**). 프리미엄은 거래비용·블록 확인시간·BTC 변동성과 양의 상관. [신뢰도 高] https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3189051

---

## 6. 모델 → 전략 의사결정 규칙 (페이퍼 설계용, 집행 아님)

1. **스프레드 정의**: 경로별 $X_t$ = (국내가/해외가−1) 또는 (USDT/KRW − 은행 USD/KRW)/은행율, 또는 (펀딩 누적 − 베이시스).
2. **공적분/정상성 검정**: Engle–Granger + ADF, 또는 Johansen. 비정상이면 거래 안 함.
3. **OU 적합**: AR(1) 회귀로 $\theta,\mu,\sigma$, 반감기 $t_{1/2}=\ln2/\theta$. $t_{1/2}$ 가 체결지연(24–72h, 온체인 전송)보다 짧으면 *국경 경로는 회귀가 너무 빨라 포획 불가* 신호.
4. **최적 임계**: 거래비용 $c$=§4.6 스택 대입 → Bertram $m^\*$(대칭) 또는 Leung–Li $b^\*$($F(b^\*)=(b^\*-c)F'(b^\*)$). $c$ 클수록 밴드 넓힘.
5. **z-score 트리거**: $z_{\text{entry}}$ 를 임계에서 역산, $z=0$ 청산, 스톱로스 $d^\*$.
6. **가드레일**: 펀딩 음전환·디페그·출금중단·한도소진·법적 이벤트 시 강제 중립. **모든 산출은 net(비용 차감 후) 라벨.**

---

## 7. 리스크 & 면책

- 본 문서는 **이론적 기회**의 문헌·모델 정리이며, 매수/매도 권유나 수익 보장이 아니다.
- 국경 경로는 외국환거래법·자금세탁방지법 적용을 받으며, 무역 위장·다수 명의 송금은 **형사 처벌 대상**(§4.5). 순수 차익의 법적 지위도 항소심 계류로 **미확정**이다.
- 모든 gross 수치는 비용 차감 전이며 net은 §4.6 스택·지연·꼬리리스크 차감 후라야 의미 있다.
- 학술 호스트 fetch 차단으로 일부 점추정치(54.48%, 1.24%, 24분 반감기, 45bps, $2B 등)는 **PDF 원문 대조 권장**.

---

## 8. 핵심 참고문헌

**김치 프리미엄 / 국경 차익**
- Makarov & Schoar (2020), *Trading and Arbitrage in Cryptocurrency Markets*, JFE 135(2) — https://eprints.lse.ac.uk/100409/1/Cryptocurrency_Markets_JFE_final_v4.pdf (피크 일평균 ~40%, 미포획 차익 ~$2B, 자본통제 메커니즘)
- Choi, Lehar & Stauffer, *Bitcoin Microstructure and the Kimchi Premium*, SSRN 3189051 (평균 4.73%, 비대칭 통제, 피크 54.48%)
- Lee & Oh (2022), *The Kimchi Premium and Bitcoin-Cashing Outlets*, FRL — SSRN 4145872 (자본도피 채널)
- Eom (2021), *Kimchi premium and speculative trading*, FRL — 및 반증 *Is the Kimchi premium a speculative bubble?* FRL 2023
- Kang, Kang, Kim & Sul (2025), *Stablecoin and cross-border crypto market integration*, Economics Letters 257 — SSRN 5460244 (ρ=0.9992, 24분 반감기, USDT numeraire)
- *Nonlinear dynamics of Kimchi premium*, Economic Modelling 2024 (임계 모델, 정상상태 1.24%)
- BIS WP 1265, *DeFiying gravity?* (자본통제의 對크립토 약효)

**평균회귀 / 최적 임계값**
- Bertram (2010), *Analytic Solutions for Optimal Statistical Arbitrage Trading*, Physica A 389 — SSRN 1505073; 재기술 Kuo et al. arXiv:2003.10502; 응용 PLOS One 10.1371/journal.pone.0244541
- Leung & Li (2015), *Optimal Mean Reversion Trading*, IJTAF 18(3) — arXiv:1411.5062
- OU/공적분 표준: Engle–Granger, Johansen, AR(1)↔OU 정확 이산화

**펀딩/베이시스 / 무기한선물**
- Schmeling, Schrimpf & Todorov, *Crypto Carry*, BIS WP 1087 / Management Science 2024 — https://www.bis.org/publ/work1087.pdf (캐리 연 40%+, 스프레드 60%, 급락 예측)
- Ackerer, Hugonnier & Jermann, *Perpetual Futures Pricing*, NBER w32936 / Math Finance 2025 — arXiv:2310.11771 (CIP 유비)
- *Fundamentals of Perpetual Futures*, arXiv:2212.06888; *Designing funding rates*, arXiv:2506.08573
- Binance Funding/Liquidation FAQ (펀딩식·청산가, rate card 날짜민감)

**외환 / CIP / 스테이블코인**
- Du, Tepper & Verdelhan (2018), *Deviations from Covered Interest Rate Parity*, JF 73(3) — NBER w23170
- Baba & Shim, *Dislocations in the won-dollar swap markets*, BIS WP 344
- Aldasoro, Beltran & Grinberg, *Stablecoin inflows and spillovers to FX markets*, IMF WP2026/056 / BIS WP 1340
- Lyons & Viswanath-Natraj, *What Keeps Stablecoins Stable?*, NBER w27136; *Stablecoin price dynamics*, JIMF 152 (2025)

**한국 규제·집행**
- 외국환거래법 한도(KED Global, Woori, Korea Times, easylaw.go.kr); 트래블룰(21 Analytics, Blockpass 2026.02); 실명계좌(Korea Times, Ledger); 출금지연(Finance Magnates, Paybis, CoinDesk); 집행(Bloomberg, CoinDesk, BeInCrypto, Cryptonews)
