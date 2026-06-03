#!/usr/bin/env bash
# Quant Arbitrage Lab — 컨테이너 최초 셋업 스크립트
#
# 회사 import 직후 한 번만 실행. 보고서 빌드 단계의 Chromium 의존성 누락,
# brightdata/vercel CLI 미설치, 한글 폰트 누락 같은 함정을 처음에 한 번에 해소한다.
#
# 실행 방법:
#   docker exec -it -u root <paperclip-container> bash
#   curl -fsSL https://raw.githubusercontent.com/namhojun-dev/quant-arbitrage-lab/main/scripts/setup.sh | bash
#
# 또는 sudo 권한으로:
#   sudo bash scripts/setup.sh

set -euo pipefail

echo "════════════════════════════════════════════════════════════════"
echo " Quant Arbitrage Lab — 컨테이너 셋업"
echo "════════════════════════════════════════════════════════════════"
echo ""

# ─── 0. 권한 점검 ────────────────────────────────────────────────
if [[ $EUID -ne 0 ]]; then
  echo "⚠️  이 스크립트는 root 권한이 필요합니다 (apt-get + npm i -g)."
  echo "   docker exec -it -u root <paperclip-container> bash 로 진입한 후 다시 실행해 주세요."
  exit 1
fi

# ─── 1. APT — Chromium 네이티브 의존성 + 한글 폰트 + 기본 유틸 ────
echo "[1/4] APT 패키지 설치 — Chromium 의존성 + 한글 폰트 + curl/jq..."
apt-get update -qq
apt-get install -y --no-install-recommends \
  libglib2.0-0 libnss3 libnspr4 \
  libatk1.0-0 libatk-bridge2.0-0 libatspi2.0-0 \
  libgtk-3-0 libdbus-1-3 libdrm2 libgbm1 \
  libxkbcommon0 libxss1 libxshmfence1 \
  libcups2 libxrandr2 libxcomposite1 libxdamage1 libxfixes3 libxrender1 \
  libpango-1.0-0 libcairo2 libasound2 \
  fonts-noto-cjk fonts-noto-cjk-extra \
  ca-certificates curl jq

# ─── 2. PIP — 분석가용 데이터 스택 ───────────────────────────────
echo ""
echo "[2/4] Python 데이터 스택 — pandas + numpy + plotly + pyarrow + requests..."
pip install --break-system-packages -q pandas numpy plotly pyarrow requests || \
  pip install -q pandas numpy plotly pyarrow requests

# ─── 3. NPM 글로벌 — brightdata CLI + Vercel CLI ─────────────────
echo ""
echo "[3/4] NPM 글로벌 패키지 — brightdata CLI + Vercel CLI..."
npm i -g @brightdata/cli vercel
echo ""
echo "  • brightdata $(brightdata --version 2>/dev/null) 설치 완료 (거래소 공지·뉴스·차단 우회)"
echo "  • vercel $(vercel --version 2>/dev/null) 설치 완료 (Next.js 인터랙티브 보고서 배포용)"

# ─── 4. Chromium 의존성 자가 검증 + 폰트 캐시 ────────────────────
echo ""
echo "[4/4] Chromium 의존성 자가 검증 + 폰트 캐시..."
CHROMIUM=$(find /paperclip/.cache/ms-playwright/chromium-*/chrome-linux64/ -maxdepth 1 -name chrome 2>/dev/null | head -1 || true)
if [[ -n "$CHROMIUM" ]]; then
  MISSING=$(ldd "$CHROMIUM" 2>/dev/null | grep "not found" || true)
  if [[ -z "$MISSING" ]]; then
    echo "  ✅ Chromium 공유 라이브러리 모두 해소"
  else
    echo "  ⚠️  미해결 의존성:"; echo "$MISSING" | sed 's/^/    /'
  fi
else
  echo "  (chromium 캐시 없음 — 첫 실행 시 playwright 가 자동 다운로드)"
fi
fc-cache -fv >/dev/null 2>&1 || true
KOREAN_FONTS=$(fc-list :lang=ko 2>/dev/null | wc -l)
echo "  ✅ 한글 폰트 ${KOREAN_FONTS}개 인식됨 (Noto Sans/Serif CJK KR)"

# ─── 마무리 안내 ─────────────────────────────────────────────────
echo ""
echo "════════════════════════════════════════════════════════════════"
echo " ✅ 시스템 셋업 완료"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo " 다음 단계:"
echo "   1. node 사용자 셸로 돌아가 brightdata OAuth 인증:"
echo "        brightdata login --device      # 헤드리스 OAuth (브라우저 URL+코드)"
echo "        brightdata zones               # zone 생성 확인"
echo "   2. paperclipai company import https://github.com/namhojun-dev/quant-arbitrage-lab --ref main --yes"
echo "   3. Goal 트리 등록 (콘솔 또는 API)"
echo "   4. 콘솔 → Company → Settings → Secrets 에 VERCEL_API_TOKEN 등록"
echo "        (Vercel → Settings → Tokens 에서 발급. 보고서 Vercel 배포에 사용)"
echo "   5. CEO 부트스트랩 이슈 발행 (issue-templates/ceo-bootstrap.md)"
echo ""
echo " 참고: 거래소 데이터는 공개 REST API(읽기 전용)만 사용 — 거래소 API 키 불필요."
echo "       실거래 주문/출금 권한 키는 이 회사에서 사용하지 않음 (스펙·페이퍼트레이딩 한정)."
echo ""
