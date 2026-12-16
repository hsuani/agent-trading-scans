# Sentiment — 6274.TWO 台燿 as of 2026-12-17

資料說明：yfinance 端點部分失敗（Yahoo cookie/crumb 403），analyst 與 holder 數字來自快取。Reddit、StockTwits 無法取得（依任務指示改用 WebSearch）。PTT、Dcard 原文未取得。搜尋結果的最新新聞止於 2026 年 7 月，12 月資料僅來自玩股網與 CMoney 的站方摘要。

## Analyst consensus
- 評等分布（yf rec_summary，快取，最近 4 期皆相同）：16 家，其中 strongBuy 5 / buy 11 / hold 0 / sell 0 / strongSell 0。
- **BUY 比例：100%（16/16）。** 強力買進與買進合計 16 家。
- 目標價：各來源差異極大，無法確認當前共識價，標記為 DATA_UNAVAILABLE（可信的統一數字）。
  - 外資個別目標價（新聞）：美系 2600 元（7 月 30 日報導，維持）與 2860 元（7 月 21 日報導）兩則數字不一致；日系 2115 元（6 月底，由 1710 上調）；高盛 900 元（報導時間較早，參考價值低）。
  - 聚合站平均目標價：Investing.com 1,957.67 元（區間 900–2,860）；另一頁 2,233.75 元（高 3,515、低 1,150）；StockAnalysis 1,784.58 元；TradingView 顯示 361.23 元（區間 310–390），數字明顯與其他來源不符，疑為過期或不同口徑，不採用。
- 近期動向：6 月底日系外資上修目標價；7 月美系外資上修 2026–2028 年 EPS 預估 8%–15%。12 月沒有找到新的評等調整紀錄。
- 風險提示（分析師端）：Q2 獲利略低於預期，主因稅率偏高；日系外資指出某 AI ASIC 客戶 2027 年出貨成長可能趨緩。
- 價格基準與目標價的落差：近期股價約 597 元（12 月 11 日，單日跌近 10%，來源玩股網），而多數目標價落在 1,700–2,200 元區間，隱含漲幅約 2–3 倍。這個落差無法從現有資料解釋，可能是快照日期、口徑或資料源過期造成。下游應以交易所即時價與券商最新報告核對，不應直接採用任一目標價。

## Retail social
- Reddit：DATA_UNAVAILABLE（任務指示封鎖，未嘗試直接抓取）。
- StockTwits：DATA_UNAVAILABLE（任務指示封鎖）。
- PTT / Dcard：DATA_UNAVAILABLE（搜尋未回傳這兩個平台的台燿討論串）。
- CMoney 股市爆料同學會（站方摘要，非原文）：多空意見分歧。有人質疑基本面，有人等待股價拉回再進場，也有人認為估值偏高。代表性語句：「能不能跌停啊，好讓我買」與「早晚要跌停，不如一個痛快」，顯示追價者與恐慌者並存。
- 玩股網（12 月 9 日注意股紀錄）：最近六個營業日當沖成交量占總成交量比率 61.07%，當沖比重極高，短線籌碼主導。
- 聲量：DATA_UNAVAILABLE（無法取得定量提及次數）。定性判斷：12 月有注意股與大幅波動，散戶關注度應屬偏高，但無量化基準可比。
- 語氣：混合偏空（短線），與分析師 100% 買進形成對比。依據為站方摘要與 12 月 11 日跌幅，樣本少，信心低。

## 主要題材（Themes）
1. 估值是否已反映成長：多數人擔心股價已超前獲利，但也有人預期拉回後再買。
2. 高波動與當沖：當沖占比 61% 與單日近 10% 跌幅，顯示籌碼偏短線。
3. 基本面亮點：Q2 稅後盈餘 23.42 億 TWD（年增 2.59 倍）、單季 EPS 8.02 元，6 月單月歸屬母公司淨利 9 億 TWD（年增 219%）；泰國新廠二期預計 Q4 量產。
4. 客戶與產品風險：AI ASIC 客戶的材料與出貨節奏是分析師關注的重點。
5. 投信與外資動向：6 月有報導指出投信買超、外資賣超（時間較早，僅供參考）。

單位換算核對：Q2 稅後盈餘 23.42 億 TWD ÷ Q2 EPS 8.02 元 ≈ 2.92 億股，與 yf 的 shares 規模一致。以 597 元計，市值約 1,740 億 TWD（597 × 2.92 億股）。

## Insider activity
Net 6mo：DATA_UNAVAILABLE。yf insider 回傳空陣列 []，無法區分「沒有交易」與「資料缺漏」。台灣的董監持股申報（公開資訊觀測站）未在本次抓取範圍，請另行查核。
- 董監持股比例（major_holders insidersPercentHeld）：12.33%，屬於高持股，但這是持股比例，不是交易方向。

## Ownership shifts
- 機構持股（major_holders）：institutionsPercentHeld 38.14%；以 float 計 43.5%；機構數 143 家。
- 趨勢（季度對比）：DATA_UNAVAILABLE。inst_holders 回傳空陣列，無法判斷增減方向。
- 籌碼面的間接訊號：6 月投信買超、外資賣超（新聞，時間較早）。

## Net sentiment score
- 分析師面：強烈偏多（16/16 買進，目標價方向向上，7 月仍有上修）。信心：中高，但目標價來源不一致，扣分。
- 散戶面：混合偏空、高波動、當沖主導。信心：低，樣本僅來自站方摘要與少量新聞。
- 綜合：**分析師偏多、散戶與短線籌碼偏中性至偏空**。整體分數：中性偏多（信心：中低）。原因是分析師一致性高但資料時效與目標價口徑有明顯缺口，散戶端缺乏原始貼文。

Divergence flag: **是**。分析師 100% 買進，但散戶側（站方摘要與 12 月跌幅）偏空，短線籌碼以當沖為主。此背離可作為參考，但因散戶樣本少，信心低。

## 資料缺口
- Reddit、StockTwits、PTT、Dcard 原文：DATA_UNAVAILABLE
- 共識目標價（統一口徑）：DATA_UNAVAILABLE
- 內部人交易 6 個月淨額：DATA_UNAVAILABLE（yf 空陣列）
- 機構持股季度變化：DATA_UNAVAILABLE（inst_holders 空陣列）
- 12 月 17 日當日股價與最新評等：未取得，需核對交易所資料

| dimension | reading | source |
|---|---|---|
| 分析師評等（BUY 比例） | 100%（16 家中 5 強買 + 11 買，0 持有、0 賣），最近 4 期不變 | yf rec_summary（快取）、yf recommendations（快取） |
| 目標價共識 | DATA_UNAVAILABLE，來源分歧 900–2,860 元，平均 361–2,234 元不一致 | WebSearch: Investing.com、StockAnalysis、TradingView、新聞（中時、UDN） |
| 近期評等動向 | 6 月日系上修至 2,115 元；7 月美系維持 2,600 元、另報 2,860 元；EPS 預估上修 8%–15% | WebSearch: 中時 Want有錢、CTEE、UDN |
| 分析師風險提示 | Q2 獲利略低於預期（稅率）；AI ASIC 客戶 2027 出貨可能趨緩 | WebSearch: 中時 Want有錢、UDN |
| Reddit | DATA_UNAVAILABLE（封鎖） | 任務指示 |
| StockTwits | DATA_UNAVAILABLE（封鎖） | 任務指示 |
| PTT / Dcard | DATA_UNAVAILABLE（搜尋未回傳原文） | WebSearch |
| 台灣散戶論壇語氣 | 混合偏空，多空分歧，「等跌停再買」與「不如一次跌停」並存 | WebSearch: CMoney 股市爆料同學會（站方摘要） |
| 當沖與注意股 | 12 月 9 日當沖占比 61.07%；12 月 11 日收 597 元，單日跌近 10% | WebSearch: 玩股網 |
| 散戶聲量（提及次數） | DATA_UNAVAILABLE（無定量基準） | — |
| 內部人交易（6 個月） | DATA_UNAVAILABLE（yf 空陣列）；董監持股 12.33% | yf insider（空）、yf major_holders |
| 機構持股比例與家數 | 38.14%（float 43.5%），143 家機構 | yf major_holders |
| 機構持股趨勢 | DATA_UNAVAILABLE（inst_holders 空陣列） | yf inst_holders |
| 投信與外資買賣 | 6 月投信買超、外資賣超（時間較早） | WebSearch: 中時 Want有錢 |
| 綜合情緒 | 分析師偏多、散戶偏空或中性；綜合中性偏多（信心中低） | 以上各項推導 |
| 背離旗標 | 是（分析師買進 100%，散戶側偏空） | 以上各項推導 |

SENTIMENT REPORT COMPLETE
