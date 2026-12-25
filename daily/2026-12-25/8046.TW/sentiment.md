# Sentiment — 8046.TW (南電) as of 2026-12-25

資料限制：yf 工具的 Yahoo cookie/crumb 取得失敗，insider 回傳空陣列，無法確認是否真的沒有申報；Reddit 與 StockTwits 未取得（依指示不使用 WebFetch 讀取金融頁面，Reddit 以搜尋引擎替代，未找到相關討論串）。以下散戶部分以新聞與搜尋摘要為主，屬低覆蓋度。

## Analyst consensus

rec_summary（14 家）：3 strongBuy / 10 buy / 1 hold / 0 sell / 0 strongSell，即 13 買 / 1 持有 / 0 賣。
注意：0m 至 -3m 四期數字完全相同，疑似快取或資料源未更新，可信度打折。

recommendations 歷史評等變動：工具回傳與 rec_summary 相同的四期彙總，無個別升降評等明細，**無法列出近期 upgrade / downgrade 與目標價變動（DATA_UNAVAILABLE）**。

新聞側補充（非 yf 來源）：
- 法人觀點多為正面，引述 ABF / BT 載板價格調升與毛利率改善，有券商將 2026 EPS 估在 9.5 元（來源日期不一，需留意）。
- 9 月時因南電表示 Q4 不再調漲 BT 載板價格，且 Broadcom、TOPPAN 擴建高階 FC-BGA 產能，市場擔心 2027 訂單，股價承壓。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：未取得。搜尋未找到南電相關討論串。
- StockTwits：未取得（本次未直接存取）。
- PTT / Dcard：搜尋未找到南電討論串（搜到的 PTT 案例是緯創，不採用）。
- X / 新聞媒體：以新聞標題與報導為主，未取得可計量的提及量。
- **提及量**：無法量化，定性判斷為「新聞曝光度高、社群原始討論資料不足」。
- **Retail tilt**：無法直接量測；以價格與新聞語氣推斷偏悲觀。12 月中報導以「股價打到骨折」「投信大逃殺」等標題為主，自由時報 12/14 報導指出股價自 10 月初高點 1560 元（盤中 521 元，跌幅約 66%）。
- 來源：[自由時報 焦點股 南電 投信大逃殺](https://ec.ltn.com.tw/article/breakingnews/5672062)
- **Themes（新聞與搜尋摘要歸納）**：
  - 基本面與股價背離：營收高成長（11 月合併營收 66.88 億元，年增 89.2%，前 11 月累計年增 49.3%）vs 股價大幅回檔。來源：[TechNews 南電 202611 財報](https://finance.technews.tw/2026/12/03/n-p-c-8046-202611-financial-report/)
  - 估值爭議：12/15 收盤 483.50 元、本益比約 38.7 倍（my-finance 報導）。來源：[my-finance 南電個股分析](https://my-finance.com.tw/tw/News_detail/2411/8046-nan-ya-pcb-stock-analysis)
  - AI 題材與 ABF 載板：正向主軸，但報導提醒不宜直接由 AI 機房擴建推論載板價格必然上升。
  - 處置股：my-finance 提到證交所 12/16 至 12/22 對該股實施首次處置；另一搜尋結果未找到 12 月處置紀錄。**兩來源矛盾，未能確認**。

## Insider activity

- 董監 / 經理人：搜尋未找到 2026 年 12 月董監或經理人申報賣出的資料；yf insider 回傳空陣列，**無法確認是否無申報（DATA_UNAVAILABLE）**。金額欄位不填。
- 大股東南亞（1303）：持股約 60.97%。3 月董事會決議於 3/12 至 12/31 出售南電股票。3/19 至 5/15 已完成出售 1 萬 9,385 張普通股；5 月下旬另公告申讓 1 萬 6,874 張（轉讓期間 5/25 至 6/24）。**6 個月內為明確淨賣方**，但成交金額（TWD）未能從來源驗證，不填金額。
- 投信：12/14 報導指出自 11 月中起連日賣超，累計大賣 3 萬 1,370 張，持股降約 38%；主動式 ETF 於 12/3 全數出清。來源：[自由時報 焦點股 南電](https://ec.ltn.com.tw/article/breakingnews/5672062)
- 外資：9 月搜尋摘要提到外資由賣轉買，但時間較舊，不計入本期淨值判斷。

**Net 6mo: 買入 無可驗證數據 / 賣出 股數明確（南亞 2 次釋股計畫合計約 3.6 萬張，另有投信減碼 3.1 萬張）；金額 DATA_UNAVAILABLE。** 「張」為 1,000 股單位。

## Ownership shifts

- yf major_holders：insidersPercentHeld 61.1%、institutionsPercentHeld 16.6%、institutionsFloatPercentHeld 42.8%、機構家數 153。
- 解讀：大股東持股占比極高，自由流通股比例低，股價對少數法人進出較敏感。
- 趨勢：缺乏多期比較，無法判斷集中度是升或降；從新聞看，大股東（南亞）為賣方、投信為賣方，機構持股占比趨勢偏向減少（未以數字驗證）。

## Net sentiment score

**Composite: bearish（信心：中低）**

- 分項：
  - 分析師：偏多（13 買 / 1 持有 / 0 賣），但資料期間未更新，權重降低。
  - 資金流向：偏空（大股東釋股計畫、投信連續賣超、主動式 ETF 清倉）。
  - 價格走勢：偏空（自高點大幅回落，12 月持續走弱）。
  - 散戶社群：無可量化資料，新聞語氣偏悲觀。
- 綜合判斷以資金流與價格為主，因其為當期可驗證數據；分析師評等權重次之。

**Divergence flag: yes**：分析師評等偏多，但資金流與價格偏空，兩者方向相反。此為分析師與資金面的背離，非散戶與分析師背離（散戶面無可靠資料）。此背離本身為資訊，不代表方向必然反轉。

本報告僅整理情緒資料，不構成交易建議。

SENTIMENT REPORT COMPLETE
