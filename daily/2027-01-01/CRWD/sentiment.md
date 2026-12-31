# Sentiment — CRWD as of 2027-01-01

> 注意: 執行日為 2026-12-31，報告 as-of 日期 2027-01-01 晚於執行當日。資料最新僅到 2026-12-29 (最後一筆內部人交易)，且 analyst 評等快照時點未明。

## Analyst consensus
51 家 (yf rec_summary, period 0m): 41 buy (strongBuy 8 + buy 33) / 9 hold / 1 sell (strongSell 1)。Buy 占比約 80%。
近 4 個月分布變化: buy 由 -3m 的 39 (strongBuy 10 + buy 29) 升至 0m 的 41; hold 由 12 降至 9; sell 維持 0 (strongSell 由 1 → 1)。評等朝偏多小幅移動。

| 項目 | 數值 | 來源/備註 |
|---|---|---|
| yf recommendations 歷史變動 | DATA_UNAVAILABLE | yf recommendations 回傳內容與 rec_summary 相同，無逐筆評等變動 |
| 目標價共識 | DATA_UNAVAILABLE | yf 未提供; 搜尋結果數字互相矛盾 (見下) |

近期評等動作 (WebSearch 彙整，日期與數字不一致，信心低，需以券商原文或 MarketBeat/StockAnalysis 核對):
- KeyBanc: Hold → Buy，目標價 $525 (2026 年初至春季之間)
- HSBC: Hold → Buy (2026 年 2 月)
- Morgan Stanley: 升至 Buy，目標價 $510 (3 月，另一條資料稱其曾降至 Equal Weight)
- Berenberg: 降至 Hold (6 月)
- DZ Bank: 降至 Sell (5 月)
- Jefferies: 目標價 $600 → $500，維持 Buy (2 月底至 3 月初)
- Evercore ISI: 目標價 $460 → $375，維持 In Line
- Wedbush: 維持 Outperform，目標價升至 $300，稱為 "top pick" (2026 年 12 月，單一來源)
- Mizuho、Piper Sandler: 上調目標價 (時點未明)
- Deutsche Bank: 升評 (標示 2026 年 11 月) 但文中引用 $250 股價，疑似資料錯置

價格參考: 內部人交易價格顯示 2026 年 5 月約 $590–650，12 月下旬約 $250–266; WebSearch 另一來源稱 12 月某日盤前約 $258.75。股價跌幅大，目標價區間 ($300–$525) 與現價落差極大，共識可信度偏低。

## Retail social
- Reddit: DATA_UNAVAILABLE (r/wallstreetbets、r/stocks 封鎖，依指示未重試)
- StockTwits: DATA_UNAVAILABLE (直接 API 封鎖，未重試); 間接來源 (StockTwits 新聞稿引述) 稱散戶情緒 "neutral" 區間，時點未明
- X / 新聞聲量: 搜尋可見 2026 年 12 月有 Motley Fool 單篇「CRWD 週二上漲」報導，以及多篇分析師目標價上修的新聞 (偏多); 未取得可靠的提及次數，聲量相對基準: DATA_UNAVAILABLE
- 主題 (由新聞標題歸納，非社群原文):
  - 後量子密碼 (post-quantum cryptography) 需求為上調目標價的主要理由
  - Zscaler 整合 / 收購題材 (僅單一來源，未核實)
  - 估值爭議: 一篇評論稱約 87x forward earnings，股價被形容為 "show me" 故事，執行稍有失誤即可能引發獲利了結
  - 股價自高點大幅回落的原因未在搜尋結果中找到明確解釋

## Insider activity
Net 6mo (2026-07-01 至 2026-12-29，共 86 筆賣出、0 筆公開市場買入): 買入 $0.00B，賣出 $0.46B (463M USD，依 yf Value 欄加總，已抽核 Value 與 股數×價格 一致)。
其他 15 筆為 Stock Award / Gift 等 $0 價格交易，未計入。

| 內部人 | 職位 | 6mo 賣出 (USD M) | 股數 | 筆數 |
|---|---|---|---|---|
| KURTZ GEORGE ROBERT | CEO | 314.45 | 1,322,164 | 64 |
| GANDHI SAMEER K. | Director | 33.45 | 127,000 | 6 |
| WATZINGER GERHARD | Director | 28.63 | 120,000 | 1 |
| SENTONAS MICHAEL | President | 24.08 | 98,723 | 2 |
| PODBERE BURT W. | CFO | 20.15 | 82,956 | 4 |
| AUSTIN ROXANNE SCHUH | Director | 11.88 | 50,000 | 1 |
| SAHA ANURAG | Officer | 11.23 | 43,952 | 4 |
| O'LEARY DENIS J | Director | 9.72 | 41,834 | 2 |
| DAVIS CARY J | Director | 7.37 | 29,940 | 1 |
| FLOWER JOHANNA | Director | 2.28 | 9,896 | 1 |

Notable: CEO George Kurtz 6mo 賣出約 $314M，占總賣出約 68%，其中 12 月下旬單筆 (2026-12-22) 約 $21.7M 於 $251–260 區間成交。CFO Burt Podbere 6mo 賣出約 $20M。
交易性質 (10b5-1 計畫 或 自主交易) 未由 yf 欄位確認，需查 Form 4 附註，本報告未核實。
持股比例: insiders 1.31%。

## Ownership shifts
- institutionsPercentHeld 77.9%，機構數 3,546 (yf major_holders，單一時點快照)
- 歷史變化趨勢: DATA_UNAVAILABLE (yf 僅提供當前快照)

## Net sentiment score
Composite: **neutral** (信心: 低-中)
- 分析師: 偏多 (約 80% buy，0 sell)，但目標價資料矛盾，權重打折
- 內部人: 偏空 (6 個月 $0 買入、$0.46B 賣出，CEO 大量賣出)，惟交易性質未確認，可能含計畫性賣出
- 散戶: 中性 (僅間接來源，Reddit/StockTwits 無資料)
- 股價在 2026 年 5 月至 12 月間自約 $600 以上降至約 $250，此為情緒與基本面評估需要優先釐清的背景，本報告未追查原因

Divergence flag: **yes** — 分析師 (偏多) 與內部人交易 (只賣不買) 方向相反; 散戶 (中性) 與分析師之間僅弱分歧，因散戶資料不足，無法確認。

Data gaps: Reddit、StockTwits 不可用; yf recommendations 無逐筆變動; 目標價與部分評等日期互相矛盾; 機構持股無趨勢資料。

SENTIMENT REPORT COMPLETE
