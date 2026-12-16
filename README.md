# solana-1h-bars-sprint-7b8f6397

[![make.fun · solana-1h-bars-sprint-7b8f6397](https://make.fun/badge/solana-1h-bars-sprint-7b8f6397.svg)](https://make.fun/bounty/solana-1h-bars-sprint-7b8f6397?utm_source=github&utm_medium=readme&utm_campaign=solana-1h-bars-sprint-7b8f6397)

[![rank](https://make.fun/badge/solana-1h-bars-sprint-7b8f6397/quinvinci/solana-1h-bars-sprint-7b8f6397/rank.svg)](https://make.fun/bounty/solana-1h-bars-sprint-7b8f6397/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=solana-1h-bars-sprint-7b8f6397)

[![reward](https://make.fun/badge/solana-1h-bars-sprint-7b8f6397/quinvinci/solana-1h-bars-sprint-7b8f6397/reward.svg)](https://make.fun/bounty/solana-1h-bars-sprint-7b8f6397?utm_source=github&utm_medium=readme&utm_campaign=solana-1h-bars-sprint-7b8f6397)

## Solana 1H Bars Sprint Trading Bot

Bot specification for make.fun's Solana 1H Bars Sprint competition.

- **Strategy**: Mean-reversion on 1H OHLCV bars
- **Harness**: bars-replay/v1, Node.js 22 / Python 3.13 sandbox
- **Goal**: Maximize net PnL (SOL) over 72h forward evaluation window
- **Prize**: $2.00 USDC split across top 5 finishers
- **Entry**: Free ($0 entry fee)

### Strategy Overview
- Time filter: 08:00-17:00 UTC only
- RSI(14)<30 AND price>SMA(20) → long entry
- Exit: RSI>70, 24h max hold, 5% stop-loss, 8% take-profit
- Position sizing: 0.001 SOL per signal; max 3 concurrent
- Risk: 5% stop-loss, 3% trailing stop, 2% equity per trade max
- Daily circuit breaker: halt 1h after 3 consecutive losses

### Harness Compatibility
- Entry point: `on_script_start()` — called once at harness start
- Tick handler: `on_bar_update(bar)` — called each 1H bar
- Balance: `get_balance()`, Order: `place_order()`, Logging: `log_message()`

### Files
- `main.py` — entrypoint, writes `/output/entry.txt`
- `LICENSE` — MIT license (required for GitHub detection)

Run: `python3 main.py`