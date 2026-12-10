# Sentiment — CRWD as of 2026-12-11

註：資料來源為 `pipeline/tools/yf` 的快取（Yahoo 直連被擋，cache 為正常狀態）與當日 WebSearch 結果。Reddit 與 StockTwits 直連遭 proxy 封鎖，改用 WebSearch 間接取得。

## Analyst consensus
目前 49 位分析師：39 buy（strongBuy 8 + buy 31）/ 9 hold / 1 sell（strongSell 1，無 sell）。
三個月前為 39 buy / 12 hold / 1 strongSell，買進評等持平，hold 減少 3 家，評等整體往正向靠攏。
Recent moves: 資料僅提供彙總計數，無個別升降評事件清單，無法逐筆列出上下調評。WebSearch 顯示 12/7 前後有多家上調目標價，主題為後量子加密與 Zscaler 整合。
Caveat: 某 Quiver 摘要提到「median target $505」，與目前股價區間（約 245–275 USD）明顯不符，判定為 AI 摘要錯誤，本報告不採用。目標價中位數 DATA_UNAVAILABLE。

## Retail social
- Reddit: 直連封鎖（DATA_UNAVAILABLE 為直接抓取）。WebSearch 找到一則 AOL 轉載的 r/wallstreetbets 討論，指稱 CRWD 與 NET 約 10% 下跌來自 Anthropic 程式碼審查工具的消息，約 1,200 upvotes / 241 comments，但文章日期不明，僅能當作參考。另有 2024 年 7 月的舊 WSB 帖子，主張估值過高，已過期，不納入判斷。
- StockTwits / X: StockTwits 直連封鎖。WebSearch 摘要指 12/7 前後情緒大致落在 neutral，媒體面偏正向。
- 聲量：無法量化提及次數，定性判斷為中等偏高（近期多篇財經文章與目標價新聞），但缺乏基準對照，標示為低信心。
- 代表性觀點（摘自媒體標題，非社群原文）：「Wall Street turns bullish」指向目標價上修；另一類「Time to Start Taking Profits?」代表估值疑慮。
- Tilt: 整體 mixed 偏正向。多頭敘事為 AI 安全與後量子加密、Zscaler 整合；空頭敘事集中於估值（年初至今約翻倍）、net new ARR 減速、保守指引。
- Themes: (1) 估值過熱與獲利了結；(2) Zscaler 整合與反壟斷/外國監管審查風險；(3) AI 安全需求；(4) 12/3–12/4 財報後的股價震盪與淨新增 ARR 減速疑慮。
- 注意：WebSearch 的價格數字彼此不一致（246–287 USD 區間的歷史高點說法不同），本報告不採用具體價位。

## Insider activity
Net 6mo（2026-06-10 至 12-07，yf insider 快取）：$0 buys、約 $438.7M sells（94 筆市場交易；另 17 筆為 award/gift，不計入）。
- CEO George Robert Kurtz：約 $303.1M，佔賣出 69%，近期幾乎每週 2–3 次固定股數（多為 20,000 股）賣出，12/7 價位 244.92–273.38 USD。
- Director Sameer K. Gandhi：多筆賣出（如 10/1 約 $14.3M），12/1 約 $3.3M。
- Director Roxanne Schuh Austin：9/14 約 $11.9M。Director Gerhard Watzinger：9/16 約 $28.6M。
- CFO Burt W. Podbere：賣出（9/21 約 $8.1M，11/2 約 $1.9M）。President Michael Sentonas：9/21 約 $11.6M。Officer Anurag Saha：多筆賣出。
- 無任何公開市場買進紀錄。
- 解讀：賣出規模大、高階主管廣泛參與，且無買進，偏空信號。但 CEO 固定股數的交易節奏，較像 10b5-1 計畫或分散執行，無法從資料確認，需標示為不確定。

## Ownership
機構持股 77.96%（流通股比 79.02%），機構數 3,529 家，內部人持股 1.34%。
趨勢（季度間變化）：DATA_UNAVAILABLE（快取只提供現況快照）。

## Net sentiment score
Composite: neutral（信心中等）。
- 分析師面：偏多（39/49 買進，hold 減少）。
- 內部人面：偏空（市場賣出 $438.7M，零買進）。
- 散戶面：neutral 偏多，資料薄弱，Reddit 與 StockTwits 無法直接取得。
- 權衡：分析師正向與內部人大量賣出並存，散戶情緒不明確，整體落在中性。

Divergence flag: 部分分歧。散戶並未明顯與分析師反向（兩者都不偏空），但內部人賣出與分析師買進方向相反，是需留意的訊號。散戶資料不足，此判斷信心偏低。

Sources:
- [StockTwits: CRWD price target hikes](https://stocktwits.com/news-articles/markets/equity/crwd-stock-gets-price-target-hikes-as-wall-street-turns-bullish-on-shift-to-post-quantum-encryption-zscaler-integration/cN5W8UHR9MM)
- [Motley Fool: Why CrowdStrike stock rallied on Tuesday](https://fool.com/investing/2026/12/08/why-crowdstrike-stock-rallied-on-tuesday)
- [247wallst: CrowdStrike up 100% this year](https://247wallst.com/investing/2026/12/01/crowdstrike-stock-is-up-100-this-year-time-to-start-taking-profits/)
- [Weiss Ratings: CRWD down 5.8%](https://weissratings.com/en/instant-news-alerts/crowdstrike-holdings-inc-crwd-down-5-8-time-to-bow-out-gracefully)
- [AOL: Wall Street gives CrowdStrike 40% upside](https://www.aol.com/articles/wall-street-gives-crowdstrike-40-230745547.html)

SENTIMENT REPORT COMPLETE
