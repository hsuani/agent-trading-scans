# Sentiment — 3260.TW（威剛 ADATA）as of 2026-12-18

**資料狀態：不完整，無法形成可靠的綜合情緒分數。** 主要來源大多無法取得，以下結論僅依據少量網路搜尋摘要，且來源之間數字互相矛盾。

## 資料來源狀態
- Yahoo 系列工具（rec_summary、recommendations、insider、major_holders）：回傳空陣列。代理伺服器拒絕 query1/query2.finance.yahoo.com、fc.yahoo.com、guce.yahoo.com（HTTP 403），無 crumb 無法取資料。
- Reddit（r/wallstreetbets、r/stocks）：WebFetch 被拒（無法存取 www.reddit.com），無貼文樣本。
- StockTwits：api.stocktwits.com 無法解析（DNS ENOTFOUND），需在 session 網路設定中允許該網域後才能重試。
- 中文來源（cnyes）同樣被代理拒絕。
- 代碼提醒：威剛在櫃買中心（TPEx）上市，Yahoo 代碼通常為 3260.TWO，而非 3260.TW。下次呼叫 yf 工具建議改用 3260.TWO 重試，這可能是空資料的原因之一。

## Analyst consensus
- 分析師分佈：無法從 rec_summary 取得 N 買 / N 持有 / N 賣。搜尋摘要僅顯示單一分析師買進評級（12 個月目標價約 455 元，約 2026-07 資料）。
- 近期調整（可得資訊）：
  - 2026-05：某官股金控旗下投顧給予「買進」，目標價 556 元，預估 2026 EPS 約 138.97 元，認為明年仍缺貨、維持賣方市場。
  - 2025-11：某券商由 BUY 下調為 Trading BUY，目標價由 297.5 元降至 200 元（已過時）。
- 目標價跨度 200 元至 556 元，且多數資料早於 12 月，不能視為當前共識。

## Retail social
- Reddit：無法取得。
- StockTwits / X：StockTwits 無法取得；X 無可靠資料。
- 搜尋結果未見 2026-12 的散戶討論樣本，無法判斷聲量相對常態的高低。
- 主題（僅依新聞與研究摘要推斷，非散戶貼文）：記憶體超級週期是否延續、庫存與報價走勢、缺貨週期能否延長、庫藏股 4000 張。
- Tilt：無法判定，資料不足。

## Insider activity
無資料（Yahoo insider 工具失敗）。6 個月淨買賣金額、CEO/CFO 交易均無法確認。

## Ownership shifts
- 搜尋摘要（Fintel）顯示約 35 家機構持有，近三個月機構持股數增加約 5.37%，至約 19,971K 股。此為第三方摘要，未經 major_holders 工具核實，且日期不明。

## 股價數字矛盾（僅供參考，不可直接採用）
- 不同網站顯示 77.0、92.4、366.5、400.5 元，來源日期不一，無法判定當前股價。
- 因此無法可靠計算目標價上行或下行空間，也不應據此推論估值。
- 金額單位：本報告未取得市值或營收，故無億元或 B/M 換算；所有價格為每股 TWD。

## Net sentiment score
- Composite: **無法判定（資料不足，信心低）**。
- 分析師面（有限）：偏多。僅有 1 家可得評級（買進），加上 2026-05 的買進報告；但 2025-11 曾有下調，評級並不一致。
- 散戶面：無資料。
- Divergence flag: **無法判定**。無法比較散戶與分析師傾向。

## 建議補充
1. 以 3260.TWO 重試 yf 的 rec_summary、recommendations、insider、major_holders。
2. 請使用者在 session 網路設定中允許 api.stocktwits.com、reddit 相關網域與 Yahoo 網域，以取得 Reddit 與 StockTwits 資料。
3. 補查台灣公開資訊觀測站（MOPS）的董監事持股申報與內部人交易，以補足 insider 區塊。

SENTIMENT REPORT COMPLETE
