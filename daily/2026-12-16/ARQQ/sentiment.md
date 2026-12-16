# Sentiment — ARQQ as of 2026-12-16

**資料狀態摘要**
- 分析師共識: `DATA_UNAVAILABLE`。`yf ARQQ recommendations` 與 `rec_summary` 即時端點被 proxy 403 擋下，快取 `prices/yf/ARQQ.json` (refreshed 2026-12-16 09:42 UTC) 內兩者皆為空陣列，無 BUY% 可計算。
- Reddit: 無法取得。`reddit.com` 的 search.json WebFetch 被拒絕，且 WebSearch 未回傳 2026-12 的討論串。
- StockTwits: 無法取得。`api.stocktwits.com` 無法解析 (不在 session 允許網域內)，需在 session 網路設定中允許後才能重試。未再嘗試。
- 內部人與機構持股資料來自快取，可用。

## Analyst consensus
主要來源 (yf `rec_summary` / `recommendations`): `DATA_UNAVAILABLE`，BUY% 無法計算。

次要來源 (WebSearch 彙整，未註明日期，僅供參考，不作為 BUY% 數字):
- Investing.com 顯示 1 位分析師評 Buy、0 Hold、0 Sell，標示為 "Strong Buy"。樣本僅 1 筆，且日期不明。
- 先前報告紀錄的 H.C. Wainwright Buy ($60 目標價) 為 2025-12-18 的舊資料，不採用。
- TipRanks 的 AI 生成評等 (Neutral) 不是人類分析師評等，不計入。

近期升降評等與目標價變動: 無可核實的結構化資料。WebSearch 結果提到 2026-10 有一筆降評至 sell 的報導，但來源未能核實，不列入計算。

## Retail social
- Reddit (r/wallstreetbets、r/stocks): 本次無樣本。WebSearch 找到的唯一 Reddit 相關紀錄為 2025-08 的 ChartExchange 追蹤頁，已過時。
- StockTwits: 本次無樣本。WebSearch 找到 2026-06-17 的 StockTwits 文章，描述當時散戶情緒轉為 "extremely bullish"，時點已過時。
- X / 論壇 / 新聞: WebSearch 找到的文章多為 Finimize、Tickeron、Seeking Alpha、Fox Business 等次要媒體，以下為主要論點:
  - 偏多: Finimize 提及 12 月初反彈後股價高於 50 日均線逾 50%，並引用已結案的 SEC 調查與合作夥伴計畫公告。Tickeron 提及 12-02 站上 50 日均線。
  - 偏空: Tickeron 指出股價仍約為 trailing revenue 的 300 倍以上，並提及 Form 4 賣出與 Form 144 的稀釋疑慮。Seeking Alpha 有一篇標題偏空的文章 (日期不明)。
- 聲量 (buzz volume): 無法量化，社群來源皆缺失。
- Retail tilt: 無法判定 (無可計數的散戶樣本)。
- 主要主題 (依次要媒體，非散戶貼文):
  - 估值偏高，相對營收的倍數極高。
  - 內部人持續賣出，市場視為稀釋與治理問題。
  - FY2026 財報即將公布 (WebSearch 指出 2026-12-17 美東 11:00 召開電話會議)，市場期待可能主導短期股價。
  - 量子安全概念題材與商業化進度的落差。

## Insider activity
6 個月窗口: 2026-06-16 至 2026-12-16 (來源: 快取 `insider`，原始交易紀錄最新至 2026-12-03)。

| 項目 | 股數 | 金額 (USD M) | 說明 |
|---|---|---|---|
| 公開市場買入 (Purchase) | 0 | 0.00 | 窗口內無 |
| 公開市場賣出 (Sale) | 127,580 | 3.56 | 30 筆，8 位內部人，有價格紀錄 |
| 衍生性證券行使 (Conversion) | 4,600,000 | 11.50 | 2026-09-22，行使價 $2.50，屬行使而非市場買入，不計入買賣淨額 |
| 無價格紀錄交易 | 87,348 | 不適用 | 40 筆，原始資料未標示交易性質，未計入金額 |

淨額: 約 -3.56 USD M (純賣出，0 買入)。

依月份的賣出金額 (USD M): 2026-06 約 0.30、2026-07 約 2.26、2026-10 約 0.37、2026-12 約 0.64。

賣出明細 (依金額):

| 內部人 | 職稱 | 筆數 | 股數 | 金額 (USD M) |
|---|---|---|---|---|
| Lefebvre d'Ovidio Manfredi | Director | 2 | 74,746 | 2.25 |
| Andrew Leaver | CEO | 5 | 20,217 | 0.48 |
| Jennifer Bers | Officer | 2 | 16,576 | 0.42 |
| Patrick Willcocks | General Counsel | 5 | 7,709 | 0.21 |
| Paul Feenan | Officer | 4 | 3,377 | 0.08 |
| Ben Simon Wilder | COO | 5 | 2,641 | 0.07 |
| Nicholas Nilan | Officer | 3 | 1,509 | 0.04 |
| Garth Ritchie | Director | 4 | 805 | 0.02 |

Notable:
- Lefebvre d'Ovidio Manfredi (Director): 2026-07-01 以 $30.07-30.24 賣出 54,444 股 (約 1.64 USD M)，為窗口內最大單筆；2026-12-03 以 $30.00 賣出 20,302 股 (約 0.61 USD M)，為最近一筆。
- Andrew Leaver (CEO): 2026-07-02 以 $25.20 賣出 9,893 股 (約 0.25 USD M)；2026-10 多日分批賣出，價格約 $24.47、$23.78、$24.19、$16.40。
- Ben Simon Wilder (COO): 2026-12-03 以 $25.00 賣出 1,200 股 (約 0.03 USD M)。
- CFO Nicholas Pointon 的賣出在 2026-04，已超出本窗口。
- 無 CEO 或 CFO 的公開市場買入紀錄。
- 原始資料未標示 10b5-1 計畫，無法確認賣出是否為預定計畫。

觀察: 賣出價格從 7 月約 $30 下滑到 10 月中約 $16.40，之後 12 月又出現 $25-30 的賣出價。賣出分布廣 (CEO、GC、COO 與多位董事、高管)，屬於廣泛性減持。

## Ownership shifts
- 機構持股比例: 82.17% (institutionsPercentHeld)，機構數 98。
- 內部人持股比例: 3.14%。
- 前兩大持有人: Defiance ETFs, LLC 32.21% (持股 5.04M 股，較上一季 -1.14%)；Penserra Capital Management LLC 31.74% (持股 4.97M 股，較上一季 -2.22%)。兩者合計約 64%，集中度高。
- 其他持有人 (依持股比例): Legal & General 1.84% (+4.2%)、Mirae Asset 1.72% (+43.3%)、UBS 1.69% (-49.4%)、Marex 0.92% (+100%)。
- 趨勢: 前兩大持有人小幅減碼，中小型持有人增減不一。資料截止 2026-09-30 (13F)，已落後約 2.5 個月，僅供參考。

## Net sentiment score
- **分析師共識**: 無法判定 (`DATA_UNAVAILABLE`)。次要來源僅 1 筆 Buy，不具統計意義。
- **散戶社群**: 無法判定。Reddit 與 StockTwits 皆無樣本，次要媒體偏多與偏空論點並存。
- **內部人**: 偏空。6 個月 0 筆公開市場買入，3.56 USD M 賣出，覆蓋多位高管與董事。
- **綜合評分**: 偏空，信心低。主要依據為內部人淨賣出與次要媒體的估值與稀釋論述；分析師與散戶兩項缺資料，無法交叉驗證。

**Divergence flag: 無法判定。** 散戶傾向與分析師傾向皆無有效資料，無法判斷是否背離。

**資料限制提醒**
- 價格來源互相矛盾: Fox Business 顯示 12-10 收盤 $18.08，Macroaxis 顯示 12-03 為 $26.05 (單日 +39%)，Stocktwits 與 Investing.com 約 $16.65。內部人賣出的 $30 成交價與 Macroaxis 的 12-03 價格不一致，本報告不以價格做結論。
- 次要媒體的日期與數字需逐一確認，不應單獨依賴。

SENTIMENT REPORT COMPLETE
