# Sentiment — 6213.TW 聯茂 as of 2026-12-18

Reddit、StockTwits 無法取得，散戶面為缺口；內部人交易資料為空，無法確認 6 個月淨額。

## Analyst consensus
10 位分析師：8 buy（含 3 strong buy）/ 1 hold / 1 sell / 0 strong sell。rec_summary 與 recommendations 數字一致。
近 4 期趨勢：-3m 與 -2m 為 4 buy，-1m 起升為 5 buy（一檔評等上調至 buy），本月維持不變。
目標價：工具未回傳目標價資料，無法評估目標價調整。
個別升降評等事件：工具僅回傳彙總計數，無逐筆紀錄，無法列出具體券商動作。

## Retail social
- Reddit：無法取得。r/wallstreetbets 與 r/stocks 的 WebFetch 皆被拒（無法連線 www.reddit.com），本次無樣本貼文與多空比例。
- StockTwits：無法取得。api.stocktwits.com 無法解析（DNS 不在本 session 允許網域內），需於 session 網路設定中允許後才能重試。
- X / 新聞：WebSearch 得到的主要為財經媒體與個股資料站，未找到可量化的散戶多空比例。
  - 12 月 4 日：11 月財報文章。
  - 12 月 7 日：單日跌約 9.9%，結束連 5 日上漲（Goodinfo 快照）。
  - 12 月 11 日：分析文章描述股價跌停，儘管獲利與營收創高。
  - 公司揭露股票達集中交易市場「注意交易資訊」標準，發布財務業務重大訊息。
  - 來源日期不一致，部分頁面為舊快照（Yahoo 頁面標示 8 月），現價需以即時報價確認。
- 散戶傾向：無法判定（樣本不足）。
- 聲量：無法與歷史基準比較。
- 主要主題（來自新聞端，非散戶原文）：
  - 營收創高：11 月營收約 63.9 億 TWD（月增 5.9%，年增 113.2%），1–11 月累計約 487.2 億 TWD（年增 62.8%）。
  - 獲利與估值：文中提及 Q3 EPS 約 8.41 TWD，並質疑成長來自漲價還是產品升級。Goodinfo 快照 P/E 約 41、PBR 約 8.1，財報評分 36（均值 43）。
  - 題材：低軌衛星與 AI 高階材料定位被視為市場關注的主要驅動。
  - 風險：股價在獲利創高後急跌，並觸發注意交易。

## Insider activity
工具 insider 回傳空陣列，無可用的內部人交易紀錄。不可解讀為零交易，因資料來源可能不完整。
Net 6mo：無資料（不計入）。
Notable：無。
持股結構（major_holders）：內部人持股 37.6%；機構持股 9.7%（佔流通股 15.5%）；機構家數 59。僅為單一快照，無法判定機構集中度趨勢。

## Net sentiment score
- 分析師面：偏多（中高信心）。8/10 評等為買進，且近兩個月有上調。
- 散戶面：無法判定（資料缺口）。
- 價格與事件面（非情緒指標本身）：近期出現與基本面相反的急跌與注意交易，屬於需留意的負面市場訊號。
- 綜合：偏多（信心：中低）。分析師面偏多，但散戶面未取得，且價格走勢弱於評等，信號不一致。

Divergence flag：無法判定。散戶語氣缺資料，無法確認是否與分析師相反。若後續取得散戶數據，需特別比對「價格急跌 vs. 分析師買進」是否對應散戶恐慌或追價。

## 資料來源與限制
- yf 工具：recommendations、rec_summary、major_holders 成功；insider 回傳空值。Yahoo 與 twse、cnyes 因代理 403 無法直連，部分工具仍回傳快取資料。
- Reddit：WebFetch 拒絕連線。StockTwits：DNS 無法解析。
- WebSearch 來源：sinotrade.com.tw（StockWiki）、goodinfo.tw、finance.technews.tw（2026/12/04 iteq-6213 202611 財報）、tw.stock.yahoo.com（法人與融資頁，日期不明）。
- 金額單位：TWD，以億為單位；未與 B 混用。市值與 EPS × 股數的交叉驗算因缺股本資料，未完成。

SENTIMENT REPORT COMPLETE
