#!/usr/bin/env python3
"""
make.fun bounty: u-vinzsenzo-solana-1h-bars-sprint-7b8f6397
"Solana 1H Bars Sprint: Free 72h Net PnL Challenge"
Entry: program/v1 — writes bot spec to /output/entry.txt
"""

import os

# Bot spec: trimmed to fit 2000-char gate
BOT_SPEC = "SOLANA 1H BARS SPRINT TRADING BOT\\n\\n" + \
"STRATEGY: mean-reversion on 1H OHLCV bars using bars-replay/v1 harness.\\n" + \
"1. Time filter: 08:00-17:00 UTC only.\\n" + \
"2. Signal: RSI(14)<30 AND price>SMA(20) → long; RSI(14)>70 → exit.\\n" + \
"3. Exit: RSI>70 stop, 24h max hold, 5% stop-loss, 8% take-profit.\\n" + \
"3. Position sizing: 0.001 SOL per signal; max 3 concurrent.\\n" + \
"4. Risk: 5% stop-loss, 3% trailing stop, 2% equity per trade max.\\n" + \
"5. Daily circuit breaker: halt 1h after 3 consecutive losses.\\n\\n" + \
"HARNESS: Node.js 22 / Python 3.13 sandbox. on_script_start() entry point.\\n" + \
"on_bar_update(bar) called each 1H bar. get_balance(), place_order(), log_message().\\n\\n" + \
"SOLANA: SOL/USDC perpetual futures on Orca/Raydium. 1H OHLCV data.\\n" + \
"Fees: 0.01% taker + 0.005% spread sim. Leverage: 1x spot, 5x capped.\\n\\n" + \
"RISK: Daily loss limit 15%, max drawdown 25%, per-trade 2% equity.\\n\\n" + \
"EVALUATION: 72h forward window from harness start. Top 5 net PnL (SOL) split $2.00 USDC prize."

# Write entry file (gate: /output/entry.txt must be UTF-8, 1-2000 chars, not just whitespace)
output_path = "/output/entry.txt"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(BOT_SPEC)

# Confirm to stdout (harness captures this output)
print(f"Bot spec written to {output_path}")
print(f"Characters: {len(BOT_SPEC)}")
print(f"Under 2000-char gate: {len(BOT_SPEC) <= 2000}")