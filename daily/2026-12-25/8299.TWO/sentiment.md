# Sentiment — 8299.TWO (群聯) as of 2026-12-25

資料完整度: 分析師資料可用; 散戶社群 (Reddit / StockTwits) 本次未蒐集; 內部人交易工具回傳空陣列; 散戶與新聞面為低可信度。

## Analyst consensus
目前 (rec_summary 0m): 11 buy (含 strongBuy 4) / 0 hold / 2 sell (strongSell 0)，共 13 家。
- 與 -2m 相比: 持有 (hold) 由 1 降至 0，賣出 (sell) 由 1 升至 2，買進維持 11 家。
- 近期評等變化: yf recommendations 只提供彙總計數，無個別券商升降評紀錄，無法列出具體 upgrade / downgrade。
- 目標價: 工具未提供，DATA_UNAVAILABLE。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 本次不蒐集。原因: 本次任務限定不對金融類頁面使用 WebFetch，故未呼叫 Reddit JSON 端點。聲量與傾向: DATA_UNAVAILABLE。
- StockTwits: 同上未蒐集，DATA_UNAVAILABLE。
- X / 新聞搜尋 (WebSearch): 搜尋結果未出現 2026-12-25 當日的情緒資料，僅有過往快照:
  - 2025-12: 外資連續多日賣超、投信連續買超; 當月營收約 87.1 億 TWD (約 +93% YoY)。
  - 2026-01: 股價約 1,905 TWD，本益比 63.71，同業平均約 98.14。
  - 2026-07: 記憶體族群重挫，7/17 部分個股跌停，7/21 群聯收漲 6.92%。
  - 2026-08: 公司受邀出席 2Q26 法說會 (8/13)。
  以上皆為數月前資料，僅作背景，不代表目前散戶情緒。
- 聲量相對基準: DATA_UNAVAILABLE (無社群樣本)。
- 傾向: 無法判定 (無當期樣本)。
- 主題: 無法從當期樣本歸納。過往新聞主軸為記憶體景氣循環與股價對族群事件的敏感度。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列 `[]`，無法區分「無交易」與「資料缺漏」，因此不以 $0 計。
- 參考 (非交易資料): 內部人持股比例 15.83%。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 15.83%
- 機構持股 (institutionsPercentHeld): 22.66%; 占浮動股比 (institutionsFloatPercentHeld): 26.92%
- 機構家數 (institutionsCount): 185
- 趨勢: 工具僅回傳單一時點快照，無法判定增減方向，趨勢 DATA_UNAVAILABLE。

## Net sentiment score
Composite: 偏多 (analyst 端) / 散戶與內部人端無資料 → 綜合為 **中性偏多，信心低**。
- 分析師端偏多: 11/13 買進，持有與賣出家數近 3 個月略有上升 (賣出由 1 增至 2)，屬輕微分歧，但整體仍偏多。
- 散戶端: 無當期樣本。
- 內部人端: 無交易資料。

Divergence flag: 無法判定 — 散戶傾向缺失，無法與分析師傾向比較。

SENTIMENT REPORT COMPLETE
