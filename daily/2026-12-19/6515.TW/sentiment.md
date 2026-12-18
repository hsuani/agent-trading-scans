# Sentiment — 6515.TW as of 2026-12-19

> 資料品質警示：本次 yf 工具的 Yahoo cookie/crumb 取得失敗，分析師與持股資料多為快取（cache fallback），無法確認抓取時點。另外，WebSearch 結果顯示「穩懋」代號為 3105，而 6515 在搜尋結果中只出現於 MarketScreener 的內部 ID（Pegavision 頁面），**6515.TW 的公司身分尚未核實**。以下結論僅適用於工具回傳的 6515.TW 數據。

## Analyst consensus

12 buy / 0 hold / 0 sell（4 strongBuy + 8 buy）。目前（period 0m）與 -1m、-2m 相同，-3m 為 11 家（4 strongBuy + 7 buy）。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m（目前） | 4 | 8 | 0 | 0 | 0 |
| -1m | 4 | 8 | 0 | 0 | 0 |
| -2m | 4 | 8 | 0 | 0 | 0 |
| -3m | 4 | 7 | 0 | 0 | 0 |

Recent moves: 過去約四個月只有一次評級變動，即 -3m 至 -2m 之間新增一家 buy 評級。未取得 `recommendations` 的逐筆升降評等紀錄與目標價（price target）變動，目標價 DATA_UNAVAILABLE。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。本次未以 WebFetch 直接抓取，僅以 WebSearch 查詢。
- StockTwits：DATA_UNAVAILABLE（未取得，未直接存取）。
- X / 新聞與論壇（WebSearch）：未找到針對 6515.TW 的散戶討論內容。第一次搜尋回傳的是穩懋（3105）的法說會與券商預估新聞，屬於不同公司，不計入散戶情緒。第二次搜尋僅回傳 MarketScreener 頁面（Pegavision，ID 中含 6515），價格資料無日期，不可作為情緒依據。
- 討論量（buzz volume）：無法量化，判定為 DATA_UNAVAILABLE。
- 散戶傾向（tilt）：DATA_UNAVAILABLE，無法判定 bullish / bearish / mixed。
- 主要主題（Themes）：無可用樣本，無法歸納。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。`insider` 回傳空陣列 `[]`，但同一次呼叫的 cookie/crumb 取得失敗，無法區分「6 個月內無內部人交易」與「資料源未取得」。因此不得解讀為零交易。
Notable：無。

## Ownership shifts

單一時點快照（來源 `major_holders`，時間點未知）：

| 指標 | 數值 |
|---|---|
| 內部人持股比例（insidersPercentHeld） | 29.3% |
| 機構持股比例（institutionsPercentHeld） | 24.3% |
| 機構持股占流通股比例（institutionsFloatPercentHeld） | 34.4% |
| 機構家數（institutionsCount） | 123 |

機構持股趨勢：DATA_UNAVAILABLE（僅單一快照，無法判定增減）。內部人持股 29.3% 偏高，集中度屬於需留意的結構性因素，但缺乏交易紀錄無法判斷近期方向。

## Net sentiment score

- 分析師面：偏多（bullish）。12 家全數為 buy 或以上，無 hold / sell，且四個月來無下修。信心中等偏低，原因是樣本數少，且資料為快取，時點不明。
- 散戶面：DATA_UNAVAILABLE，無法評分。
- 內部人面：DATA_UNAVAILABLE，無法評分。
- 綜合：**偏多（bullish），信心低**。綜合分數主要來自分析師一方，其他三個構面皆無可用資料。

Divergence flag：**無法判定（no data）**。散戶傾向缺失，無法與分析師傾向比對。

## Data gaps and next steps

1. 核實 6515.TW 的公司名稱與交易所對應，確認 yf 與 WebSearch 結果是否指向同一標的。
2. 重新取得 Yahoo cookie/crumb 後，重跑 `insider` 與 `recommendations`，以確認內部人空陣列是否為真實零交易，並取得目標價資料。
3. 散戶面需另尋可存取來源（如 PTT 股票版、Dcard 或台灣財經論壇），目前搜尋未覆蓋。

SENTIMENT REPORT COMPLETE
