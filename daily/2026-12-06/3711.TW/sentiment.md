# Sentiment — 3711.TW (日月光投控) as of 2026-12-06

> 資料完整度：低。Reddit 與 StockTwits 無法取得，網路搜尋結果時間點混雜且多為 2026 年中以前的資料。以下結論可信度有限，應視為參考。

## Analyst consensus
19 buy / 0 hold / 0 sell（其中 strongBuy 6、buy 13）。
近四個月分布：當期 19 檔、前一期至前三期皆為 18 檔（strongBuy 6、buy 12），即最近一期新增 1 檔買進評級，沒有任何 hold 或 sell 評級出現。
評級歷史（yf recommendations）未列出個別升降評等事件，只能看到淨數量變化。
目標價：網路搜尋提到的目標價來源彼此不一致（例如 摩根士丹利 228 元、摩根士丹利與高盛 338 元與 350 元、分析師平均 727.53 元），日期跨越 2026 年 5 月至 7 月，無法確定當前共識目標價，本報告不採用。

## Retail social
- Reddit: 無法取得（r/wallstreetbets、r/stocks 的 public JSON 讀取失敗，回傳 Claude Code 無法連線 www.reddit.com）。無法判斷討論量與多空傾向。
- StockTwits / X: StockTwits API 無法解析（api.stocktwits.com 不在本次 session 允許網域內），跳過。X 與新聞搜尋未找到 2026 年 12 月的散戶討論內容，PTT 股票板也未取得可用內容。
- 搜尋到的媒體與評論多為法說會後的外資正面評論，不等同散戶情緒，不計入散戶傾向。
- Themes: 從搜尋結果可見的主題（非散戶原文，僅供方向參考）：先進封裝（advanced packaging）與 AI/HPC 需求帶動的成長敘事；產能（而非需求）被視為限制；技術面與估值判斷分歧。
- 散戶聲量相對一般水準：無法量化，標註為未知。

## Insider activity
Net 6mo: 無資料。yf insider 工具回傳空陣列，無法確認近 6 個月是否有董監事或高階主管的買進或賣出申報。這不代表沒有交易，只代表工具無資料。
補充：內部人持股比例約 24.5%（yf major_holders insidersPercentHeld），為相當高的集中度，但這是持股水準，不是交易訊號。

## Ownership shifts
- 機構持股比例約 34.3%（institutionsPercentHeld），以 float 計約 45.4%。
- 機構家數約 438 家（institutionsCount）。
- 本次工具只提供單一時點快照，無法判斷機構持股的趨勢方向（增加或減少）。需要季度 13F 或台股大股東持股資料才能判斷。

## Net sentiment score
Composite: bullish（信心：低）。
依據：分析師評級全為買進，且最近一期略為增加；內部人交易資料缺失，散戶社群資料全部缺失，無法與分析師端交叉驗證。機構持股比例不低，但缺乏趨勢資料。
Divergence flag: 無法判斷。散戶端沒有可用資料，因此無法確認散戶傾向是否與分析師傾向相反。

資料缺口清單（建議下次補充）：
1. Reddit 與 StockTwits 需要網路設定允許存取，或改用其他來源（例如 PTT 股票板的直接存取）。
2. 內部人交易資料需要改用台灣公開資訊觀測站（MOPS）的董監事持股申報。
3. 目標價需以 2026 年 12 月當月的券商報告為準，目前搜尋到的數字彼此不一致。

SENTIMENT REPORT COMPLETE
