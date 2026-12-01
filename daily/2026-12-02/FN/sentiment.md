# Sentiment — FN (Fabrinet) as of 2026-12-02

資料截止：2026-12-02（不採用之後資料）。市值與價格單位：USD；市值以 B 表示，內部交易以 M 表示。
資料來源品質：yf 快取（refreshed 2026-12-01）可用；Reddit / StockTwits 直接存取受限，僅能以 WebSearch 間接取得，樣本極少，信心低。

## Analyst consensus

| 指標 | 數值 | 來源 |
|---|---|---|
| 評級分布（yf rec_summary，0m） | 3 Strong Buy / 4 Buy / 2 Hold / 0 Sell / 0 Strong Sell（共 9 家） | yf 快取 |
| 買進比例 | 7 of 9 買進類（約 78%），0 賣出 | 由上表推算 |
| recommendationMean | 1.78（buy 區間） | yf info |
| 目標價（USD） | 平均 531、中位數 500、最高 800、最低 364 | yf info |
| 現價（USD） | 326.07（前收 307.59）；52 週區間 264.25 – 748.89 | yf info |
| 隱含上行（平均目標） | 約 +63%（相對 326.07） | 計算 |

Recent moves（WebSearch 交叉比對，多來源日期不一，需保留意見）:
- 2026-07-22：Needham 目標價由 800 降至 650（來源：WebSearch 摘要）。
- 2026-08-18：Barclays 目標價由 702 升至 739；JPMorgan 由 680 升至 695（JPM 評級被描述為 neutral，與其他來源「買進類」描述不一致）。
- 2026-08-19：Fox Advisors 升評為 buy 等級。
- 2026-08-26：Weiss Ratings 由 hold 升至 buy（前一次為 08-12 降評）。
- 2026-11-02 Q1 FY27 財報後未找到可驗證的 post-earnings 目標價調整；WebSearch 結果中的 Benzinga 平均目標 425、Simply Wall St 的 465 / 364 等數字日期與口徑不明，不採用為本次結論依據。
- 注意：yf rec_summary 四期（0m 至 -3m）數字完全相同，代表工具回傳的是單一快照，無法看出期間評級變化；評級變動僅能由 WebSearch 得知。

## Retail social

- Reddit：WebSearch 未取得 r/wallstreetbets 或 r/stocks 的 FN 相關討論串；直接 JSON 端點受限。無法判定近期 retail tilt，信心低。
- StockTwits / X：StockTwits 直接端點未取得。間接資料（AltIndex，資料日期約 2026-10-16）顯示 Reddit 提及約 3 次、StockTwits 提及約 7 次，訂閱人數約 1,776 至 1,899，聲量很小，FN 不屬於高關注 retail 標的。
- Blogger 情緒：TipRanks 顯示 Bullish 100%，但僅 2 則樣本，不具代表性。
- 新聞面文章口徑：偏多文章多為 AI 光學需求與資料中心營收成長（資料中心營收年增約 68%）；偏空文章以估值偏高（如 Seeking Alpha 2026-07「I Would Sell」）為主。
- Retail volume：qualitative，低於典型大型 AI 基礎設施股，相對大型 AI 光學同業偏低；此判斷為推論，無實際計數基準。
- 樣本引述（≤15 字，僅示意）：「Q1 beat, but margins and cash flow disappoint」（描述財報後的市場反應，WebSearch 標題）。

Themes（由有限樣本歸納）:
1. AI 資料中心與光學需求（最主要多方論點）
2. 估值與本益比擴張疑慮（偏空論點）
3. 財報後利潤率與自由現金流（FCF 為負）與資本支出上修（Building 11 等新產能）之爭議
4. 與 LITE、AAOI 的同業競爭

## Insider activity

Window：2026-06-02 至 2026-12-02（6 個月）

- 淨買入（Open-market buys）：0 筆 / $0.00M
- 淨賣出（Open-market sells）：1 筆，$0.96M（ARCHER EDWARD T，Officer，2026-09-03，2,500 股，約 $385.6 / 股）
- 獎勵股（Stock Award，無現金流）：2026-08-11 與 2026-08-20 共約 78K 股，包含 CEO GRADY SEAMUS（合計約 42.5K 股）、President GILL HARPAL S.（約 17.1K 股）、CFO SVERHA CSABA（約 10.3K 股）、ARCHER EDWARD T（約 8.1K 股）。此為薪酬性質，不應視為市場買入。
- 窗外參考：2026-05-22 BAHRAMI HOMA（Director）賣出 2,500 股，$1.78M；2026-02-25 KELLY THOMAS F.（Director）賣出 1,850 股，$1.15M。

Notable：CEO 與 CFO 在窗口內無公開市場交易；本窗口內唯一現金交易為 Officer 小額賣出。2025 年 Q3 曾有 CEO、CFO、President 多筆大額賣出，為較早期資料。

## Ownership shifts

- institutionsPercentHeld：yf 回傳 1.0096（即 100.96%），超過 100%，屬資料異常，僅能作相對趨勢參考。
- institutionsCount：976
- insidersPercentHeld：0.26%
- shortPercentOfFloat：7.58%（yf info）；Benzinga 另列 6.1%，口徑不同。
- 2026-09-30 13F 前十大持股變化（yf inst_holders）：
  - BlackRock 4.10M 股（11.49%），-14.9%
  - T. Rowe Price 2.96M 股（8.29%），+52.6%
  - Vanguard Portfolio Mgmt 1.84M 股（5.15%），-3.2%
  - Vanguard Capital Mgmt 1.62M 股（4.52%），-0.0%
  - State Street 1.32M 股（3.71%），+1.0%
  - Wellington 1.31M 股（3.66%），+917%（新增大幅建倉）
  - FMR 1.26M 股（3.52%），-31.7%
  - Geode 1.07M 股（2.99%），-0.2%
  - JPMorgan 0.94M 股（2.63%），-40.4%
  - Whale Rock 0.80M 股（2.24%），+7.4%
- 趨勢：成長型與主動型基金（Wellington、T. Rowe）加碼，FMR、JPMorgan、BlackRock 減碼，屬分歧而非一致性累積。

## Net sentiment score

Composite：**neutral（信心：低）**

理由：
- 分析師面：偏多（7/9 買進類、0 賣出、平均目標較現價高約 63%），但目標價分歧大（364 至 800），且 Q1 後缺乏可驗證的評級更新。
- Retail 面：資料不足，無法判定 tilt；有限樣本顯示聲量小，不構成可靠訊號。
- 內部人：窗口內僅 $0.96M 小額賣出、無市場買入，偏中性；大額賣出主要發生於 2025 年。
- 機構面：分歧，成長型基金加碼與大型被動/主動基金減碼並存。
- 價格面（參考）：股價距 52 週高點約 -56%，財報後一度下跌，2026-08 財報後（Q4）股價跳空下跌，之後 Q1 財報再有回檔，市場情緒自 8 月起偏弱；分析師目標價並未同步大幅下修，形成張力。

Divergence flag：**無法判定（資料不足）**。分析師端偏多，但 retail 端無足夠樣本支持或反駁。若日後取得 Reddit / StockTwits 有效樣本，且 retail 轉為偏空，將構成分析師偏多與 retail 偏空的分歧訊號，值得優先關注。

## Data quality notes

- yf 快取 refreshed 2026-12-01，早於 DATE，符合截止規則。
- `recommendations` 與 `rec_summary` 內容相同，為單一快照，不能判定評級變化。
- institutionsPercentHeld 超過 100%，為資料異常。
- WebSearch 中 FN 價格與目標價來源衝突（如 Benzinga 425、Simply Wall St 465 / 364、Barclays 739、tikr 496），日期不一，本報告以 yf 快取為主要數字來源。
- 「Q1 後股價下跌 39%」之說法來源不明，未採用；Q1 後跌幅 8% 至 11% 的說法也無法確認日期，僅記為「財報後有明顯回檔」。
- 財報重點（WebSearch 交叉驗證）：2026-11-02 公布 Q1 FY27，營收約 $1.47B（年增約 51%）、EPS $4.34（yf 估計 $4.20，超出約 3.4%）；Q2 FY27 指引營收 $1.60B 至 $1.65B；長期產能目標上修至約 $16B。市值約 $11.65B（326.07 × 35.7M 股，已核對）。

SENTIMENT REPORT COMPLETE
