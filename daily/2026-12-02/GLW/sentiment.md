# Sentiment — GLW (Corning Inc) as of 2026-12-02

資料說明：分析師評等與內部人交易來自 `pipeline/tools/yf` 快取資料；零售情緒來自 WebSearch 彙整（Reddit / StockTwits 直接存取依任務指示未嘗試，無 r/wallstreetbets 或 r/stocks 原始貼文）。所有資料時點皆在 2026-12-02 之前。

## Analyst consensus

| 評等 | 數量 | 說明 |
|---|---|---|
| Strong Buy | 1 | yf 當期 (0m) |
| Buy | 14 | yf 當期 (0m) |
| Hold | 4 | yf 當期 (0m) |
| Sell / Strong Sell | 0 / 0 | yf 當期 (0m) |

合計 19 家，約 79% 為買進評等（Strong Buy + Buy），無賣出評等。

近三個月趨勢（yf）：Buy 由 −3m 的 12 家、−2m 的 13 家、−1m 的 13 家，升至當期 14 家（含 Strong Buy 為 15）；Hold 在 4–5 家之間波動。評等結構穩定，未見集中降評。

注意：WebSearch 的 Barchart 摘要提到「14 家，9 Strong Buy / 5 Hold」，日期不明且數字與 yf 不符，本報告以 yf 為準。

近期評等與目標價變動（WebSearch 彙整，部分來源日期不明，數字彼此不一致）：
- JPMorgan（2026-04-16）：由 Overweight 降為 Neutral，目標價由 $115 調升至 $175。
- Truist（2026-08 前後）：由 Hold 升為 Buy，目標價 $175，理由為 Q2 核心營收年增 17%、核心 EPS 年增 30%。
- Mizuho（2026-07 末）：目標價由 $270 降至 $210。
- Oppenheimer（2026-07 末）：目標價由 $230 降至 $200，維持 Outperform。
- Barclays（2026-07 末）：目標價 $129（日期待確認）。
- Bernstein：首次覆蓋給予 Sector Perform，目標價 $140（日期不明）。
- Citi（2026-04）：維持 Buy，目標價 $170。
- 聚合平台共識目標價範圍約 $129–$270，平均值在 $176–$207 之間，來源之間差距大，不宜單一採用。

## Retail social

- Reddit：無法直接存取 r/wallstreetbets 與 r/stocks 搜尋結果（依任務指示）。SentiSense 的 Reddit 來源標示為 bearish（截至 2026-11-09 的 30 日視窗）；AltIndex 的 NLP 分析則描述 Reddit 討論偏正面。兩者方向不一致，無法以此判定 Reddit 傾向，標示為低信心。
- StockTwits / X：StockTwits 2026 年多篇報導顯示散戶情緒偏多。2026-05-06 因 NVIDIA 光連接合作案，情緒由中性轉為偏多，訊息量約增至三倍。報導標題例：「GLW Stock On Track For Record High ... Retail Eyes Another 20% Upside」（截取關鍵字，非原文全文）。Q3 財報後的報導亦描述散戶「Retail Bullishness」增強。當前（11 月底至 12 月初）訊息量未取得可靠數字。
- 聚合情緒分數：AltIndex 情緒 93/100（偏多），月度分數由 2026-03 的 74 升至 2026-06 的 89，最新顯示至 2026-08。SentiSense 近 30 日「slightly bullish」（2026-11-09）。TipRanks 部落客情緒約 92% 偏多，但主要來源為 Seeking Alpha 文章，屬於機構/專業端而非散戶。
- X / 新聞：未取得可靠的 X 貼文量化資料，僅以新聞標題判斷。
- 聲量相對基準：無可比較的歷史 mention count 數字。以 StockTwits 的「三倍」報導推估，NVIDIA 合作案後為高峰，目前聲量相對平常水準判定為「中等，未見異常放大」（低信心）。

Top 主題：
1. AI 光連接（optical connectivity）需求，光通訊營收年增約 44%（Q3 2026）。
2. NVIDIA 合作案與 AI 資料中心供應鏈定位。
3. Q3 2026 EPS $0.91 優於預期 $0.89，財報後目標價上修的報導。
4. 估值與股價波動疑慮：9 月底股價下跌報導、AI 風險降評觀點（Seeking Alpha 標題 "Not Worth The AI Risk"，日期待確認）。
5. 股價區間不確定性：52 週區間寬（約 $80–$272），散戶討論中出現高低價不一致的數字。

## Insider activity

Net 6mo（2026-06-02 至 2026-12-02）：$0 買進（無公開市場買入），$22.1M 賣出（3 筆）。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-06-09 | Wendell P. Weeks | CEO | 賣出 @ $186.46（同日行權 100,000 股 @ $27.03） | 100,000 | 18.6 |
| 2026-08-28 | Lewis A. Steverson | Officer | 賣出 @ $151.29 | 13,100 | 2.0 |
| 2026-09-04 | Michelle L. Gullo | Officer | 賣出 @ $152.29 | 9,874 | 1.5 |

Notable：
- CEO 6 月的 100,000 股出售為 6mo 內最大單筆，屬行權後賣出（exercise-and-sell），行權金額約 $2.7M 未計入賣出總額。
- 6mo 窗口外（2026-05-06 至 05-22）有集中賣出：約 11 筆、合計約 $35.4M（價格 $184–$208），涉及 CFO、COO、CTO、General Counsel 與多位 Officer，屬歷史背景。
- 2026-09-04 之後無內部人交易紀錄（至 2026-12-02）。
- 持股：內部人持股 8.1%（yf major_holders）。

## Ownership shifts

- 機構持股（占流通股）73.0%，占 float 79.4%，機構數 3,001 家（yf 快照）。
- yf 僅提供單一時點快照，無法判斷 6–12 個月的集中度趨勢，此項標示為資料不足。
- 內部人持股 8.1% 屬中等，無大股東異動資訊。

## Net sentiment score

- 分析師端：偏多（15 買 / 4 持有 / 0 賣，評等結構穩定）。
- 零售端：偏多（AltIndex 93、SentiSense slightly bullish、StockTwits 報導偏多），但來源為聚合分數，缺乏 Reddit 原文與當前聲量數字。
- 內部人端：偏空訊號（6mo 無買入、$22.1M 賣出，含 CEO 大額出售）。屬常見的行權後減持，不必然代表基本面看法轉弱，但不應忽略。

Composite：**偏多（bullish），信心中等偏低**。分析師與零售同向偏多，內部人為中性偏空。信心受限於：(a) 股價資料來源不一致（見下），(b) Reddit 與 X 無直接資料，(c) 零售分數多為聚合商估算。

股價資料不一致警示：WebSearch 中 investing.com 顯示 2026-11-21 股價約 $94.38（前收 $105.97），StockTwits 頁面顯示 $154.06（日期不明），內部人交易價格集中在 $150–$208。三者無法在同一時點對齊，本報告未採用任何單一股價做估值判斷，需由 pipeline 價格資料確認 2026-12-02 收盤價。

Divergence flag：**否**（零售與分析師同向偏多）。內部人賣出與分析師/零售方向相反，建議後續環節留意此項，但依規則不視為零售與分析師背離。

SENTIMENT REPORT COMPLETE
