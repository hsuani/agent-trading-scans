# Sentiment — 2356.TW (英業達 Inventec) as of 2026-12-11

> 資料完整度警示：Yahoo Finance cookie/crumb 取得失敗且多個 host 被代理阻擋（403），Reddit、StockTwits 無法連線，insider 查詢回傳空陣列。以下大部分為分析師評等快照，且其日期多落在 2026 年 8 月前後，並非 12 月當日資料。

## Analyst consensus
yf rec_summary（目前期）：3 buy（strongBuy 2 + buy 1）/ 7 hold / 0 sell，共 10 家。近 4 個月分布完全相同（-1m 至 -3m 皆為 3 / 7 / 0），代表期間內無可見的評等變動，或資料為凍結快照。

Recent moves：
- yf recommendations 歷史欄位只回傳彙總計數，沒有個別券商的升降級紀錄，無法確認近期 upgrade / downgrade。
- 搜尋摘要（來源可信度低，需人工核對）：Macquarie 於 2026-08-13 升評為 Hold、目標價 63 元。另一頁面顯示 Investing.com 2026-08-03 股價 62.30 元、12 個月平均目標價 56.00 元，評級共識「中立」（3 買 / 5 持有 / 1 賣）。
- FactSet 共識引述：2026 年 EPS 中位數上修至 3.17 元，目標價約 55 元。
- 2025 年底個別券商：外資維持中立，目標價 48.6 → 49 元；國內 ODM 報告持有、目標價 47 元；元大投顧持有-超越同業。
- 目標價區間（TWD，依快照）：約 36 至 60 元（舊快照）；另有 63 元（Macquarie）。平均目標價散見於 46.75 至 56 元，依來源與日期不同。
- 有一筆 JPMorgan 目標價 135,000 元的資料明顯錯誤，已剔除。

Technical signal（搜尋摘要，日期不明）：部分頁面顯示日線 Strong Sell、賣出訊號多於買進訊號，但與 2026-08 之後的基本面評等不一致，僅供參考。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 回傳 "unable to fetch from www.reddit.com"，無樣本、無 tilt 判斷。
- StockTwits：無法取得。api.stocktwits.com DNS 解析失敗（host 不在允許網域內），需在 session 網路設定中允許後再試。
- X / 新聞 chatter：WebSearch 未找到 2026 年 12 月的散戶討論或社群貼文，搜尋結果以 investing.com 等評等頁面為主，不算散戶情緒。
- 未找到 PTT、Dcard 等台灣散戶論壇的可用資料，本次未涵蓋。
- Buzz 量：無法量化，定性判斷為資料不足（無法與平常水準比較）。
- Retail tilt：無法判定（bullish / bearish / mixed 皆無足夠樣本）。
- Themes：無可靠主題可列。依財報與評等摘要的文字脈絡，市場討論可能集中在伺服器（AI 伺服器）布局與獲利能見度，但這是推論，未有直接社群樣本支持。

## Insider activity
Net 6mo：無法確認。yf insider 回傳空陣列，無法區分「無交易」與「查詢失敗」（同次執行中 Yahoo 連線已有大量 403）。在確認前不應解讀為零內部人交易。
Notable：無。

Ownership（yf major_holders）：
- 內部人持股 28.54%
- 機構持股 24.79%（流通股中佔 34.69%）
- 機構家數 166

持股集中度高（內部人 + 機構合計約 53%，部分重疊需保留），但本次無法取得機構持股的趨勢比較（僅單一快照）。

## Net sentiment score
Composite: neutral（信心：低）

依據：分析師端偏中性（3 買 / 7 持有 / 0 賣，且無近期評等變動紀錄），目標價多落在 50 多元，接近或略低於 2026-08 的參考股價。散戶端與 insider 端皆無有效資料，因此綜合評分只能落在中性，且信心低。

Divergence flag: no（無法判定）。散戶端無樣本，無法與分析師 tilt 做對照。待 Reddit、StockTwits 或台灣論壇資料補上後再重新判斷。

## Data gaps / 後續建議
1. 允許 api.stocktwits.com 與 Reddit 連線後重跑 retail 段落。
2. Yahoo 相關 host（fc.yahoo.com、query2.finance.yahoo.com、guce.yahoo.com）被阻擋，insider 與 recommendations 需確認是否為真實空值。
3. 取得 2026-12 當月的券商評等變動（投資網站或券商報告），替換目前以 8 月前後為主的快照。

SENTIMENT REPORT COMPLETE
