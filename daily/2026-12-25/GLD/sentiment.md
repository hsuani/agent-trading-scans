# Sentiment — GLD as of 2026-12-25

資料標註: GLD 為 ETF (黃金現貨信託), 不適用公司基本面、內部人交易、大股東持股。以下以黃金現貨與 Fed 利率預期作為主要情緒驅動。

## Analyst consensus
DATA_UNAVAILABLE. `pipeline/tools/yf GLD rec_summary` 與 `recommendations` 回傳空值 (repo cache 無 GLD 分析師資料)。ETF 通常無個股式評等, 即使有也不具可比性。無法列出 buy/hold/sell 分布或近期調評與目標價變動。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE, WebFetch 遭封鎖, 未取得貼文樣本。
- StockTwits: DATA_UNAVAILABLE, api.stocktwits.com 無法解析 (需於 session 網路設定允許該網域)。
- X: 未找到 X 端 GLD 相關資料。
- 次級彙整 (非當日, 只能當背景參考):
  - AltIndex 類 Reddit 情緒指數曾在 2026-03 前後月均約 61 (偏多), 2026-02-23 峰值 78。來源: [24/7 Wall St. 報導](https://247wallst.com/investing/2026/03/04/gold-is-up-17-this-year-but-reddit-just-shifted-from-buying-gld-to-googling-coins/)。
  - 同一報導指出討論重心由買 GLD 轉向查詢實體金幣, 屬於情緒分散的訊號。
  - AltIndex 頁面未標日期, 顯示 78/100 偏多, 無法確認是否為當日值。
  - Stocktwits 上 GLD 情緒曾在 24 小時內由 bullish 轉為 neutral, 日期不明。
  - 以上皆非 2026-12-25 當週數據, 不納入綜合評分。
- Themes (由 2026-12 新聞推斷的宏觀敘事, 非社群原文):
  - 利率: Fed 升息與後續緊縮預期為主要壓力。
  - 中央銀行買盤: 支撐金價的長線論述。
  - 金價走勢: 2026 年 YTD 表現在不同來源間矛盾 (見下方注意事項)。
- Retail tilt: 無法判定當週。可用資料為舊資料混合, 偏向 mixed。

## Insider activity
不適用 (ETF 無內部人交易申報)。

## Macro and flow context (today's WebSearch)
- 2026-12 中旬一則週報指出金價 YTD 跌約 16.9%。
- 同批資料提到 GLD 持倉 1,032.72 公噸 (12-03 數據) 與 2026 年 ETF 持倉年內增加約 225 公噸 (約 400 億美元), 但 11 月有資金流出。
- 12-07 報告: LBMA PM 金價 3,782.95 美元, GLD NAV 346.55 美元; 11 月低點 313.96 美元。
- 央行買盤: Q3 央行買金 321.2 公噸, 年增 42%; 韓國央行 13 年來首次買入實體金。
- 一則 12-中報導稱 Fed 升息 25bps 並暗示 2027 年續緊縮 (單一來源, 未交叉驗證)。
- State Street 2027 展望: 通膨偏強恐推升殖利率與美元, 短期壓制金價; 牛市情境 4,750–5,500 美元/盎司。

## Ownership shifts
不適用 (ETF 持有人結構不納入本報告)。

## Net sentiment score
Composite: **neutral** (信心: **低**)

理由:
- 分析師面: 無資料。
- 散戶面: 當週無可用樣本, 舊資料偏多但已過時。
- 宏觀面: 利率壓力與央行買盤拉鋸, 偏中性。
- 資料缺口大, 綜合分數只能視為暫定。

Divergence flag: **無法判定** — 缺分析師資料, 無法比較散戶與分析師傾向。

注意事項:
- 來源之間數字矛盾: 一則 3 月報導稱 GLD 約 464.45 美元、金價 YTD 上漲 17%; 12 月資料則為 NAV 約 346.55 美元、YTD 下跌約 17%。兩者不能同時成立, 本報告以 12 月資料為準但無法交叉驗證, 下游請勿直接引用。
- 「Fed 升息」僅見單一次級來源, 請視為待驗證。

SENTIMENT REPORT COMPLETE
