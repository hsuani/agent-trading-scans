# Sentiment — CRDO as of 2026-11-30

## Analyst consensus
rec_summary (yf, 0m): 5 Strong Buy / 14 Buy / 1 Hold / 0 Sell / 0 Strong Sell, 共 20 家。BUY 佔比 95% (19/20)。3 個月前 (-3m) 為 4 SB / 14 B / 1 H, BUY 佔比 94.7% (18/19), 評級結構基本持平。

近期動作: yf recommendations 只回傳上述彙總 (4 個期間), 沒有個別券商升降評等時序, 無法列出完整 upgrade/downgrade 清單。從網路搜尋 (二手來源, 日期標示為 2026-09-02 前後) 得到的目標價調整:
- Bank of America: 目標價 340 降至 275, 維持 Buy
- Evercore ISI: 325 降至 292, 維持 Outperform
- JPMorgan: 335 降至 310, 維持 Overweight
- Rosenblatt: 215 升至 235, 維持 Neutral
- 較早 (2026-03) Susquehanna 230 降至 170 (Positive); BofA 200 降至 160 (Buy), 理由為產業估值倍數壓縮。

目標價共識因來源而異 (約 208 至 279 USD), 不同站台數字不一致, 本報告不採用單一共識目標價。

## Retail social
- Reddit: r/wallstreetbets 與 r/stocks 搜尋 JSON 皆被拒 (無法連線), 本次無 Reddit 原始貼文資料, 此來源缺漏。改以 WebSearch 聚合頁間接評估: 有一篇 Yahoo 文章引用 r/stocks 上的多頭論點, 整體偏多。
- StockTwits / X: StockTwits 原站未抓取 (依任務限制不對財經站點 WebFetch), 僅能從 WebSearch 摘要得知。摘要多次出現 "Retail's Extremely Bullish" 字樣, 例如 "Retail Feels Stock Will Recover 'Strongly'" 這類標題, 顯示零售情緒在股價重挫後仍偏多。但這些文章多數無日期, 無法確認是否為本週讀數。
- AltIndex 情緒指數 87/100 (偏多), 但註明較 30 日均值明顯下滑。
- 聲量: 摘要提及 StockTwits 訊息量單日暴增 (文中為 680% 與 2,721% 兩種不同時段數字, 日期不明), 相對於一般水準屬高檔, 但缺乏可驗證的基準數字, 只能定性為「明顯高於平常」。
- Themes:
  1. AI 資料中心光互連 (optical/connectivity) 成長: 摘要中營收年增率超過 200% 的說法反覆出現。
  2. 財報後的股價波動: 多次出現「財報 beat 但股價下挫」的敘述, 零售多認為會強勁反彈。
  3. 估值與波動風險: Seeking Alpha 留言有人認為波動太大、不宜作為最大部位, 屬於少數保守聲音。
  4. Broadcom 銅纜、NVIDIA 執行長談銅線等競爭/替代敘事被提及, 是零售會討論的風險點。
- Tilt: 偏多 (bullish), 但來源時效性弱, 信心中等偏低。

## Insider activity
6 個月窗口 (2026-06-01 至 2026-11-30):
- 公開市場買入: 0 筆, 0 USD
- 公開市場賣出: 36 筆, 約 202.8M USD, 共約 94.2 萬股
- 合理性檢查: 202.8M / 94.2 萬股 ≈ 215 USD/股, 與交易區間 (約 155 至 281 USD) 吻合。
- 其他: 多筆 Stock Gift / Stock Award 為 0 USD, 已排除出金額統計。2026-06-30 有 CEO (50,000 股) 與 CFO (25,000 股) 的兩筆無價格、無說明交易, 性質未明 (可能為稅務扣繳或選擇權相關), 未計入金額。

各人明細 (USD M):
| 姓名 | 職位 | 筆數 | 金額 (M USD) | 股數 |
|---|---|---|---|---|
| CHENG CHI FUNG | CTO | 18 | 98.6 | 458,602 |
| LAM YAT TUNG | COO | 4 | 67.0 | 311,339 |
| BRENNAN WILLIAM JOSEPH III | CEO | 3 | 17.5 | 88,322 |
| FLEMING DANIEL W | CFO | 3 | 13.5 | 55,160 |
| LAUFMAN JAMES L | Officer | 4 | 4.4 | 20,000 |
| 其餘董事 (HOSEIN, ACEVEDO, SUTARDJA, DANESH) | Director | 4 | 約 1.9 | 約 8,300 |

Notable:
- CTO CHENG CHI FUNG 以約 27,500 股為單位、接近雙週頻率持續賣出, 節奏規律, 疑似預定交易計畫 (10b5-1), 需查證 SEC Form 4 附註。
- COO LAM YAT TUNG 2026-07-15 與 07-31 大額賣出 (約 2,250 萬 USD 級單筆), 為窗口內最大單筆之一。
- CEO BRENNAN 2026-06-05 賣出 54,984 股 (約 1,200 萬 USD)。
- 最後一筆賣出為 2026-10-27 (CTO, 約 155 至 168 USD), 之後 11 月無新交易紀錄。
- 解讀: 高層賣出規模大且全面性, 但多為既有持股的分批變現; 單看賣出無法區分預定計畫與主觀看法。

## Ownership shifts
- 機構持股 78.3% (流通股 86.2%), 機構家數 1,332。
- 內部人持股 9.1%。
- yf major_holders 僅回傳單一時點快照, 無季度時序, 無法判定機構淨增減方向。

## Net sentiment score
Composite: 偏多 (bullish), 信心中等偏低。
- 分析師: 偏多, 強 (95% BUY, 目標價仍高於 10 月賣出價區間)。
- 零售: 偏多, 信心低 (Reddit 缺漏, StockTwits 與 X 依賴無日期摘要)。
- 內部人: 偏空訊號 (大額持續賣出, 零買入), 但規律性使其解讀力道減弱。
- 價格脈絡: 內部人賣出價由 6 月約 245 至 281 USD 降至 10 月約 155 至 168 USD, 股價在期間明顯回檔。本次未取得 11 月 30 日當日報價, 無法判斷目前價位是否仍在區間內。

Divergence flag: 否。分析師與零售同為偏多, 相反訊號來自內部人賣出 (屬內部人與外部看法的分歧, 非零售與分析師的分歧)。

資料缺口:
- Reddit 兩個 subreddit 皆無法存取。
- StockTwits 原站未抓取。
- 網路搜尋結果多數無日期, 無法確認 11 月的最新動態。
- 未取得個別券商的完整升降評等時序。
- 機構持股無時序資料。

## Metrics

| 指標 | 數值 | 單位/說明 |
|---|---|---|
| 分析師 BUY 佔比 (0m) | 95% (19/20) | % , 5 SB + 14 B, 1 H, 0 S |
| 分析師 BUY 佔比 (-3m) | 94.7% (18/19) | % |
| 6 個月內部人淨買入 | 0 | M USD |
| 6 個月內部人賣出總額 | 202.8 | M USD (36 筆, 約 94.2 萬股) |
| 內部人持股 | 9.1 | % |
| 機構持股 | 78.3 | % (機構家數 1,332) |
| 機構資金流向 | 無法判定 | 僅單一時點快照, 無時序資料 |
| 零售情緒 | 偏多 (信心低) | AltIndex 87/100, 近期下滑 |
| 綜合情緒 | 偏多 (信心中等偏低) | 分歧旗標: 否 |

SENTIMENT REPORT COMPLETE
