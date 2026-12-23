# Sentiment — 2408.TW (南亞科) as of 2026-12-24

> 資料限制: 任務日期 2026-12-24 晚於執行日 2026-12-23，本報告以 2026-12-23 可取得的資料為準。Reddit 與 StockTwits 無法連線，散戶情緒部分缺資料。Yahoo 內部介面部分被代理阻擋，insider 查詢回傳空陣列，無法確認是否真的無內部人交易。

## Analyst consensus

單位: 家數

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 目前 (0m) | 4 | 8 | 2 | 1 | 0 | 15 |
| 前 1 個月 | 4 | 8 | 1 | 1 | 0 | 14 |
| 前 2 個月 | 4 | 8 | 1 | 1 | 0 | 14 |
| 前 3 個月 | 4 | 7 | 0 | 1 | 0 | 12 |

目前分布為 12 buy / 2 hold / 1 sell (含 Strong Buy)。近 3 個月 Buy 家數 +1 後，Hold 由 0 增至 2，Sell 維持 1 家，沒有評級上調或下調的明細紀錄，只能看到分布變化。

目標價: yfinance 的 rec 介面未回傳目標價。搜尋頁面出現兩組不同時點的平均目標價，分別為 654.88 與 548.17 (TWD)，無法確認是哪一天、哪些券商。兩者差距約 19%，以下只當作參考，不列入結論。

分析師估值假設的離散程度高。富邦投顧估 2026 年 EPS 72.36 元、2027 年 110.3 元。台新投顧估 2027 年 EPS 119.26 元。兩家數字差距約 8%。

## Retail social

- Reddit (r/wallstreetbets、r/stocks): 無法連線 (WebFetch 回傳 unable to fetch)，本次無樣本。
- StockTwits: 無法解析 api.stocktwits.com，本次無樣本。需要在 session 網路設定中允許該 domain 才能重試。
- X / 新聞討論: 僅能從 WebSearch 取得間接資料。搜尋摘要提到 12 月中股價拉回，但營收創高，市場討論偏向「基本面強、股價修正」，沒有可量化的情緒數字。
- 討論量: 無法量化，定性判斷無法提供。
- 主要主題 (來自新聞摘要，非散戶原文):
  - 單月營收連續 13 個月創高，11 月營收 473.28 億 TWD (月增 1.8%、年增 365.4%)
  - Q3 基本 EPS 25.40 元、毛利率 85.7%
  - 本益比低 (約 5.5 倍)，股價在 12 月中拉回
  - 2027/01/13 法說會 (2026 Q4)，為下一個催化點

散戶傾向: 無法判定 (缺資料)。

## Insider activity

Net 6mo: 無法確認。yfinance insider 查詢回傳空陣列，可能是真的沒有交易申報，也可能是 Yahoo 介面被代理阻擋。兩種情況無法分辨，不能當作「無內部人交易」的證據。

Notable: 無。

## Ownership shifts

單位: 比例 (%)

| 項目 | 數值 |
|---|---|
| 內部人持股 (insidersPercentHeld) | 51.66% |
| 機構持股 (institutionsPercentHeld) | 15.21% |
| 機構佔流通股比例 (institutionsFloatPercentHeld) | 31.46% |
| 機構家數 | 250 |

內部人持股超過一半，代表流通股比例低，股價對少數機構買賣的敏感度可能較高。此為單一快照，無法判斷機構持股趨勢 (增減)。

## Net sentiment score

- 分析師面: 偏多。12 buy 對 2 hold 對 1 sell，目標價與估值假設方向一致偏多，但 Hold 近 3 個月增加，偏多程度略降。
- 散戶面: 無資料。
- 複合判斷: **偏多 (信心: 低-中)**。分析師方向清楚，但只有一個來源層，散戶面缺席，無法做綜合加權。

Divergence flag: **無法判定** — 散戶資料缺失，不能判斷散戶與分析師是否背離。

## 資料來源

- Yahoo Finance (經 pipeline/tools/yf): rec_summary、recommendations (兩者回傳內容相同)、major_holders；insider 回傳空值
- WebSearch 摘要 (多來源、快照時間不一，數字需以證交所與公司公告為準):
  - [南亞科(2408)個股分析|最新營收、配息、DRAM 報價與 2027 EPS](https://my-finance.com.tw/tw/News_Detail/2402)
  - [南亞科(2408)個股分析 (英文版)](https://my-finance.com.tw/tw/News_detail/2402/2408-nanya-technology-stock-analysis)
  - [Nanya Technology consensus estimates (Investing.com)](https://www.investing.com/equities/nanya-tech-consensus-estimates)
  - [南亞科 記憶體供給 新光證券](https://www.stockfeel.com.tw/南亞科-記憶體供給-新光證券/)
  - [Business Today 文章 (2026/12/11)](https://www.businesstoday.com.tw/article/category/183027/post/202612110009/)
  - [Wantrich 文章 (2026/12/04)](https://wantrich.chinatimes.com/news/20261204900090-420101)

## 數據一致性檢查

- 本益比 5.49 倍 (股價 278.5 TWD) 隱含 TTM EPS 約 50.7 元，但 Q3 單季 EPS 25.40 元若乘以 4 約 101.6 元，兩者差距約一倍。可能是 TTM 計算口徑、或 PE 來自不同頁面快照，本報告不採用任何一個數字做估值。
- 目標價 548.17 與 654.88 來自不同時點，不可直接比較。

SENTIMENT REPORT COMPLETE
