# Sentiment — MOD as of 2026-12-23

資料說明: yf 工具的 Yahoo cookie/crumb 與 query2.finance.yahoo.com 皆被 agent proxy 擋下 (HTTP 403), 本次分析數據以工具回傳的快取值為主, 未能確認是否為即時值。yf 輸出不含日期欄位, 分析師評級快照的時點無法精確確認。以下標示 "快取" 者皆屬此類。金額單位: 美元 (USD), 以 M (百萬美元) 表示, 不使用 億。

## Analyst consensus

yf rec_summary (快取, 時點不明): 1 buy / 8 hold / 0 sell (另 0 strong buy, 0 strong sell), 共 9 家。
- %BUY 11% / %HOLD 89% / %SELL 0%。

近四個月的評級分布 (yf recommendations, 快取, 每列為一個月窗口, buy 側 = strongBuy + buy):
| 期間 | strongBuy | buy | hold | sell | strongSell | buy 側合計 |
|---|---|---|---|---|---|---|
| 0m (最新) | 0 | 1 | 8 | 0 | 0 | 1 / 9 |
| -1m | 1 | 9 | 0 | 0 | 0 | 10 / 10 |
| -2m | 1 | 9 | 0 | 0 | 0 | 10 / 10 |
| -3m | 1 | 7 | 0 | 0 | 0 | 8 / 8 |

Recent moves: 最新快照相較前一期, buy 側由 10 家降至 1 家, 同時 hold 由 0 升至 8。單一期間內變動如此劇烈, 可能是真實的集體降評, 也可能是資料快照或分類口徑問題, 目前無法判定。yf 不提供個別券商的升降級明細與目標價變動, 因此無法說明是哪幾家調整。

與網路搜尋結果的衝突: Investing.com 頁面 (日期約為 2026 年中, 非最新) 顯示 "Strong Buy", 7 家分析師, 8 buy / 0 hold / 0 sell, 平均 12 個月目標價約 341 USD (高 370 / 低 325)。KeyBanc 與 B. Riley 於 2026 年 7 月前後維持 buy, 目標價分別 370 與 340 USD。此處的評級分布與 yf 最新快照差距極大, 兩者時點可能不同, 亦可能其中一方已過時。結論: 分析師傾向的最新狀態無法在本次確認, 需以即時來源核對後再採信。

## Retail social

- Reddit: 以 WebSearch 搜尋 r/wallstreetbets 與 r/stocks 的 MOD 討論串, 未找到可直接引用的近期 thread (搜尋結果多為財經網站的自動摘要)。Reddit 直接索引的覆蓋度不足, 無法評估 tilt。依規定以 WebSearch 取代 WebFetch, 本區塊屬 soft-fail。
- StockTwits / X: StockTwits 頁面只能取得價格快照 (約 231 至 242 USD), 未取得 bull/bear 比例, 無法量化。X 端由 Quiver Quantitative 的 AI 摘要描述 MOD 近期 "是 X 上的熱門話題", 內容為對股價表現的興奮與對波動的審慎並存, 無法轉為可靠的多空比例。
- TipRanks blogger sentiment: Bullish 71% (時點不明, 樣本為部落客而非一般散戶)。TipRanks 近 7 日新聞情緒為 Neutral。
- Buzz 量: 無法取得提及數的可比基準, 僅能定性判斷為 "中等偏高" (有 X 熱門話題的描述, 但無 Reddit 量化資料)。
- Tilt: 整體偏正面但信心低。
- Themes (反覆出現的主題):
  1. AI 資料中心與液冷需求帶動成長敘事 (多個來源共同提及)。
  2. 股價在 2026 年上半年大幅上漲後的估值與波動擔憂。
  3. 2026 年初因事業拆分 (divestiture) 而推動的股價重新評價, Trefis 指出當時漲勢由大宗交易主導, 而非散戶追價。
  4. 執行力與區域集中風險 (Yahoo 相關報導提及)。
- 代表性摘要 (以 AI 摘要為來源, 非原文引用): 「熱門話題, 股價表現強勁但仍有波動疑慮」。

## Insider activity

yf insider 清單 (共約 74 筆, 最早至 2024-12-23, 6 個月窗口為 2026-06-23 至 2026-12-23):

6 個月 (2026-06-23 起):
- 公開市場買入: 0 筆, $0.00M
- 公開市場賣出: 1 筆, $0.78M (Brian Jon Agen, Officer, 2026-09-10, 4,306 股, 約 180.30 USD/股)
- 股權轉換 / 行使 (非公開市場買賣): Neil David Brinker (CEO) 2026-12-18 轉換 38,652 股, 約 $0.65M (行使價 16.73 USD); Brian Jon Agen 2026-09-10 轉換 5,269 股, 約 $0.06M
- 淨額 (公開市場): 淨賣出約 $0.78M

Trailing 12 個月 (2025-12-23 起) 公開市場賣出合計約 $40.4M, 買入 0 筆。主要賣出者與金額:
- Brian Jon Agen (Officer): 2026-06-18 約 $11.3M (38,282 股, 284.80 至 300.04 USD) 與 2026-09-10 約 $0.78M。
- Eric S. McGinnis (Officer): 2026-06-01 約 $10.9M (38,082 股, 280.13 至 290.79 USD)。
- Michael B. Lucareli (CFO): 2026-02-17 約 $4.3M (19,595 股) 與 2025 年多筆大額賣出 (2025 年 7 月約 $10.4M 與 $5.7M 等, 已超出 12 個月窗口, 僅作背景)。
- Neil David Brinker (CEO): 2025-12-02 約 $5.1M (31,871 股, 160.36 至 161.31 USD)。
- Eric D. Ashleman (Director): 2026-06-16 約 $4.3M (15,000 股)。
- Marsha C. Williams (Director): 2026-02-24 約 $2.8M (12,000 股)。

Notable:
- 最大的單筆賣出 (Agen, 2026-06-18, 約 $11.3M) 位於 6 個月窗口之外的 5 天, 屬接近窗口邊界的大額減持。
- CEO Brinker 於 2026-12-18 有一筆行使 (conversion), 金額約 $0.65M, 但未見同日或同期公開市場賣出紀錄, 以 yf 資料無法判斷是否為行使後賣出。
- 董事與高階主管的大量股票獎勵 (Stock Award / Grant, 2026-05-26、2026-08-20 等) 不計入買賣淨額。
- 與網路來源的衝突: Quiver 報導 6 個月內內部人共 29 筆賣出, 0 筆買入。yf 清單在同一窗口內僅 1 筆公開市場賣出。兩者口徑可能不同 (例如是否計入 10b5-1 計畫、Form 4 申報日與交易日差異、或是否計入行使後賣出)。本報告以 yf 的交易日清單為準, 但 Quiver 的 29 筆數字未經核對, 不應直接採信。

## Ownership shifts

- insidersPercentHeld: 1.96% (快取)
- institutionsPercentHeld: 100.7% (快取) — 超過 100%, 明顯為資料異常 (可能是 13F 重複計算或以 float 換算的口徑問題), 不可作為集中度判讀的依據。
- institutionsFloatPercentHeld: 102.7% (快取) — 同樣異常。
- institutionsCount: 749 (快取)
- 機構持股的時間序列 (季度增減) 工具未提供, 無法判斷機構流向趨勢。目前無法評估 institutional flow 的方向。

## Net sentiment score

Composite: 中性 (neutral), 信心 低。

理由:
- 分析師: 資料衝突。yf 最新快照為 hold 占多數 (偏中性至偏保守), 網路來源為 buy 占多數 (偏多)。兩者皆為快取或時點不明。
- 內部人: 偏空。6 個月內公開市場 0 買入、約 $0.78M 賣出; 12 個月內約 $40.4M 賣出、0 買入, 且賣出集中於 2026 年 2 月至 6 月的股價高位區間 (約 217 至 300 USD)。此訊號在本報告中權重最高, 因為它來自具體交易紀錄而非摘要。
- 散戶: 偏多但信心低。TipRanks 部落客情緒 71% bullish, X 端為熱門但正負並存, Reddit 與 StockTwits 無法量化。
- 整體為三方訊號互相抵消後的中性結論。

Divergence flag: 無法確定。
- 若採信 yf 最新快照 (hold 占 89%), 分析師傾向偏保守, 與偏多的散戶情緒方向相反, 屬可能有參考價值的背離。
- 若採信網路來源 (buy 占多數), 則分析師與散戶同向偏多, 無背離。
- 內部人淨賣出與分析師/散戶的關係, 在兩種情境下都成立, 但不構成背離的判斷依據。
- 結論: 在分析師評級資料確認前, 不應標示為確定的背離。

## 資料限制與後續核對建議

1. yf 輸出無日期戳記, 且 Yahoo 端點被 proxy 擋下, 本次皆為快取值。建議在可連線環境重跑 rec_summary 與 recommendations 以確認最新評級。
2. yf 的 institutionsPercentHeld 超過 100%, 機構集中度數據不可用。
3. Reddit 與 StockTwits 未取得可引用的量化資料。
4. 內部人賣出筆數 (yf 1 筆 vs Quiver 29 筆) 需以 SEC EDGAR Form 4 核對。
5. 本報告不含交易建議。

| 指標 | 數值 | 單位 / 口徑 | 來源與狀態 |
|---|---|---|---|
| 分析師 %BUY / %HOLD / %SELL | 11% / 89% / 0% (yf 最新, 9 家) | 家數占比 | yf rec_summary, 快取, 與網路來源 (8 buy / 0 hold) 衝突 |
| 分析師 buy 側家數變化 | 10 → 1 (近一期) | 家數 | yf recommendations, 快取, 需核對 |
| 機構持股流向 | 無法判定 | 持股比例異常 (100.7%) | yf major_holders, 快取, 無時間序列 |
| 內部人 6 個月淨額 | 淨賣出約 $0.78M | M USD | yf insider, 公開市場交易, 0 買入 |
| 內部人 12 個月淨額 | 淨賣出約 $40.4M | M USD | yf insider, 0 買入 |
| 散戶情緒 (Reddit) | 無法量化 | — | WebSearch 無近期 thread |
| 散戶情緒 (StockTwits) | 無法量化 | — | 無 bull/bear 比例 |
| 散戶情緒 (X) | 偏正面, 信心低 | 定性 | Quiver AI 摘要 |
| 部落客情緒 (TipRanks) | 71% bullish | 百分比, 時點不明 | WebSearch |
| 綜合情緒 | 中性, 信心低 | — | 見 Net sentiment score |
| 背離旗標 | 無法確定 | — | 依賴分析師資料確認 |

SENTIMENT REPORT COMPLETE
