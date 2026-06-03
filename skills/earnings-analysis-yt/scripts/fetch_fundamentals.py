#!/usr/bin/env python3
"""
fetch_fundamentals.py — free-data fundamentals collector for earnings-analysis-yt.

Usage:
    python scripts/fetch_fundamentals.py MSFT
    python scripts/fetch_fundamentals.py 005930          # Korean 6-digit code
    python scripts/fetch_fundamentals.py AAPL --peers MSFT,GOOGL

Routing:
    - 6-digit numeric ticker  -> Korean market via pykrx (+ OpenDART if DART_API_KEY set)
    - anything else           -> global market via yfinance

Deps:  pip install yfinance pykrx
       (OpenDART optional: pip install OpenDartReader ; set DART_API_KEY)
"""

import argparse
import datetime as dt
import json
import os
import re
import sys


def _warn(warnings, msg):
    warnings.append(msg)


def is_korean_ticker(ticker: str) -> bool:
    return bool(re.fullmatch(r"\d{6}", ticker.strip()))


def fetch_global(ticker: str, peers, warnings):
    import yfinance as yf

    out = {"market": "global", "ticker": ticker.upper(), "currency": None,
           "name": None, "valuation": {}, "price": {},
           "fundamentals_quarterly": [], "peers": {}}

    tk = yf.Ticker(ticker)

    info = {}
    try:
        info = tk.info or {}
    except Exception as e:
        _warn(warnings, f"yfinance .info failed for {ticker}: {e}")

    out["name"] = info.get("longName") or info.get("shortName")
    out["currency"] = info.get("currency")
    out["valuation"] = {
        "market_cap": info.get("marketCap"),
        "trailing_pe": info.get("trailingPE"),
        "forward_pe": info.get("forwardPE"),
        "price_to_book": info.get("priceToBook"),
        "ev_to_ebitda": info.get("enterpriseToEbitda"),
        "profit_margin": info.get("profitMargins"),
        "revenue_growth_yoy": info.get("revenueGrowth"),
    }

    try:
        hist = tk.history(period="1y")
        if not hist.empty:
            last = hist["Close"].iloc[-1]
            out["price"] = {
                "last_close": round(float(last), 4),
                "pct_52w": round(float((last / hist["Close"].iloc[0] - 1) * 100), 2),
                "as_of": str(hist.index[-1].date()),
            }
    except Exception as e:
        _warn(warnings, f"yfinance price history failed for {ticker}: {e}")

    try:
        q = tk.quarterly_income_stmt
        wanted = ["Total Revenue", "Operating Income", "Net Income",
                  "Basic EPS", "Diluted EPS"]
        cols = list(q.columns)[:5]
        for c in cols:
            row = {"period": str(getattr(c, "date", lambda: c)())}
            for w in wanted:
                if w in q.index:
                    val = q.loc[w, c]
                    row[w] = None if val != val else float(val)
            out["fundamentals_quarterly"].append(row)
    except Exception as e:
        _warn(warnings, f"yfinance quarterly statement failed for {ticker}: {e}")

    for p in peers:
        try:
            pinfo = yf.Ticker(p).info or {}
            out["peers"][p.upper()] = {
                "trailing_pe": pinfo.get("trailingPE"),
                "forward_pe": pinfo.get("forwardPE"),
                "price_to_book": pinfo.get("priceToBook"),
                "ev_to_ebitda": pinfo.get("enterpriseToEbitda"),
            }
        except Exception as e:
            _warn(warnings, f"yfinance peer {p} failed: {e}")

    return out


def fetch_korea(ticker: str, peers, warnings):
    from pykrx import stock

    out = {"market": "krx", "ticker": ticker, "currency": "KRW",
           "name": None, "valuation": {}, "price": {},
           "fundamentals_quarterly": [], "peers": {}}

    today = dt.date.today()
    start = (today - dt.timedelta(days=400)).strftime("%Y%m%d")
    end = today.strftime("%Y%m%d")

    try:
        out["name"] = stock.get_market_ticker_name(ticker)
    except Exception as e:
        _warn(warnings, f"pykrx name lookup failed for {ticker}: {e}")

    try:
        f = stock.get_market_fundamental(start, end, ticker)
        if not f.empty:
            last = f.iloc[-1]
            out["valuation"] = {
                "PER": float(last.get("PER")),
                "PBR": float(last.get("PBR")),
                "EPS": float(last.get("EPS")),
                "BPS": float(last.get("BPS")),
                "DIV": float(last.get("DIV")),
                "as_of": str(f.index[-1].date()),
            }
    except Exception as e:
        _warn(warnings, f"pykrx fundamentals failed for {ticker}: {e}")

    try:
        ohlcv = stock.get_market_ohlcv(start, end, ticker)
        if not ohlcv.empty:
            last = ohlcv["종가"].iloc[-1]
            out["price"] = {
                "last_close": int(last),
                "pct_52w": round(float((last / ohlcv["종가"].iloc[0] - 1) * 100), 2),
                "as_of": str(ohlcv.index[-1].date()),
            }
    except Exception as e:
        _warn(warnings, f"pykrx ohlcv failed for {ticker}: {e}")

    if os.getenv("DART_API_KEY"):
        try:
            import OpenDartReader
            dart = OpenDartReader(os.environ["DART_API_KEY"])
            fs = dart.finstate(ticker, today.year - 1)
            if fs is not None and len(fs):
                out["dart_finstate_available"] = True
        except Exception as e:
            _warn(warnings, f"OpenDART lookup failed for {ticker}: {e}")
    else:
        _warn(warnings, "DART_API_KEY not set — skipped audited statements.")

    for p in peers:
        try:
            f = stock.get_market_fundamental(start, end, p)
            if not f.empty:
                last = f.iloc[-1]
                out["peers"][p] = {"PER": float(last.get("PER")),
                                   "PBR": float(last.get("PBR"))}
        except Exception as e:
            _warn(warnings, f"pykrx peer {p} failed: {e}")

    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ticker")
    ap.add_argument("--peers", default="", help="comma-separated peer tickers")
    args = ap.parse_args()

    peers = [p.strip() for p in args.peers.split(",") if p.strip()]
    warnings = []

    try:
        if is_korean_ticker(args.ticker):
            data = fetch_korea(args.ticker, peers, warnings)
        else:
            data = fetch_global(args.ticker, peers, warnings)
    except ImportError as e:
        print(json.dumps({"error": f"missing dependency: {e}. "
                          "pip install yfinance pykrx"}, ensure_ascii=False))
        sys.exit(1)

    data["collected_at"] = dt.datetime.now().isoformat(timespec="seconds")
    data["warnings"] = warnings
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
