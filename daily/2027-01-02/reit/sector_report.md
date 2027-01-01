# Sector report — reit as of 2027-01-02

四檔裁決皆為 HOLD，沒有 BUY，也沒有 SELL。DLR、AMT 為既有持倉續抱、不加碼；EQIX 為新倉否決；IRM 只做 Phase 1。

## Ranking table
| Rank | Ticker | Verdict | Conviction | R:R | 應勝過 | Horizon | Trigger |
|------|--------|---------|------------|-----|--------|---------|---------|
| 1 | EQIX | HOLD（REJECT，不建新倉） | n/a（investment_plan：MEDIUM） | n/a | 無 | 約 6 週，至 02-10/02-11 財報（估計日；取自 investment_plan） | 2027 每股 AFFO 指引成長 >12% 且領先 DLR 至少 2 個百分點 → 重新評估；收盤跌破 $987.79 則取消 |
| 2 | DLR | HOLD（續抱，不加碼） | M | 不適用 | 無 | 約 6 週，至 02-11 財報（估計日） | 收盤跌破 $160.60 全數出場；跌至 $162 以下或 CPI 偏熱使類股當日跌幅超過 1 ATR（$4.32）先重估 |
| 3 | AMT | HOLD（續抱，不加碼） | M | n/a | 無 | 1–3 個月，以 2 月下旬財報重估 | 收盤跌破 MA50 $189.49 且 MACD 死叉確認，減碼三分之一；收盤跌破 $180.98 全數退出 |
| 4 | IRM | HOLD（Phase-1-only） | n/a | n/a | 無 | n/a | 未設；財報 02-11（peer_table） |

排序說明：裁決相同，且沒有一檔通過「應勝過」檢驗，名次只反映同業證據的相對強弱，不是買進順序。
- **EQIX**：2026 年前三季股數僅增約 0.8%（DLR 約 9.1%），但剔除一次性項目後 AFFO/股約 +12%，DLR Core FFO/股約 +11%，口徑不同，差距在雜訊內。
- **DLR**：每股成長相近，但 Q3 OCF 年減 41.4%，相對 EQIX 略弱。
- **AMT**：比較表沒有電塔同業（CCI、SBAC），無法建立同業主張。
- **IRM**：資料中心營收 +34% 只有二手引述，TTM FCF 為 -0.63B USD，利息覆蓋約 1.65x。

## Consensus top pick
本期無首選。Why: 沒有 BUY。三檔完整辯論的 investment_plan 立場皆為 NEUTRAL，應勝過欄皆為「無」，勝負取決於 2 月才公布的 2027 指引。

## Pairs trade idea
無。沒有一檔為 LONG 立場搭配另一檔 SHORT_OR_AVOID；DLR 的最終裁決也明確不做 DLR/EQIX 配對避險。

## 被 gate 改為 HOLD
- 無。四檔 gate.json 的 fails 皆為空，原始裁決即為 HOLD。

## 本次未掃描
- 無。peer_table 所列四檔皆已納入，IRM 未進入辯論。

## Sector-wide observations
- **Common catalyst**：
  - 1 月中旬 CPI（01-13 至 01-14，日期未驗證）與 FOMC（01-26 至 01-27）影響全類股倍數。
  - EQIX 02-10、DLR 02-11、IRM 02-11、AMT 02-23 財報，公司均未確認或為估計日。EQIX 與 DLR 的 2027 指引相隔一天，是本類股最直接的同業檢驗；不宜在 EQIX 財報跳空時追價，應等 DLR 指引公布後再比較。
- **Common risk**：
  - 利率：估值依賴倍數維持，DLR 約 20.1x P/Core FFO，EQIX 推算約 24x P/AFFO（非工具資料）。
  - 資金：DLR 現金由 $3.45B 降至 $0.80B、淨負債 +25%；EQIX TTM OCF 4.17B USD 低於資本支出 5.83B；AMT 淨負債/EBITDA 約 6.1x，IRM 約 6.7x。
- **Crowding**：無持倉或資金流資料可直接衡量。AMT 近 3 月 +22%，財報前預期可能已部分反映；EQIX +4%、DLR -5%、IRM +1%，未見同樣漲勢。
- **Correlation cluster**：未計算相關係數，以下為依業務的判斷。EQIX 與 DLR 同屬資料中心 REIT，應視為同一曝險；AMT 為電塔，業務不同，但同受利率影響；IRM 有部分資料中心曝險。
- **資料限制**：peer_table 的 FCF/營收欄與 Phase-1 報告衝突，本報告未採用。AMT 的 AFFO 與 DLR 的債務到期分布缺失。

## Sector risk budget
Recommended sector exposure cap given correlation: 4.8% NAV.

此為 DLR 上限 2% 與 AMT 財報前上限約 2.8% 的合計，屬天花板而非目標，不為 EQIX、IRM 預留額度。日後若 EQIX 轉 LONG，0.5% NAV（市值）的起始部位應在此上限內騰出，並與 DLR、AMT 合併計算。目前實際權重未提供，須先盤點；超過各自上限者於財報前減至上限。

SECTOR REPORT COMPLETE
