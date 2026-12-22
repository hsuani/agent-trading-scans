# Sentiment — 5455.TWO as of 2026-12-22

> **標的核對警示（最優先）**：任務指定 5455.TWO 為「英特磊」，但 yf 快取 `info` 與 WebSearch 結果皆顯示 5455 為 **昇益開發股份有限公司（Sheng Yi Development Co., Ltd，上櫃，建材批發／住宅大樓開發租售）**。英特磊（IET-KY）代號為 **4971**。本報告依指定代號 5455.TWO 執行，所有數字皆屬 5455（昇益），**不可套用於英特磊**。與 2026-12-21 報告的結論一致，上游需確認標的後再決定是否改以 4971 重跑。

## Analyst consensus
DATA_UNAVAILABLE。
- yf `rec_summary`、`recommendations` 即時呼叫因代理 403 失敗；快取 `rec_summary`、`recommendations` 皆為空陣列。
- 買進／持有／賣出分布：DATA_UNAVAILABLE（不可解讀為 0 家券商）。
- 近期調級、目標價變動：DATA_UNAVAILABLE。WebSearch 未找到 5455 的券商評等或目標價；搜尋摘要明確表示「沒有明確的券商或分析師評等」。
- 備註：5455 為小型上櫃建材營造股，券商覆蓋度可能本來就低，缺值不等於訊號。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。www.reddit.com 無法連線（WebFetch 回報 unable to fetch）。
- StockTwits：DATA_UNAVAILABLE。api.stocktwits.com 無法解析（getaddrinfo ENOTFOUND），該網域需在 session 網路設定中放行，本次未再重試。
- X／論壇／新聞搜尋：未找到 5455 的散戶討論串。搜尋結果以財經資料頁為主（Goodinfo、nStock、Yahoo 股市、StockAnalysis 統計頁），屬資料頁而非散戶意見。
- 聲量：判定為**低**（僅為搜尋可見度判斷，非計數）。
- 散戶傾向：無法判定（bullish／bearish／mixed 皆不採用）。
- 主題：無法歸納。資料頁上可辨識的敘述為營收與獲利大幅波動（見下節），並非散戶論述。

## 基本面脈絡（供情緒解讀，非情緒訊號本身）
來源為 WebSearch 摘要與 yf 快取交叉核對，數字日期來源不一，以公司公告為準。
- 股價：12 月初至中旬多在 29–31 元區間盤整；近三年高點約 32.25 元（2026-10-15），低點約 22 元（2026-03-30）。
- 2026 年 11 月營收約 9,598.5 萬元，月減約 94%，年增幅度大。公司說明為個案交屋認列收入集中所致。今年累計營收約 30.45 億元，年增約 49%。
- 2026 年第 3 季 EPS 約 3.9 元，前一季（Q2）為虧損。交叉核對：快取 `quarterly_fin` 淨利 2.555 億元 ÷ 股本 6.55 億股 ≈ 3.90 元，與搜尋結果吻合。
- 近五年無配息紀錄。

## Ownership shifts
- yf `major_holders`（快取）：insidersPercentHeld = 70.3%（來源原值 0.70343，口徑未說明）。
- institutionsPercentHeld、institutionsFloatPercentHeld、institutionsCount：回傳 0.0，屬缺值，**不可**解讀為「無法人持股」。
- 機構持股時間序列、法人買賣超：DATA_UNAVAILABLE；`inst_holders` 為空陣列。
- 機構資金流向趨勢：DATA_UNAVAILABLE。

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf `insider` 即時與快取皆為空陣列，無法計算 6 個月淨買賣金額，也無法辨識 CEO／CFO 或董監事交易。
- 台股內部人申報需至公開資訊觀測站（MOPS）董監持股申報查證。
- 快取 `info` 列出的主要高階人員包含董事長兼總經理（陳姓），但無交易資料可對應。

## Net sentiment score
Composite: **無法評定**（信心：**無**）。分析師、散戶、內部人三個來源皆無可用資料，不能以「中性」作為預設結論；中性僅代表資料缺口，不代表市場看法平衡。

Divergence flag: **無法判定**。分析師端與散戶端皆無資料，無從比對是否反向。

## 資料缺口與後續
1. 標的核對（必要）：5455 為昇益，英特磊為 4971。若任務原意是英特磊，應以 4971 重新派工。
2. yf 端點（query1／query2.finance.yahoo.com、guce.yahoo.com、fc.yahoo.com）被代理 403 拒絕，快取內 analyst 與 insider 欄位為空，無法取得。
3. Reddit（www.reddit.com）與 StockTwits（api.stocktwits.com）不可用，需會話網路設定放行。
4. 券商評等、法人買賣超與內部人申報可改查 MOPS、券商研究報告或財經網站的法人評等頁。

SENTIMENT REPORT COMPLETE
