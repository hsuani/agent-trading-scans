# Sentiment — ASML as of 2026-12-08

## Analyst consensus
41 家券商評級（yf rec_summary，0m 期）：7 Strong Buy / 31 Buy / 2 Hold / 1 Sell / 0 Strong Sell，即約 38 買進（93%）、2 持有（5%）、1 賣出（2%）。近 4 個月（-1m 至 -3m）計數幾乎不變，僅 -3m 時 Hold 由 3 變為 2，屬於小幅變動。

Recent moves：yf 工具只回傳彙總計數，沒有逐筆升降評等與目標價，因此無法確認 2026 年內的具體升降評等事件。WebSearch 找到的評等動態多為 2025 年舊聞，不能當作本期動態使用：
- 2025-09-05 UBS 由 Neutral 升 Buy（Chartmill 列示）
- 2025-06-26 Jefferies 由 Buy 降 Hold（Chartmill 列示）
- 2025-12 Bank of America 目標價上調，評等 Buy；Citi 上調目標價並維持 Buy；Bernstein 維持 Hold（均為 2025 年 12 月資料）

目標價：工具未提供。WebSearch 來源的共識目標價互相矛盾（TipRanks 平均約 $1,048，MarketScreener 平均約 983 EUR，StockAnalysis 平均 $970.60 但同頁價格與目標價明顯不一致），且多數為 2025 年底前後的快照，不採信為本期共識。

## Retail social
- Reddit（r/stocks、r/wallstreetbets 搜尋 ASML）：DATA_UNAVAILABLE。沙箱封鎖 reddit.com，無法取得貼文樣本與情緒傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（host 不在允許網域內）。
- X / 新聞媒體（WebSearch 替代）：近期（2026-12-03 至 12-05）報導以新聞與分析文章為主，未取得散戶貼文量。
  - 12-04 股價下跌約 3.3%，報導歸因於出口管制與監管審查疑慮；同時提及擬議中的 MATCH Act，可能限制部分 DUV 設備銷售與維修予中國。
  - 12-03 前一日股價上漲，市場對晶片資本支出與 foundry 投資樂觀。
  - 一篇 Motley Fool 轉載文章（經 Mitrade）討論是否仍值得持有，論點多聚焦於 ASML 為 AI 晶片所需 EUV 設備的唯一供應商。
  - Finimize 專題指出投資人意見分歧，但該頁無日期，無法確認時效。
- 散戶聲量：無法量化與歷史比較，標記為 DATA_UNAVAILABLE。

Themes（依新聞與分析文章歸納）：
1. 出口管制與 MATCH Act 對中國業務的衝擊（近期最主要的負面主題）
2. EUV 獨佔地位與 AI 晶片需求的長期順風（主要正面論點）
3. 代工廠資本支出回升帶動的訂單能見度
4. 荷蘭技術單位裁員 441 人（12-04 報導提及，屬營運面的負面雜訊）

## Insider activity
Net 6mo：yf insider 回傳空清單，無法判定是否確實無交易。因此不能確認為零交易，標記為 DATA_UNAVAILABLE。
Notable：無可引用的具名 CEO / CFO 或其他董監事交易紀錄。

## Ownership shifts
- 機構持股比例約 19.96%（institutionsPercentHeld），機構數 2,996 家；內部人持股約 0.009%（insidersPercentHeld）。
- 此為單一時點快照，工具未提供歷史序列，無法判斷集中度趨勢。
- 注意：ASML 為荷蘭上市、美國 ADR 掛牌（yf 所回傳的持股比例口徑可能與本地掛牌不同），解讀時需保留口徑差異。

## Net sentiment score
Composite：**bullish（信心度：中低）**

依據：
- 分析師端高度偏多（約 93% 買進評等），是本次最強的訊號。
- 近期新聞面偏正面基本面、負面為出口管制與監管的短期壓力，股價在 12-04 下跌反映此項風險。
- 散戶端與內部人端皆無可用資料，綜合分數主要依分析師端與新聞基調，缺少社群驗證，因此信心度降為中低。
- 分析師評等的時效性有限：評等計數可取得，但逐筆動態與目標價的最新狀態無法確認。

Divergence flag：**無法判定（no）**
- 缺少散戶情緒資料，無法確認散戶傾向是否與分析師相反。
- 新聞基調（基本面正面、出口管制短期負面）與分析師偏多並不衝突，不構成典型的背離訊號。

資料缺口摘要：Reddit、StockTwits、內部人交易（yf 空回傳）、逐筆評等升降與目標價（工具未提供）。
