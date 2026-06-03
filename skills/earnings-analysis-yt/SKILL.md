---
name: earnings-analysis-yt
description: >-
  Turn a company's quarterly earnings (or any equity event) into a
  content-ready research brief for an economics/investing YouTube channel,
  using FREE data only (yfinance, pykrx, OpenDART, FRED). Produces the
  analytical substance + a narrative hook, NOT a finished script — the brief is
  designed to drop into the channel's existing Perplexity→script generation
  step. Triggers on "analyze [company] earnings", "earnings brief for [ticker]",
  "이번 분기 실적 분석", "어닝 브리프", "실적 영상 소재". Do NOT use for personal
  buy/sell recommendations — this drafts educational content for review.
metadata:
  source_pattern: anthropics/financial-services equity-research/earnings-analysis
  data_sources: [yfinance, pykrx, OpenDART, FRED]
  trust_level: scripts_executables
  primary_deliverable: markdown content brief
---

# earnings-analysis-yt

Convert an earnings event into a fact-checked, content-ready brief. The brief
carries the data and the *angle*; the channel's existing script-generation
system prompt handles final voice/style. Keep claims verifiable and dated —
public content, so accuracy and timeliness are non-negotiable.

**This skill drafts educational content. It is not investment advice and must
not output buy/sell/hold recommendations or price targets framed as advice.**

## Inputs
- A ticker or company name. US/global → use yfinance. Korean (6-digit code,
  e.g. `005930`) → use pykrx (+ OpenDART if `DART_API_KEY` is set).
- Optional: target quarter (default = latest reported).

---

## Phase 1 — Collect data (free sources only)
1. Run the helper: `python scripts/fetch_fundamentals.py <TICKER>`
   It returns JSON with valuation multiples, price action, and the last several
   quarters of income-statement lines.
2. For the qualitative side, gather from primary/free sources only:
   - The earnings press release / 10-Q / 8-K (US) or DART 공시 (KR).
   - Management guidance and the earnings-call summary.
   - Consensus expectation context (what the Street expected vs. actual).
3. Macro overlay (optional, for econ-channel framing): pull relevant FRED series
   (rates, CPI, sector indices) when the story is macro-driven.
4. Record the data `as_of` date. Flag any figure you could not verify.

## Phase 2 — Analysis framework
Work through, in order:
- **Beat/miss vs. expectations** — revenue, EPS, key segment metrics.
- **What actually drove it** — volume vs. price, mix, FX, one-offs.
- **Guidance delta** — raised / cut / reaffirmed, and why it matters.
- **Valuation context** — current multiples vs. the company's own history and
  1–2 closest peers (comps via the same helper script). State whether the print
  changes the multiple story.
- **Risk / watch-items** — the 2–3 things that could break the thesis.

## Phase 3 — Pick the narrative angle (YouTube-specific)
A quarter is data; a video needs ONE through-line. Choose the strongest:
- "Numbers good, story changed" (or vice-versa)
- A macro/sector tie-in the audience already cares about
- A contrarian read vs. the obvious headline
- An engineering/systems analogy that makes the mechanism click
Write the hook in one sentence and a 3-beat outline (setup → tension → payoff).

## Phase 4 — Produce the content brief (primary deliverable)
Output a single Markdown file: `[TICKER]_Q[Q]_[YEAR]_brief.md` containing:
1. **Hook** (1 sentence) + **3-beat outline**
2. **Key numbers table** (actual vs. expected vs. prior, with units)
3. **Driver analysis** (3–5 bullets, plain-language causes)
4. **Valuation snapshot** (multiples + peer line)
5. **Risks / counter-narrative** (2–3 points)
6. **Sources** (every number traced to a primary/free source + date)
This brief is the hand-off; it feeds the channel's script-generation step. Do
NOT write the final narrated script here.

## Phase 5 — QC before hand-off
- Every number has a source and a date; nothing is from memory.
- No figure older than the latest reported quarter is presented as current.
- No advice language; framing stays educational.
- Hook is supported by the data, not the other way around.
- KR/US units and currency are explicit (₩ vs $, 억/조 vs millions/billions).

---

## Data source notes
- **yfinance** — US/global price, multiples, quarterly statements. Free, no key.
- **pykrx** — KR price, market cap, PER/PBR/EPS/BPS/DIV. Free, no key.
- **OpenDART** — KR audited financial statements / 공시. Free API key required
  (`DART_API_KEY` env var); the helper degrades gracefully without it.
- **FRED** — macro series. Free API key (`FRED_API_KEY`) for the API, or use the
  public CSV endpoints.
All of these can rate-limit or change schemas — the helper wraps calls in
try/except and reports gaps rather than failing silently.
