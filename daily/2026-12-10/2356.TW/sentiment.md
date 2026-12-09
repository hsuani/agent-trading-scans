# Sentiment — 2356.TW 英業達 as of 2026-12-10

資料基準：yfinance 快取（prices/yf/2356.TW.json，刷新於 2026-12-09 06:10 UTC）加上 WebSearch 結果。Reddit、StockTwits、TWSE 無法存取，未重試。

## 資料可信度概覽

| 來源 | 狀態 | 說明 |
|---|---|---|
| yf rec_summary / recommendations | 可用（快取） | 與 WebSearch 聚合頁數字不一致，見下文 |
| yf insider | 空陣列（快取） | 無法確認是否真的沒有交易，視為 DATA_UNAVAILABLE |
| yf major_holders | 可用（快取） | 無時間序列，無法判斷趨勢 |
| yf earnings_dates | 可用（快取） | 最近一季為 2026-11-11 |
| Reddit / StockTwits / TWSE | 封鎖 | 未重試 |
| WebSearch（新聞與論壇） | 可用但多數無日期 | 搜尋結果大多不含 2026 年 12 月內容 |

## Analyst consensus

- 快取 rec_summary（yfinance，當期 0m）：strongBuy 2 / buy 1 / hold 7 / sell 0 / strongSell 0，共 12 家。即 3 買 / 7 持有 / 0 賣。
- 近四個月（0m 至 -3m）的分布完全相同，表示快取內沒有可見的評等變動。
- WebSearch 聚合頁數字互相矛盾，無法對齊成單一快照：
  - investing.com 某頁：8 位分析師，3 買 / 5 持有 / 1 賣，12 個月平均目標價 56.00，區間 36 至 77。
  - 另一頁：共識為 Neutral，平均目標價 46.75，區間 36 至 60。
  - TradingView 頁：平均目標價約 52.21，區間 38 至 63.50。
  - Simply Wall St 公允價值估計約 46.63。
- 近期個別券商動態（來源為聚合頁，未經券商報告核對）：
  - Goldman Sachs 持有，目標價 61，標示日期 2026-09-30。
  - Macquarie 升至持有，目標價 63，標示日期 2026-08-13。
- 一頁顯示 JPMorgan「買進」、目標價 135,000，明顯為資料錯誤，已排除。
- 目標價單位皆為 TWD / 股。
- 盈餘動態（yf earnings_dates）：
  - 2026-11-11 公布 EPS 0.71，低於預估 0.82，未達標 -13.9%。
  - 2026-08-11 公布 EPS 1.08，優於預估 0.86，超標 +25.9%。
  - 近期盈餘表現不一致。

## Retail social

- Reddit：DATA_UNAVAILABLE（封鎖，未重試）。
- StockTwits：DATA_UNAVAILABLE（未取得，未重試）。
- 論壇與 X 聲量：WebSearch 僅找到 CMoney 股市爆料同學討論區的貼文，無發文日期。整體語氣偏樂觀，同時有人提醒短線風險，也有人對投信進出不滿。
- 聲量（buzz volume）：無法量化，記為 DATA_UNAVAILABLE。
- 主要主題（依有限樣本）：AI 伺服器題材、股價回穩、投信進出、短線波動風險。
- 散戶傾向：偏中性到略偏多，但樣本太少且多數無日期，信心低。

## Insider activity

- 快取 insider：空陣列。
- Net 6mo：$ 買入 DATA_UNAVAILABLE，$ 賣出 DATA_UNAVAILABLE。
- Notable：無可用資料，不得推論為「無內部人交易」。
- 持股背景：insidersPercentHeld 28.5%（已發行股數口徑）。

## Ownership shifts

- institutionsPercentHeld 25.5%（已發行股數口徑），institutionsFloatPercentHeld 35.7%（流通股口徑），機構數 163 家。
- 無時間序列，趨勢 DATA_UNAVAILABLE。
- 法人買賣超（WebSearch，來源為 Yahoo / cnyes 頁面）：
  - 2026-02 外資連賣，當日 -5,111 張，三大法人合計 -6,165 張。
  - 2026-07 外資買超明顯，07/21 外資 +111,432 張（單位為張，表格原文未標明是否為單日合計）。
  - 2026-12 資料未取得，DATA_UNAVAILABLE。

## 價格背景（僅供判讀情緒，非技術結論）

- 快取報價 last 40.35 TWD，前收 41.10 TWD，日跌約 -1.8%，來源 cache。
- WebSearch 有不同日期的價位：2026-08-13 收盤 68.80；未標日期的 52 週區間 38.55 至 88.60。
- 快取價位與 8 月價位落差很大，無法確認快取日期是否與搜尋結果同期，請以今日 prices 為準。

## Net sentiment score

- 分析師面：中性偏多。3 買 / 7 持有 / 0 賣，無賣出評等，但多數為持有，共識為 Neutral。
- 散戶面：中性到略偏多，樣本少、多數無日期。
- 內部人與法人面：內部人資料缺失；法人流向近期（7 月）偏買、2 月偏賣，無明確趨勢。
- 綜合：**中性（neutral），信心低**。主要受資料缺口（insider 缺失、Reddit / StockTwits 封鎖、聲量無法量化、分析師目標價來源矛盾）限制。
- 背離旗標：**否（無法確定）**。散戶與分析師均未明顯偏向相反方向，且散戶樣本不足，無法判定是否背離。

本報告為情緒資料彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
