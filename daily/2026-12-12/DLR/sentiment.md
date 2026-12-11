# Sentiment — DLR as of 2026-12-12

> 注意: 執行環境系統日期為 2026-12-11，本報告依任務指定的 as-of 日期 2026-12-12 撰寫。Reddit、StockTwits 無法取得，零售情緒部分標記為 DATA_UNAVAILABLE。

## Analyst consensus
目前 34 位分析師評級分布為 30 buy（含 6 strongBuy、24 buy）/ 4 hold / 0 sell，無 sell 評級。

評級分布歷史（yfinance recommendations，共 4 期，非逐筆升降評等紀錄）:

| 期間 | strongBuy | buy | hold | sell | strongSell |
|------|-----------|-----|------|------|------------|
| 0m（當期） | 6 | 24 | 4 | 0 | 0 |
| -1m | 6 | 24 | 4 | 0 | 0 |
| -2m | 5 | 24 | 5 | 0 | 0 |
| -3m | 5 | 24 | 5 | 0 | 0 |

近三個月變化: strongBuy 由 5 增至 6 後回到 6，hold 由 5 降至 4；整體偏多結構穩定，未見 sell 評級出現。

Recent moves: 工具未提供個別升降評等與目標價調整的逐筆紀錄。WebSearch 摘要（來源日期不一致，僅供參考）提到平均目標價約 215.60 至 218.72 美元，最高 250 美元、最低 180 美元。WebSearch 未找到 2026-12 當月的分析師動態。

## Retail social
- Reddit: DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 皆無法連線，回傳錯誤）
- StockTwits: DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許該網域）
- X / 新聞輿情: WebSearch 結果以分析師評論與財經媒體文章為主，未找到散戶即時討論。無法判斷散戶情緒傾向。
- Buzz 量: DATA_UNAVAILABLE，無法與歷史基準比較。
- Themes: 無法從可取得來源歸納散戶主題。WebSearch 文章反覆出現的主題為「AI 資料中心需求」與「估值偏高」，屬於媒體與分析師觀點，不代表散戶意見。

## Insider activity
過去 6 個月（2026-06-12 至 2026-12-12）: 公開市場買入 $0M，賣出約 $0.04M（1 筆）。

- 唯一 6 個月內的市場交易: 董事 PATTERSON MARK R 於 2026-08-27 以約 193.96 美元賣出 200 股，金額約 $0.04M。
- 同期間的其他紀錄（2026-05-29 董事 MANDEVILLE 股票授予、2026-03-13 高管 KORNEGAY 股票授予）屬於獎酬發放，非市場買入，且多數落在 6 個月視窗之外。
- CEO（POWER ANDREW P）最近一次賣出為 2025-09-15 約 58,000 股（約 $10.16M），已超過 6 個月，不計入本期淨額。CFO（MERCIER MATT）最近一次賣出為 2024-12-12，同樣超過 6 個月。
- 解讀: 6 個月內無高管或董事公開市場買入，僅有 1 筆小額董事賣出。內部人持股比例僅 0.03%，訊號強度有限。

## Ownership shifts
- 機構持股: 1,830 家（institutionsCount）。
- 機構持股比例欄位顯示約 100.2%（institutionsPercentHeld 1.00245），超過 100%，判定為資料源口徑問題，不能直接採用。
- 內部人持股比例: 約 0.03%。
- 趨勢: 工具僅提供單一時點快照，無法判定機構集中度的增減趨勢，標記為 DATA_UNAVAILABLE（歷史比較）。

## Net sentiment score
Composite: **偏多（bullish），信心: 中低**

- 分析師面: 偏多，信心中高。30/34 評級為買進，無賣出，評級結構近三期穩定。
- 內部人面: 中性偏弱。6 個月內無公開市場買入，僅 1 筆小額董事賣出。
- 零售面: 無資料（DATA_UNAVAILABLE）。
- 綜合信心受限於零售資料缺失與機構持股資料異常，因此降為中低。

Divergence flag: **無法判定** — 零售情緒資料無法取得，無法比較零售與分析師傾向是否背離。

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|------|------|-------------|
| 分析師評級（買進 / 持有 / 賣出） | 30 / 4 / 0 | 家數，含 6 strongBuy |
| 評級期間變化（近 3 月 hold 數） | 4 → 5 → 5（相對 -3m） | 家數 |
| 平均目標價（WebSearch，來源不一） | 約 215.60 – 218.72 | USD |
| 目標價區間（WebSearch，來源不一） | 180 – 250 | USD |
| 6 個月內內部人公開市場買入 | 0 | USD M |
| 6 個月內內部人公開市場賣出 | 約 0.04 | USD M（1 筆） |
| 6 個月內內部人淨額 | 約 -0.04 | USD M |
| CEO 最近賣出（超過 6 個月，不計入） | 約 10.16 | USD M（2025-09-15） |
| 內部人持股比例 | 約 0.03 | % |
| 機構持股家數 | 1,830 | 家（口徑異常，持股比例 >100%） |
| Reddit 提及量 | DATA_UNAVAILABLE | — |
| StockTwits 多空比 | DATA_UNAVAILABLE | — |
| 零售情緒傾向 | DATA_UNAVAILABLE | — |
| 綜合情緒 | 偏多（信心中低） | — |
| 背離旗標 | 無法判定 | — |

SENTIMENT REPORT COMPLETE
