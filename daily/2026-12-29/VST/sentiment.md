# Sentiment — VST as of 2026-12-29

資料時效註記: 分析師資料來自 yf 快取 (計數無日期標記) 與 2026-12-04 至 12-23 的新聞; Reddit 與 StockTwits 即時頁面本次未取得。

## Analyst consensus

yf 快取 (0m 期): 24 家 — Strong Buy 4 / Buy 19 / Hold 1 / Sell 0 / Strong Sell 1。換算為 **23 buy (含 4 Strong Buy) / 1 hold / 1 sell**。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m (現期) | 4 | 19 | 1 | 0 | 1 | 25 |
| -1m | 4 | 19 | 2 | 0 | 0 | 25 |
| -2m | 4 | 18 | 0 | 0 | 1 | 23 |
| -3m | 4 | 15 | 0 | 0 | 1 | 20 |

趨勢: 三個月內 Buy 類由 15 增至 19 (計 Strong Buy 與 Buy 合計由 19 增至 23)，Hold 由 0 變 1 至 2 再回落至 1。現期 Strong Sell 由 0 變 1，為單一家賣出評等，無法從快取判斷是哪家機構。

近期評等與目標價 (新聞來源，2026-12 月):
- BMO Capital: 12-04 目標價 $196 下調至 $190，維持 Outperform。
- Wells Fargo: 12-11 維持 Overweight，目標價 $198。
- Jefferies: 12-15 目標價 $166 下調至 $163，維持 Buy。
- Bank of America: 12-22 前後兩日內將目標價由 $206 上調至 $215，維持 Buy (新聞稱隱含約 45% 上行空間)。
- 目標價共識: 一則來源稱共識目標價約 $198.92 (25 家)，另一則稱平均約 $197。兩者與 yf 計數差異未調和。
- 12 月未見降評。舊聞中 Jefferies 曾降評為 Hold 的標題日期不明，未採計。

## Retail social

- Reddit: DATA_UNAVAILABLE。以 WebSearch 搜尋 r/wallstreetbets 與 r/stocks 的 VST 討論未回傳任何 Reddit 串文。本次未以 WebFetch 直接讀取 Reddit 頁面。
- StockTwits: DATA_UNAVAILABLE (即時)。快取頁面為舊快照 (顯示 8 月財報日、股價約 $141)，不代表目前情緒，不採計。
- X / 新聞聊天: Quiver Quant 的 AI 摘要 (日期不明) 的兩個重點:
  - 一則描述社群討論集中於股價自 $219 高點回落至約 $142，並有「技術性下降趨勢確認、建議減碼」的說法 (偏空)。
  - 另一則提到情緒集中在財報與電網政策催化劑 (中性)。
  - 針對 12 月 S&P 信用升等的摘要語氣偏正面 (偏多)。
- 討論量: 無法量化提及次數。僅有定性線索: Weiss Ratings 稱 VST 為高搜尋量股票，顯示零售與機構關注度偏高。

- 主要議題 (依新聞與摘要歸納):
  1. 信用評等: S&P 於 12-12 將 VST 升至投資等級 BBB- (穩定展望)，與 Comanche Peak PPA 及資產收購相關。
  2. 資料中心電力需求與長約: 市場關注 AI 負載帶來的電力合約。
  3. 股價落後: 2026 年迄今股價明顯落後，12 月中旬收盤約 $127.60 (TIKR 12-15 文章)，12-23 前後文章引用的收盤價約 $148.22，兩個價位日期不同，本報告不採定值。
  4. 政策與監管風險: 德州 (數據中心新增負載削減約 11 GW 的報導)、PJM 市場干預等。
  5. 內部人賣出: 多位高階主管於秋季出售股份 (見下節)。

- 零售傾向: 混合。有利多面 (信用升等、分析師共識買進) 與利空面 (股價技術面走弱、社群減碼建議)。樣本過少，無法判定明確傾向。

## Insider activity

6 個月窗口 (2026-06-29 至 2026-12-29) 合計 (USD):
- 賣出: 約 $16.66M (5 筆)
- 買進: 約 $1.17M (2 筆)
- **淨額: 約 -$15.48M (淨賣)**
- 註: 窗口外的 2026-06 月初至中旬也有多筆董事與主管賣出 (約 $8.5M)，未納入本窗口淨額。

明細 (窗口內):

| 日期 | 內部人 | 職稱 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-12-21 | Moore Stephanie Zapata | General Counsel | 賣出 | 200 | 0.03 |
| 2026-10-07 | Moldovan Kristopher E. | CFO (間接持有) | 賣出 | 20,000 | 3.30 |
| 2026-10-06 | Hudson Scott A | Officer | 賣出 | 22,222 | 3.56 |
| 2026-09-08 | Moldovan Kristopher E. | CFO (間接持有) | 賣出 | 20,000 | 3.02 |
| 2026-09-08 | Hudson Scott A | Officer | 賣出 | 44,444 | 6.75 |
| 2026-09-01 | Burke James A. | CEO | 買進 | 6,665 | 0.90 |
| 2026-08-24 | Burke James A. | CEO | 買進 | 2,000 | 0.27 |

Notable:
- CEO James Burke 於 8 月底至 9 月初以約 $135 買入合計約 $1.17M，為窗口內唯一的高層買進，與多數賣出方向相反。
- CFO Kristopher Moldovan 與 Officer Scott Hudson 為窗口內主要賣出方 (合計約 $16.6M 中的 $16.3M)，成交價約 $150-165。
- 2026-02-24 有大規模績效股授予 (CEO 320,000 股，價 $171.62)，屬授予而非市場交易，未計入淨額。
- 內部人持股比例 0.77% (yf major_holders)，持股集中度低，內部人交易對整體股本影響有限。

## Ownership shifts

- 機構持股比例 88.3%，機構數 1,907 家 (yf major_holders 單一快照)。
- 季度趨勢: DATA_UNAVAILABLE (快取僅單一時點，無法比較機構增減)。

## Net sentiment score

- **分析師面: 偏多 (信心: 高)** — 23 buy / 1 hold / 1 sell，12 月多家維持買進並給出 $190-215 目標價，無降評。
- **內部人面: 偏空 (信心: 中)** — 6 個月淨賣約 $15.5M，但 CEO 有小額逆勢買進，樣本仍少。
- **零售面: 無法判定 (信心: 低)** — Reddit 與 StockTwits 即時資料缺失，X/新聞摘要方向不一。
- **綜合: 中性偏多 (信心: 低)** — 分析師共識強，但內部人淨賣與股價落後抵銷部分偏多訊號；零售資料不足使綜合判斷的信心受限。

Divergence flag: **無法判定** — 零售傾向資料不足，無法判斷是否與分析師傾向相反。另可註記: 分析師偏多與內部人淨賣方向相反，這個分歧是既有且可見的。

## Data gaps

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE
- StockTwits 即時 bull/bear 比例: DATA_UNAVAILABLE
- 提及次數 (定量): DATA_UNAVAILABLE
- 機構持股季度變化: DATA_UNAVAILABLE
- yf 快取計數無日期戳記；本報告以快取為準，未與其他來源交叉核對到同一日期。

## 來源 (WebSearch 摘要)
- 247wallst (2026-12-23) Vistra 2026 年下跌 8%，BofA 預測 45% 報酬
- TIKR 英文與日文 (12 月) Wells Fargo 55% 上行、BMO 降目標價、Jefferies 降目標價至 $163
- Quiver Quant AI 摘要 (日期不明) 社群情緒
- Weiss Ratings 搜尋量與股價變動提示
- Trefis 與 SimplyWallSt 摘要 (日期混雜，僅作輔助)

SENTIMENT REPORT COMPLETE
