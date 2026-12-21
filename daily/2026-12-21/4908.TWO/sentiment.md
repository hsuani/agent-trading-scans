# Sentiment — 4908.TWO (前鼎) as of 2026-12-21

> 資料可得性總結：yf 的 `rec_summary`、`recommendations`、`insider` 即時查詢皆回傳空陣列（Yahoo 網域遭 proxy 403 阻擋），repo 快取 `prices/yf/4908.TWO.json`（2026-12-21 14:54 刷新）中同三欄也是空的。Reddit 抓取被拒、StockTwits 網域無法解析。分析師共識、內部人買賣金額、散戶語調皆為 DATA_UNAVAILABLE。本報告信心低，綜合判斷為中性（資料不足）。

## Analyst consensus
- 買進 / 持有 / 賣出分布：DATA_UNAVAILABLE（`rec_summary` 空陣列，快取同樣為空）
- 近期升降評等與目標價變動：DATA_UNAVAILABLE（`recommendations` 空陣列；WebSearch 未找到任何針對 4908 的券商評等或目標價，搜尋結果多為其他同名或近似代號的公司，如 4958、9935、3013，已排除）
- 因此無法計算 consensus %，也無法判斷分析師與散戶是否反向。

## Institutional flow
- yf `major_holders`（即時與快取一致，日期未標示）：institutionsPercentHeld 0.82%，institutionsFloatPercentHeld 1.47%，institutionsCount 3
- 外資持股（WebSearch 各來源）：Wantgoo 2026/07/17 為 8.41%；nstock 2026/09 為 9.49%
- 投信：Wantgoo 2026/07/17 持股為 0；Yahoo 一月頁面顯示投信淨買賣為零
- 最近一筆外資買賣超（histock）：2026/10/08 淨賣 597 張，之後無資料
- 12 月的三大法人買賣超：DATA_UNAVAILABLE
- 趨勢判斷：無法確認。多個來源的日期不同，且 yf 的機構持股比例（0.82%）與外資持股比例（8.4% 至 9.5%）差距大，推測定義不同，不宜直接比較。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/stocks 與 r/wallstreetbets 的 search.json 抓取被拒，無法抽樣討論串）
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許）
- X：無直接資料
- PTT / Dcard / Mobile01：搜尋未找到 2026 年 12 月的股版或討論串，無法判斷討論量與語調
- 聲量（定性）：無法量化。2026 年下半年有注意股處置紀錄（經濟日報報導），顯示股價與討論熱度曾明顯升高，但本次無法驗證當前聲量
- Retail tilt：無法判定（mixed / 資料不足）
- 主要主題（來自新聞與財經網站，非散戶原文）：
  - CPO 外置光源（ELS/ELSFP）題材，2026 年貢獻有限，2027 年可能是放量觀察期（statementdog）
  - 輝達 Spectrum-X 量產相關話題（uanalyze）
  - CoC 產線預計第三季底完工（新聞報導）
  - 題材定價以未來放量預期為主，尚待訂單與客戶驗證（statementdog）

## Insider activity
Net 6mo: DATA_UNAVAILABLE（`insider` 空陣列；無法取得 6 個月內的買賣金額）

可用的持股快照（Goodinfo，截至 2026-09）：
- 非獨立董監持股 10,275 張，約 13.1%，當月增減為 0，質押 0
- HiStock 2026/07/03 董監持股 13.26%，5 月至 7 月初無明顯變動

Notable: 無法辨識 CEO / CFO 或其他董監的申報交易。快照顯示董監持股在 7 月至 9 月大致持平，但這不等於 6 個月淨買賣為零，因為中間可能有未被快照反映的異動。

數值交叉檢查：10,275 張 ÷ 13.1% ≈ 78.4M 股。以 7 月單月 EPS 0.31 TWD 反推，單月獲利約 2,400 萬 TWD，對應約 77M 股，與上式接近，股本數量級一致。

## Ownership shifts
- 內部人持股比例：yf `insidersPercentHeld` 為 44.18%，與 Goodinfo 的董監 13.1% 明顯不符。兩者定義或範圍可能不同（如是否含大股東、法人代表或其他關係人），本報告不採用 44% 作為結論依據，需以公開資訊觀測站申報資料核對。
- 機構與外資：無季度變化資料，趨勢無法判斷。
- 股價背景（用於理解持股與籌碼的脈絡，非情緒指標）：2026 年高點 312.5 TWD（5/26），低點 69.8 TWD（2/2），11/17 收盤 149 TWD，11/20 收盤 125.5 TWD（-9.71%），12/08 收盤約 139.0 TWD。12/21 股價 DATA_UNAVAILABLE。

## 基本面背景（僅供理解市場脈絡，未經交叉驗證）
- 2026 年 10 月營收約 0.93 億 TWD，年增約 47.42%
- 2026 年 8 月營收約 0.97 億 TWD，年增約 28.93%
- 2026 年 7 月單月獲利約 2,400 萬 TWD，EPS 0.31 TWD
- 2026 年第三季 EPS 約 0.79 TWD；2026 年第一季 EPS 0.76 TWD
- 核心產品為光收發模組，約占營收 94%（statementdog）

## Net sentiment score
Composite: **neutral（信心：低）**

依據：
- 分析師面：無資料，無法判斷傾向
- 散戶面：Reddit、StockTwits、PTT 皆無有效樣本，無法判斷語調
- 內部人面：6 個月買賣金額無資料，僅有持股快照顯示大致持平
- 籌碼面：外資持股約 8% 至 9.5%，投信為零，法人近期有淨賣紀錄（10/08 淨賣 597 張）；12 月資料缺失，不足以判斷方向

唯一可確認的背景是 2026 年股價劇烈波動與注意股處置，屬於高波動、高不確定性的條件，不屬於方向性情緒。

Divergence flag: **無法判定**。分析師與散戶兩側皆缺乏有效資料，無法判斷兩者是否反向。

## 後續補查建議
1. 於 session 網路設定允許 `query2.finance.yahoo.com` 與 `fc.yahoo.com` 後，重跑 `rec_summary`、`recommendations`、`insider`，並刷新快取。
2. 允許 `api.stocktwits.com` 與 `www.reddit.com` 後，補抓散戶樣本。
3. 直接查公開資訊觀測站的董監事持股申報，取得 6 個月內實際買賣金額與申報人職稱，並核對 yf 的 44% 與 Goodinfo 的 13.1% 差異。
4. 以 TWSE / TPEx 官方資料或 Goodinfo、Wantgoo 查 2026 年 12 月的三大法人買賣超。
5. 以 Mobile01 股版、PTT Stock 版搜尋「前鼎」或「4908」，補充台股散戶語調。

SENTIMENT REPORT COMPLETE
