# Sentiment — 4908.TWO (前鼎) as of 2026-12-22

> 資料可得性總結：yf 的 `rec_summary`、`recommendations`、`insider` 即時查詢皆回傳空陣列（query2.finance.yahoo.com、fc.yahoo.com 遭 proxy 403 阻擋）；repo 快取 `prices/yf/4908.TWO.json`（2026-12-22 13:52 UTC 刷新）中同三欄也是空的，與 2026-12-21 報告的狀況相同。Reddit 抓取被拒，StockTwits 網域無法解析，PTT / Mobile01 無法取得討論串。分析師評等、內部人買賣金額、散戶語調皆為 DATA_UNAVAILABLE。本報告信心低，綜合判斷為中性（資料不足）。

## Analyst consensus
- 買進 / 持有 / 賣出分布：DATA_UNAVAILABLE（`rec_summary` 空陣列，快取同樣為空）
- 近期升降評等與目標價變動：DATA_UNAVAILABLE（`recommendations` 空陣列；WebSearch 兩次搜尋皆未找到 4908 的券商評等或目標價，結果多為股價頁與基本面頁）
- 因此無法計算 consensus %，也無法判斷分析師與散戶是否反向。

## Institutional flow
- yf `major_holders`（即時與快取一致）：institutionsPercentHeld 0.82%，institutionsFloatPercentHeld 1.47%，institutionsCount 3
- 外資持股比例（前次 WebSearch 來源，日期不一）：Wantgoo 2026/07/17 為 8.41%，nstock 2026/09 為 9.49%
- 最近一筆外資買賣超（histock）：2026/10/08 淨賣 597 張，之後無資料
- 12 月三大法人買賣超：DATA_UNAVAILABLE
- 趨勢判斷：無法確認。yf 的機構持股比例（0.82%）與外資持股比例（8% 至 9.5%）差距大，推測定義不同，不宜直接比較。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/stocks、r/wallstreetbets 的 search.json 抓取被拒）
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許）
- PTT / Mobile01：搜尋未找到 2026 年 12 月的股版討論串，無法判斷討論量與語調
- X：無直接資料
- 聲量（定性）：無法量化。2026 年下半年有注意股處置紀錄，顯示股價與討論熱度曾明顯升高，但本次無法驗證當前聲量。
- Retail tilt：無法判定（資料不足）
- 主要主題（來自新聞與財經網站，非散戶原文）：
  - CPO 外置光源題材：statementdog 指出 2026 年貢獻仍有限，2027 年才是放量與營收占比提升的觀察期，且 CPO 相關營收尚未形成主要貢獻
  - 營收動能：winvest 報導 2026 年 11 月營收約 1.01 億 TWD，月增 7.98%，年增約 71.6%
  - 獲利動能：同一報導指 2026 年第三季 EPS 約 0.8 TWD，季增約 21%、年增約 60%
  - 股價波動：Wantgoo 顯示 2026/12/11 盤中報 129.50 TWD，單日跌幅約 9.76%；未找到具體原因說明

## Insider activity
Net 6mo: DATA_UNAVAILABLE（`insider` 空陣列；無法取得 6 個月內的買賣金額）

可用的持股快照（前次報告引用，Goodinfo 截至 2026-09）：
- 董監持股約 13.1%，當月增減為 0，質押 0
- HiStock 2026/07/03 董監持股 13.26%，5 月至 7 月初無明顯變動

Notable: 無法辨識 CEO / CFO 或其他董監的申報交易。快照顯示董監持股大致持平，但這不等於 6 個月淨買賣為零。

## Ownership shifts
- 內部人持股比例：yf `insidersPercentHeld` 為 44.18%，與 Goodinfo 的董監約 13.1% 明顯不符，兩者定義或範圍可能不同。本報告不採用 44% 作為結論依據，需以公開資訊觀測站申報資料核對。
- 機構與外資：無季度變化資料，趨勢無法判斷。

## 基本面與股價背景（僅供理解市場脈絡，非情緒指標）
- 2026 年 11 月營收約 1.01 億 TWD（winvest）
- 數量級交叉檢查：Q3 EPS 0.8 TWD × 約 78M 股 ≈ 0.6 億 TWD 季度淨利，與月營收約 1 億 TWD 推算的季營收（約 3 億 TWD）相比，淨利率約 20%，量級合理
- 股價：2026/12/11 盤中 129.50 TWD；12/22 股價 DATA_UNAVAILABLE
- 注意：12/11 價格為盤中資料，不代表當日收盤或最新報價

## Net sentiment score
Composite: **neutral（信心：低）**

依據：
- 分析師面：無資料，無法判斷傾向
- 散戶面：Reddit、StockTwits、PTT / Mobile01 皆無有效樣本，無法判斷語調
- 內部人面：6 個月買賣金額無資料，僅有持股快照顯示大致持平
- 籌碼面：外資持股約 8% 至 9.5%，投信為零，法人近期有淨賣紀錄（10/08 淨賣 597 張），12 月資料缺失
- 基本面新聞偏正面（營收與 EPS 年增），但屬於新聞與財經網站的敘述，未經散戶或分析師情緒驗證，不足以支撐方向性判斷

Divergence flag: **無法判定**。分析師與散戶兩側皆缺乏有效資料，無法判斷兩者是否反向。

## 後續補查建議
1. 於 session 網路設定允許 `query2.finance.yahoo.com` 與 `fc.yahoo.com` 後，重跑 `rec_summary`、`recommendations`、`insider`，並刷新快取。
2. 允許 `api.stocktwits.com` 與 `www.reddit.com` 後，補抓散戶樣本。
3. 直接查公開資訊觀測站的董監事持股申報，取得 6 個月內實際買賣金額與申報人職稱，並核對 yf 的 44% 與 Goodinfo 的 13.1% 差異。
4. 查 2026 年 12 月三大法人買賣超（TWSE / TPEx 官方或 Goodinfo / Wantgoo）。
5. 以「前鼎 4908 Mobile01」或 PTT Stock 版搜尋，補充台股散戶語調。

## 參考來源（WebSearch）
- Wantgoo 公司頁與 2026/12/11 報價：https://www.wantgoo.com/stock/4908/company-profile
- winvest 營收與 EPS 報導：https://winvest.tw/News/Detail/101071
- statementdog CPO 題材分析：https://statementdog.com/analysis/4908

SENTIMENT REPORT COMPLETE
