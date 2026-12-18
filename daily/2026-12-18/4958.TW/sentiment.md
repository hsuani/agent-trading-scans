# Sentiment — 4958.TW 臻鼎-KY as of 2026-12-18

資料覆蓋率很低: Yahoo 系列端點因 proxy 403 大多失敗，Reddit 與 StockTwits 無法取得，insider 回傳空陣列。以下結論可信度偏低。

## Analyst consensus

| 評等 | 家數 | 期間 |
|---|---|---|
| Strong Buy | 2 | 0m / -1m / -2m 相同 |
| Buy | 8 | 同上 |
| Hold | 0 | 同上 |
| Sell | 0 | 同上 |

合計 10 家，全數買進 (10 buy / 0 hold / 0 sell)。三個期間數字完全相同，可能是快取或資料未更新，不能據此判定 2 個月內無評等變動。

- 近期調整: 工具回傳的是評等彙總，不是升降評變動紀錄，無法列出 upgrade/downgrade。
- 目標價: 媒體 (UDN 專欄) 提到外資目標價 NT$750，但日期不明，無法確認是否為最新。
- 媒體報導的基本面論述: Q3 毛利率 27.7% 創高，法人維持買進，2027 年看 AI 伺服器板、1.6T 光模組、大尺寸高層數 ABF 載板帶動價量。AI 相關營收占比預估由 2026 上半年約 21.6% 升至 2027 年約 30%。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 無法取得，WebFetch 被拒。無貼文樣本，無法判斷 tilt。
- StockTwits: DNS 解析失敗 (api.stocktwits.com 不在允許網域)。需由使用者於 session 網路設定放行後才能重試。
- X / 新聞 chatter: 僅有 WebSearch 結果，多為財經媒體與報價頁，屬新聞面而非散戶面。
- 聲量 (buzz volume): 無法量化，無法與平時比較。
- Themes (由新聞面歸納，非散戶貼文): AI 伺服器/ABF 載板升級、2027 成長敘事、外資目標價。
- 價格面: Goodinfo 快照 (11 月至 12 月初) 顯示股價急跌、多日連跌。同期大盤受 AI 投資疑慮與 Fed 升息憂慮拖累。
- 散戶 tilt: 無資料，無法判定 bullish / bearish / mixed。

## Insider activity

Net 6mo: 無資料。insider 工具回傳空陣列，無法區分「確實無申報」與「資料取得失敗」，不能視為零交易。

相關線索 (非 insider 申報，日期不明): 媒體標題提及 Foxconn 出售約 5,544 張 (即約 5.544M 股)，均價 NT$584.96，估算金額約 32.4 億 TWD (5.544M × 584.96 ≈ NT$3.24B)。出售日期標示為 10/12，年份與月份未能確認。

## Ownership shifts

| 指標 | 數值 |
|---|---|
| 內部人持股 | 26.86% |
| 機構持股 (占總股本) | 30.80% |
| 機構持股 (占流通股) | 42.10% |
| 機構家數 | 231 |

僅為單一時點快照，無法判斷機構持股的增減趨勢。

## Net sentiment score

- 分析師面: 偏多 (10 買 / 0 賣，信心中，因評等資料可能過期)
- 散戶面: 無資料 (信心低)
- 新聞與價格面: 基本面數據強 (2026/11 單月營收 NT$257.45 億，YoY +42.1%，1-11 月累計 YoY +26.7%)，但股價近期走弱
- 綜合: 偏多 (信心低)。分析師與基本面偏多，但股價走勢與散戶情緒無法驗證

Divergence flag: 無法判定。散戶 tilt 無資料，故不能確認是否與分析師方向相反。另一個值得留意的張力是「分析師全數買進 vs 股價近期大跌」，這是價格與評等之間的落差，不等於散戶與分析師之間的背離。

## 資料缺口與待補

1. Yahoo 端點 (recommendations 變動紀錄、insider 交易明細) 需 proxy 放行 guce.yahoo.com、query2.finance.yahoo.com、fc.yahoo.com。
2. Reddit 與 StockTwits 需放行，或改用其他來源。
3. 目前股價與最新目標價需以報價來源確認。

SENTIMENT REPORT COMPLETE
