# Sector report — hedge as of 2026-12-26

四檔皆為避險工具 ETF，依 tiers 規定僅做 Phase 1，未經辯論。HOLD 是流程預設結論，不代表看多或看空。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 並列 | GLD | HOLD | n/a | n/a | 無 | n/a | 無 |
| 並列 | TLT | HOLD | n/a | n/a | 無 | n/a | 無 |
| 並列 | UUP | HOLD | n/a | n/a | 無 | n/a | 無 |
| 並列 | SH | HOLD | n/a | n/a | 無 | n/a | 無 |

四檔都沒有同業優勢論證或 R:R，因此不分名次，依指定順序列出。

| Ticker | 12-24 收盤 | MA20 | MA50 | MA200 | 1 月報酬 | 3 月報酬 | 現況 |
|--------|-----------|------|------|-------|----------|----------|------|
| GLD | $332.44 | $337.62 | $351.67 | $390.58 | +2% | -15% | 低於三條均線，RSI14 42.5 |
| TLT | $79.67 | $80.745 | $80.863 | $83.178 | -2% | +0% | 低於三條均線，RSI14 40；30Y 殖利率約 5.41% |
| UUP | $29.68 | $30.02 | $29.53 | $28.42 | +0% | +4% | 高於 MA50 與 MA200，低於 MA20，MACD 柱狀體為負 |
| SH | $33.16 | $34.30 | $33.60 | $33.70 | -4% | +4% | 低於三條均線，RSI14 40.8 |

## Consensus top pick
本期無首選。Why: 沒有 BUY，四檔皆為 Phase-1-only 的 HOLD。

## Pairs trade idea
無。沒有任何一檔被判為 LONG 或 SHORT_OR_AVOID（gate.json 的 stance 皆為 null）。

## 被 gate 改為 HOLD
- 無。四檔原始結論即為 HOLD，gate.json 的 fails 皆為空。

## 本次未掃描
- 無。指定的四檔皆有 final_decision.md 與 gate.json。

## Sector-wide observations
- **Common catalyst**：Fed 12-09 升息 25bp 並釋出續升訊號，GLD 與 TLT 的新聞面因此偏空。後續利率路徑若改變，兩檔都會受影響。
- **Common risk**：避險資產目前未必能分散風險。若利率續升，GLD 與 TLT 可能同時承壓。SH 另有每日重設衰減，不適合長期持有；VIX 回落與 S&P 500 近期反彈也對它不利。
- **Crowding**：四份決策檔沒有顯示擁擠的證據。TLT 有資金流入跡象，情緒中性偏多但信心低；GLD 與 UUP 情緒中性、信心低。
- **Correlation cluster**：GLD 與 TLT 同受利率影響，可視為同一風險群；UUP 受美元驅動，SH 為 S&P 500 反向部位。此分群依驅動因素判斷，本次沒有計算相關係數。

## Sector risk budget
Recommended sector exposure cap given correlation: 0% NAV（僅指本次掃描的新增部位）。沒有 BUY，也沒有 R:R 可作為配置依據。若投資組合層級另有避險需求，應另行決定，本報告不提供比例。

SECTOR REPORT COMPLETE
