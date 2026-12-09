# Sentiment — 6274.TWO (台燿 Taiwan Union Technology) as of 2026-12-10

資料基準：yf 快取（prices/yf/6274.TWO.json，2026-12-09 20:34 UTC 更新）與 WebSearch 結果。Reddit、StockTwits、PTT 直連在本環境被封鎖，散戶情緒為 DATA_UNAVAILABLE。

## Analyst consensus

15 buy（strong buy 5 / buy 10）/ 0 hold / 0 sell（rec_summary，0m）；info 欄位顯示 numberOfAnalystOpinions = 16，相差 1 家，屬來源口徑差異。

| 指標 | 數值 | 備註 |
|---|---|---|
| 評級分布（0m） | 15 buy / 0 hold / 0 sell | strong buy 5、buy 10 |
| 評級分布（-1m、-2m） | 與 0m 相同 | 近兩個月分布未變 |
| 目標價 mean | 2,208.75 TWD | 來源：info 快取 |
| 目標價 high / low | 3,515 TWD / 1,150 TWD | 來源：info 快取 |
| 現價（快取） | 651.0 TWD（前收 693.0） | 52 週區間 398.5 – 1,920 TWD |
| 目標價相對現價 | 平均隱含約 +239% | 幅度極端，須視為資料時效或假設差異的警訊 |

Recent moves: 快取中的 recommendations 歷史與 rec_summary 完全相同，沒有逐筆升降評等紀錄，因此無法確認近期 upgrade/downgrade 事件。新聞面有外資上修 2026 至 2028 年獲利預估，並把目標價上調到 2,115 元（WebSearch，經濟日報/udn 轉述）。這筆是單一外資，與快取的 mean 目標價口徑不同，兩者不宜直接相比。

資料一致性注意：WebSearch 的 Investing.com 頁面（2026-12-07 日期）顯示現價 828 TWD、前收 173 TWD，與快取 651 TWD / 693 TWD 不符。前收 173 明顯是錯誤值，本報告以快取為準，未採用 828 這個價位。

## Retail social

- Reddit（wallstreetbets / stocks）：DATA_UNAVAILABLE（直連被封鎖，未能取得樣本與情緒）。
- StockTwits：DATA_UNAVAILABLE（未嘗試直連，依規則不重試被封鎖來源）。
- PTT 股版 / Dcard / Threads：WebSearch 未回傳任何討論串或網友貼文，只有新聞與法人報告。散戶聲量無法量化，buzz 量能標記為 DATA_UNAVAILABLE。
- X / 新聞 chatter：可見的文章以法人研究與新聞轉述為主，偏多。標題與內容對 ASIC 客戶與 800G/AI 伺服器需求的敘述正面，但這屬於媒體與法人觀點，不是散戶情緒。
- 本數據的代表性有限，不可視為「散戶偏多」或「散戶偏空」的證據。

Themes（來自新聞與法人文章，非散戶原文）：
- ASIC 客戶新平台 1 月起出貨並延續至第 4 季，帶動獲利預估上修。
- AI 資料中心與 400G/800G 交換器需求。
- M8 等級 CCL 通過主要 ASIC AI 伺服器客戶驗證。
- 產能由約 230 萬張（2025 年底）擴充至 2029 年 575 萬張；泰國廠第三季轉盈。
- 風險面：客製化產品認證到出貨需 8 至 12 個月；某 ASIC 客戶 2027 年出貨成長可能趨緩；CCL 族群股價同步劇烈波動。

基本面背景（WebSearch 轉述）：2026 年 11 月合併營收 64.11 億元，年增 111.9%；1 至 11 月累計營收 551.93 億元，年增 103.7%；第三季毛利率 36.9%，單季 EPS 12.88 元。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。insider 快取為空陣列 `[]`，無法區分「真的沒有交易」與「來源缺漏」，因此不寫為零。Insider 持股比例（major_holders 快取）約 12.3%，可作為背景，但無交易明細。

## Ownership shifts

- 機構持股比例（heldPercentInstitutions）：約 40.3%；機構持股相對流通股約 45.9%。
- 機構家數：137。
- inst_holders 快取為空，無法判斷 1 季或 2 季的增減趨勢，趨勢標記為 DATA_UNAVAILABLE。

## Net sentiment score

Composite: **bullish（信心：中低）**

- 分析師面：強烈偏多（15 buy / 0 hold / 0 sell，目標價 mean 遠高於快取現價）。近兩個月分布不變。
- 新聞與法人面：偏多，獲利預估上修，但單一外資與 CCL 族群波動提醒風險。
- 散戶面：DATA_UNAVAILABLE，無法計分。
- 內部人：DATA_UNAVAILABLE，無法計分。
- 信心偏低的原因：散戶與內部人兩個維度缺資料；目標價與現價差距過大，可能反映來源時效或口徑不一，不宜直接當成強訊號。

Divergence flag: **no（無法判定）**。散戶面缺資料，無法確認散戶傾向與分析師傾向是否相反。若日後取得散戶資料，應重新評估。

SENTIMENT REPORT COMPLETE
