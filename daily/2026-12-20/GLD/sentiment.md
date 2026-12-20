# Sentiment — GLD as of 2026-12-20

> 資料限制：GLD 是 ETF，無個股分析師評級與內部人交易（依指示略過 insider / major_holders）。`yf recommendations` 與 `yf rec_summary` 回傳空值（Yahoo 端點遭 proxy 403），Reddit 與 StockTwits 無法取得。本報告以 WebSearch 的新聞與機構金價預測為主，屬於 Phase-1 定性判讀，信心偏低。

## Analyst consensus
ETF 本身無買 / 持有 / 賣評級，故無法給出 N buy / N hold / N sell。改以主要機構對金價的預測變動代替（標的為現貨金價 $/oz，GLD 約為現貨的 1/10 比例縮放，非直接對應）：

| 機構 | 近期動作（報導日期） | 目標 / 立場 |
|---|---|---|
| UBS | 2026-12-01 報導；2027 展望升為 "Attractive" | 2026 年底目標報導不一：$4,250（Kitco）或 $4,500（其他來源）；2027 年底 $5,000（由 mid-2027 順延） |
| Goldman Sachs | 2026-11 連續兩次下修 | 2027 年底由 $5,400 降至 $4,800 再降至 $4,650；2026 年底由 $4,650 降至 $4,150；基準情境假設央行每月約買 60 噸 |
| Morgan Stanley | 無新下修報導 | Q4 2026 $5,250，為報導中最偏多的大型機構 |
| J.P. Morgan | 舊預測（2025 年底） | Q4 2026 平均 $5,055（舊資料，時效性不足） |
| BofA | 2026-07 下修 2026 均價預測 | 長期仍看多（時效性不足） |

- 動作整體偏向下修：Goldman 兩度下修，UBS 將復甦時程後延。
- 價格背景：2026-12-10 現貨約 $3,777/oz，年初至今下跌近 13%（單一來源）。
- 數字衝突：同批報導中現貨價有 $3,692（gold.org LBMA PM）與「低於 $4,000」兩種說法，未能確認即時價，本報告不採信任一單價。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法存取，未取得 2026-12 的討論串。唯一可得的 Reddit 相關資料為 2026-03 的文章，指出散戶資金由 GLD 轉向實體金幣；該時點未涵蓋本次日期。
- StockTwits：API 解析失敗（api.stocktwits.com 不在允許網域內）。可得的最近一則新聞摘要（2026-12-07）標示 GLD 散戶情緒為「neutral」；另一則較晚的貼文標示為「bearish」，同一篇引述另一用戶 "time to buy GLD" 的看多呼聲，顯示內部分歧。
- X / 新聞聚合：AltIndex 的 GLD 社群情緒分數為 78/100 偏多，但其逐月序列終止於 2026-06（分數 58），不代表 12 月讀數。
- 搜尋量：無法量化提及次數，僅能定性判斷為中等偏低、無明顯爆量訊號。
- 散戶論點：
  - 看多：金價在 Fed 議息日單日反彈（GLD 約 +2.35%）、央行持續買入、GLD 持倉 1,032.72 噸（12-03，較前期小幅增加）。
  - 看空：利率升息預期壓制金價、GLD 年初至今下跌（Zacks 引述約 16%，時點為 11 月底）、距 52 週低點 $313.96 不遠。
- Themes：利率與 Fed 路徑、央行購金、實體金 vs ETF 的資金流向、「低點是否已到」。

## Insider activity
不適用（ETF，依指示略過）。

## Ownership shifts
不適用（依指示略過 major_holders）。替代參考：GLD 持倉噸數 12-03 為 1,032.72 噸，較前一觀察點增加 2.85 噸，顯示資金流出已趨緩（來源為單一新聞摘要，未經交叉驗證）。

## Net sentiment score
- 分析師（機構金價預測）：偏空至中性。大型機構近期多為下修，但仍有 Morgan Stanley、UBS 長期看多，分歧明顯。
- 散戶：中性偏分歧。聚合指標偏多，但時效性不足；最新可得的 StockTwits 讀數為 neutral，且有 bearish 與 buy 並存。
- 綜合：**中性（neutral）**，信心 **低**。主因為資料缺口大（無即時 Reddit、StockTwits、Yahoo 評級），且機構價格預測來源時點與數字互相衝突。

Divergence flag: **是（弱）**。機構近期偏向下修（偏空），而散戶聚合指標偏多（AltIndex 78），但該聚合數字時效性不足，且最新即時讀數為 neutral。若取得 12 月 Reddit / StockTwits 原始資料，需重新確認此分歧。

## 資料來源
- yf recommendations / rec_summary：空值（Yahoo 端點 403）
- Reddit r/wallstreetbets、r/stocks：無法存取
- StockTwits API：DNS 解析失敗，需於 session 網路設定允許 api.stocktwits.com
- WebSearch：UBS 與 Goldman 下修新聞（Kitco 2026-12-01、Investinglive）、Money Metals 2026-12-04、AltIndex GLD 情緒頁、247wallst（2026-03）、Trading News GLD 持倉報導

SENTIMENT REPORT COMPLETE
