# Sentiment — AXTI as of 2026-12-28

## Analyst consensus
7 家券商：6 buy（含 2 strongBuy）/ 1 hold / 0 sell。
近三個月趨勢：buy 側由 4 家（1 strongBuy）增至 6 家（2 strongBuy），hold 維持 1 家，sell 始終為 0。
Recent moves：yf `recommendations` 只回傳各期彙總計數，未提供個別券商升降評等的日期與機構名稱，因此「具體 upgrade / downgrade」為 DATA_UNAVAILABLE。
目標價：二手來源（MarketBeat，12 月中）給出平均目標價 $71.50，評級「Moderate Buy」；Investing.com 兩個頁面的上行／下行數字互相矛盾，不採用。目標價無法由一手資料確認，標記為未驗證。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。兩個 search.json 端點在本次 session 回傳 Reddit 無法連線的錯誤，未取得貼文樣本與情緒傾向。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 解析失敗（DNS／網路政策封鎖），需在 session 網路設定允許該網域後才能重試。
- X／新聞聊天（WebSearch，12 月中前後的文章）：整體偏多基本面、偏空價格面。
  - 偏多：MarketBeat 引述「需求供不應求（demand outpacing supply）」，TIKR 指向 AI 資料中心對 InP 基板的需求。
  - 偏空：Benzinga 選擇權資料負面情緒多於正面；股價距 5 月高點大幅回檔（數篇文章稱約 73–78%，數字來源不一）。
  - 注意：多篇文章日期不明或陳舊，僅作方向參考。
- 聲量（mention volume）：無可靠的零售提及次數資料，標記為 DATA_UNAVAILABLE。
- serenity/serenity.json（@aleabitoreddit，Serenity）：AXTI 在近期推文中被提及 6 次，最後一次為 2026-12-23，彙總情緒為 bull（pos 3 / neg 0 / neu 3）。注意此為單一 KOL 而非零售整體。其 12-24 策略摘要表示續看 AXTI 為 InP 基板瓶頸廠，但 10-26 摘要指出 AXTI 漲價空間可能有上限，channel check 顯示 2026 Q2–Q4 漲幅遞減。serenity.json 的 tweets 陣列（30 筆）中沒有提及 AXTI 的原文，因此無法引用原文。
- 主要主題（Themes）：
  1. InP 基板／CW 雷射供應瓶頸，與 LITE、COHR 的長約供貨關係
  2. AI 資料中心與光通訊需求外溢
  3. 股價自高點回檔後的估值與漲價空間爭議
  4. 內部人持續減持

## Insider activity
Net 6mo（2026-06-28 至 2026-12-28）：$0 買入（公開市場）/ 約 $0.72M 賣出。
- 賣出明細（yf 資料）：
  - LeBlanc Leonard J（Director）：2026-08-07 賣 2,500 股，約 $0.22M；2026-08-17 賣 4,000 股，約 $0.38M
  - Chen Jesse（Director）：2026-12-15 賣 3,500 股，約 $0.11M
- 非市價交易（不計入淨買賣）：CEO Young Morris S 於 2026-12-11 贈與 1,046,469 股（Stock Gift）；2026-11-17 行使選擇權 10,526 股（Conversion，$0.10M 行權價值）。
- 6 個月窗口外的大額減持（僅供背景）：2026-06-02 CEO Young 以約 $112 賣出約 197,498 股，約 $22.3M；2026-06 Chen、Chang 亦有數百萬美元等級的賣出。
- 高階主管：CFO Fischer Gary L 最近一筆市價賣出在 2025-11-13（$1.03M）與 2025-11-06（$0.20M），6 個月窗口內無 CFO 賣出紀錄。
- 資料差異：WebSearch 的文章稱 Chen 於 12-11 賣 1,500 股、12-15 賣 2,000 股，與 yf 紀錄不符，本報告以 yf 為準。

## Ownership
- 機構持股 93.4%（float 口徑 97.3%），機構數 455 家。
- 內部人持股 4.0%。
- 歷史趨勢：major_holders 僅提供單一時點，無法判斷機構集中度的趨勢方向，標記為部分 DATA_UNAVAILABLE。

## Net sentiment score
Composite：**中性偏多（confidence：低）**
- 分析師面偏多（6/7 buy，無 sell，buy 家數近三個月增加）。
- 內部人面偏空（6 個月內約 $0.72M 賣出、零公開市場買入；CEO 主要以贈與與行權為主，市價賣出集中在 6 月與 3 月）。
- 零售面幾乎無資料（Reddit、StockTwits 不可用），無法評估零售傾向與聲量。
- 單一 KOL（serenity）偏多，但近期對漲價空間轉保守。
- 信心偏低的原因：零售資料缺漏，且目標價與價格數據來源互相矛盾。

Divergence flag：**無法判定（retail DATA_UNAVAILABLE）**。
可觀察的分歧是分析師（偏多）與內部人（市價減持）之間的差異，而非零售與分析師之間的差異。

SENTIMENT REPORT COMPLETE
