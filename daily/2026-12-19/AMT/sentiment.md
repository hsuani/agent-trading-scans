# Sentiment — AMT as of 2026-12-19

資料說明：yf 工具對 Yahoo 端點連線遭代理 403，全部回退至快取（屬預期情況）。快取的 rating 快照未附日期，無法精確定位。Reddit 與 StockTwits 直接抓取未執行，改以 WebSearch 取得間接訊號，樣本薄弱，信心低。

## Analyst consensus

目前 rating 快照（yf 快取，26 位分析師）：Strong Buy 7 / Buy 16 / Hold 3 / Sell 0 / Strong Sell 0，即 23 buy-side、3 hold、0 sell。過去三個月快照（-1m 至 -3m）：buy-side 由 22 增至 23，hold 維持 3，sell 維持 0。

| 項目 | 數值 | 來源 / 備註 |
|---|---|---|
| Rating 分布（yf 快取） | 7 SB / 16 B / 3 H / 0 S / 0 SS | yf recommendations / rec_summary，無日期 |
| Barchart 摘要 | 22 位：14 Strong Buy、1 Moderate Buy、7 Hold | WebSearch，日期不明，與 yf 分布不一致 |
| 目標價區間 | 約 $188 – $260 | Investing.com 快照，日期不明 |
| Mizuho | Neutral 升 Outperform，目標 $189 → $205 | WebSearch，升評日期 DATA_UNAVAILABLE |
| RBC | Hold，目標 $195 | 2026-04-30 維持評等 |
| Goldman | Buy，目標 $215 | WebSearch，日期不明 |
| 11 家目標中位數 | $220 | Quiver（AI 摘要），僅供參考 |
| 近期股價 | 收盤 $190.64（2026-12-10） | Fox Business 報價頁摘要 |

Recent moves：Mizuho 升評為唯一明確的近期評等變動；yf 未回傳逐家升降評歷史，逐筆升降評清單 DATA_UNAVAILABLE。分析師端整體偏多，hold 家數穩定，未見 sell 評等。Barchart 稱共識較一個月前轉趨保守，與 yf 快取的 buy-side 增加方向不一致，需以即時來源確認。

## Retail social

- **Reddit (r/wallstreetbets、r/stocks)**：直接搜尋 JSON 端點未執行（依規則改用 WebSearch），WebSearch 未找到可讀的 AMT 相關討論串，r/wallstreetbets 與 r/stocks 的 AMT 原始貼文 DATA_UNAVAILABLE。間接訊號：Autobound 記錄 Reddit 提及 22 次（近 7 日，較前 7 日 +69%），confidence 低、日期範圍不明。Quiver Quantitative 的 AI 摘要描述語氣「謹慎偏多」，主要圍繞塔台出售議題，屬二手訊號。Tilt：偏中性。
- **StockTwits / X**：StockTwits 即時 sentiment 頁面未能取得 2026 數據（soft-fail）。2025 年文章顯示 retail sentiment 曾由 bearish 轉 neutral，再於 2025-07 轉 bullish。AltIndex 顯示 StockTwits 訂閱者約 6,871 人，三個月持平（+0.6%），代表關注度穩定但無方向資訊。Benzinga 選擇權資料顯示 2026 年中 AMT 選擇權交易負面情緒多於正面。X 端 DATA_UNAVAILABLE。
- **Seeking Alpha 留言（日期約 2026-04）**：觀點分歧，有人認為塔台 REIT 今年落後，另有人把 AMT 與 CCI 下跌歸因於利率壓力。該頁面時效偏舊。
- **Tilt 整體**：mixed，偏中性至略偏空。多方論點與空方論點各有樣本，但無一有足夠規模。

Top recurring themes：
1. 利率敏感度：多數負面留言將股價壓力歸因於利率與 REIT 估值。
2. Data center 與 AI 題材：分析師與部分 retail 將其視為成長選項，被描述為「被低估」。
3. EchoStar 合約爭議已解決：據報導移除 2026 年展望中約 2% 合併物業收入與約 4% 美加物業收入的不確定性。
4. 防禦性定位：部分評論將 AMT 視為 AI 類股回調時的防禦標的。
5. 股價相對目標價的空間：多數目標價高於現價，成為多方引述重點。

## Insider activity

Net 6mo（2026-06-19 至 2026-12-19）：約 $0.50M 買入、約 $1.32M 賣出，淨賣出約 $0.82M。

| 日期 | 人員 | 職位 | 交易 | 股數 | 金額（$M） |
|---|---|---|---|---|---|
| 2026-08-21 | Rajesh Kalathur | Director | 公開市場買入 @ $177.00 | 2,829 | 0.50（買） |
| 2026-07-29 | Robert Joseph Meyer Jr. | Officer | 賣出 @ $178.89 | 5,000 | 0.89（賣） |
| 2026-07-29 | Ruth T. Dowling | General Counsel | 賣出 @ $169.54–174.96 | 1,791 | 0.31（賣） |
| 2026-10-30 | Juan Hernandez Font | Officer | 賣出 @ $189.63 | 592 | 0.11（賣） |

Notable：
- 唯一公開市場買入來自獨立董事 Kalathur，金額約 $0.50M。
- 賣出集中於 7 月底與 10 月底，皆為非 CEO / CFO 的高管。
- CEO Steven Vondran、CFO Rodney Smith、COO Eugene Noel 在 6 個月窗口內無公開市場交易。
- 窗口外參考：2026-03 CEO 賣出約 $6.31M（含衍生性證券轉換）、COO 賣出約 $7.87M、CFO 2026-02 賣出約 $6.60M。這些發生於 3 月與 2 月，不計入 6 個月淨額，但需注意此前的大額賣壓。
- 資料最新僅到 2026-10-30，2026-11 至 12 月的 Form 4 是否已揭露 DATA_UNAVAILABLE（可能為快取延遲）。
- 股票獎勵（Stock Award / Grant）與股票贈與未計入淨額。

## Ownership shifts

- 機構持股比例：98.0%（float 口徑 98.1%）
- 機構家數：2,421
- 內部人持股比例：0.1%
- 對沖基金：Insider Monkey 報導 73 檔組合持有 AMT，高於前一期 70 檔（報導期別標示為 Q1，年份未經二次確認）
- 持股比例時間序列：DATA_UNAVAILABLE，無法判斷機構集中度趨勢是增加或減少

## Net sentiment score

Composite：**neutral（信心：低）**

- 分析師端：偏多。23 / 26 buy-side，零 sell，目標價中位數高於現價。
- 內部人端：偏空。6 個月淨賣出約 $0.82M，賣出者多為非 CEO / CFO；唯一買入為董事。
- 散戶端：中性偏空至 mixed。Reddit 與 StockTwits 可得數據薄弱；選擇權情緒偏負面；Autobound 提及量上升但 confidence 低。
- 機構端：持股高度集中且家數穩定，對沖基金組合數微增。

Divergence flag：**是（部分）**。分析師與選擇權情緒方向相反，且 retail 數據過於稀薄，無法確認 retail 的明確傾向。此背離具參考價值，但因樣本不足，判讀信心低。

資料缺口摘要：
- yf 逐家升降評歷史：DATA_UNAVAILABLE
- Reddit 原始貼文與 WSB 提及數：DATA_UNAVAILABLE（僅有間接訊號）
- StockTwits 2026 即時 sentiment：DATA_UNAVAILABLE
- X 情緒：DATA_UNAVAILABLE
- 機構持股時間序列：DATA_UNAVAILABLE
- Insider Form 4 於 2026-11 至 12 月：DATA_UNAVAILABLE

SENTIMENT REPORT COMPLETE
