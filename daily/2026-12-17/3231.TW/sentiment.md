# Sentiment — 3231.TW (緯創) as of 2026-12-17

資料品質註記: 本次 Reddit 與 StockTwits 無法取得 (Reddit WebFetch 被擋; api.stocktwits.com DNS 解析失敗, 需在 session 網路設定中開放)。yfinance 的分析師彙總與股東資料為工具回傳的快照, 沒有明確時間戳記; WebSearch 找到的目標價與股價多為 2026 年 7 月至 9 月資料, 沒有 2026 年 12 月的可驗證來源。以下結論的可信度因此偏低。

## Analyst consensus

16 家券商中 **BUY 16 / HOLD 0 / SELL 0**, 買進比例 **100% (BUY 16/16)**, 其中 Strong Buy 5 家、Buy 11 家。近 3 個月彙總結構: 3 個月前為 Strong Buy 6 / Buy 11, 目前 Strong Buy 5 / Buy 11, 總家數不變, 代表 Strong Buy 階級有一家下調或停止評等, 但 BUY 總數未變。

平均目標價 (TWD, 來源分歧, 日期不一):

| 來源 | 家數 | 平均目標價 (TWD) | 高 / 低 (TWD) | 日期 |
|---|---|---|---|---|
| 投資人網站 A (Investing.com) | 17 | 264.47 | DATA_UNAVAILABLE | 約 2026-09-08 |
| TradingView 預估 | DATA_UNAVAILABLE | 285.38 | 400 / 230 | 2026 年中後 (日期不明) |
| 第三方頁面 (泰文) | 15 | 254 | 400 / 165 | 日期不明 |
| 投資人網站 B | 16 | 222.43 (14 Buy, 2 Hold) | DATA_UNAVAILABLE | 日期不明 |

目標價範圍約 222 至 285 TWD, 中位數落在約 254 TWD 附近, 不同來源之間差異大。2026 年 8 月 5 日的券商動作 (WebSearch 轉述): 富邦目標價由 203 上修至 280 TWD (買進); 凱基上修至 300 TWD; 統一上修至 253 TWD (買進, 10 倍本益比); 瑞銀 7 月上修至 225 TWD。摩根士丹利 1 月維持 215 TWD (加碼)。以上為 8 月前後的動作, 2026 年 12 月的目標價變動為 DATA_UNAVAILABLE。

歷史評等變動 (逐家升降評紀錄): DATA_UNAVAILABLE。yf recommendations 工具只回傳彙總次數, 沒有逐家券商的升降評明細。

## Retail social

- Reddit: DATA_UNAVAILABLE (WebFetch 無法連線 www.reddit.com/r/wallstreetbets 與 r/stocks)。
- StockTwits: DATA_UNAVAILABLE (api.stocktwits.com 網域未允許)。
- PTT / Dcard / X: WebSearch 找不到 2026 年 12 月的討論串。能找到的是 2026 年 7 月的《今周刊》轉載評論, 作者從 145 TWD 開始建倉並認為緯創被低估, 同時提到每股現金股利 5.5 元、7/8 除息、股價 158 TWD 是否為除息前追價的疑慮。另一篇舊 PTT 文章 (2025) 則提到毛利率偏低的擔憂。
- 聲量 (mention count): DATA_UNAVAILABLE。無法取得可比較的提及次數基準。
- 語氣傾向: **偏多但證據薄弱**。能找到的近期個人觀點以 AI 伺服器題材與 EPS 改善為主, 語氣偏正面; 但樣本只有少數評論文章, 不是系統性的社群調查。
- 主要主題 (依可見來源):
  1. AI 伺服器業務成長與 EPS 上修 (正面)
  2. 毛利率偏低的長期疑慮 (負面, 但被視為已改善)
  3. 除息前後的追價與短線回檔風險 (中性)
- 引述 (≤15 字, 來自 WebSearch 轉述, 非原文直接引用): 「研究之後, 我認為緯創被低估了」 (2026 年 7 月評論)。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。yf insider 工具回傳空陣列, 無法區分「過去 6 個月無內部人交易」與「資料缺漏」, 因此不寫成淨買或淨賣。
- 買方 / 賣方身分 (CEO/CFO 或其他): DATA_UNAVAILABLE
- 股東結構中內部人持股: 4.77% (yf major_holders, insidersPercentHeld)

## Ownership shifts

- 機構持股比例: 34.32% (institutionsPercentHeld); 流通股口徑 36.04% (institutionsFloatPercentHeld)
- 機構家數: 260 家 (institutionsCount)
- 趨勢 (季度或年度變化): DATA_UNAVAILABLE。yf 只回傳目前快照, 沒有歷史比較。
- 前十大機構名單: DATA_UNAVAILABLE (inst_holders 回傳空陣列)。

## Net sentiment score

- **分析師面: 偏多 (bullish), 信心中等。** 16 家全數 BUY, 方向一致性高; 但目標價來源分歧, 且資料日期不是 2026 年 12 月, 信心受限。
- **散戶面: 偏多但證據不足 (low confidence)。** 只有少數 PTT 或新聞評論可用, 沒有 Reddit、StockTwits、聲量數據。
- **內部人面: 無法判定 (DATA_UNAVAILABLE)。**
- **機構面: 無趨勢資料, 無法判定方向。**
- **綜合: 偏多, 信心低至中。** 主要依據是分析師一致買進與可見的正面散戶評論; 內部人與機構趨勢缺資料, 不應視為正面確認。

Divergence flag: **否 (不成立), 但無法確認**。可見散戶語氣與分析師面同向偏多, 沒有出現散戶與分析師方向相反的證據。由於 Reddit、StockTwits 與 PTT 近期資料缺失, 此結論不能視為已排除背離。

資料缺口清單:
- Reddit / StockTwits: 無法取得 (網路限制)
- 2026 年 12 月的目標價與評等: 未取得
- 內部人 6 個月淨買賣: 工具回傳空值
- 機構持股趨勢與前十大機構: 未取得
- 聲量基準與提及次數: 未取得
- 逐家券商升降評紀錄: 未取得

SENTIMENT REPORT COMPLETE
