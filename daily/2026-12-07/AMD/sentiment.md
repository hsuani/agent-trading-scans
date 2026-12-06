# Sentiment — AMD as of 2026-12-07

資料說明: yf 工具在本沙盒走 repo cache (`"source": "cache"`), 分析師與內部人資料為快取內容; 機構持股為 2026-09-30 (Q3) 13F 快照。Reddit / StockTwits 直連被封鎖, 散戶面向改以 WebSearch 摘要 (多為 10 月以前或無日期), 可信度偏低。搜尋結果中未找到 2026-12 月的新評等或散戶貼文。

## Analyst consensus

最新分布 (0m): **5 strong buy / 42 buy / 7 hold / 0 sell** (共 54 家)。買進佔比約 87% (strong buy + buy), 無賣出評等。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買進佔比 |
|---|---|---|---|---|---|---|
| 0m (現在) | 5 | 42 | 7 | 0 | 0 | 約 87% |
| -1m | 6 | 42 | 6 | 0 | 0 | 約 88% |
| -2m | 5 | 39 | 11 | 0 | 0 | 約 82% |
| -3m | 5 | 40 | 11 | 0 | 0 | 約 80% |

趨勢: 3 個月內 hold 由 11 降至 7, 買進佔比小幅上升, 賣方結構持續偏多, 沒有任何 sell 評等。

近期動作 (WebSearch, 日期多為 11 月或未註明; yf 快取的 `recommendations` 只回傳彙總表, 沒有逐筆調評紀錄):
- Oppenheimer 於 2026-11-09 由 Perform 升至 Outperform。
- 財報後 (日期未明) BofA 目標價降至 $650 (同時上調 2027/2028 EPS 預估, 評等來源未明); Mizuho 目標價由 $705 降至 $610 (維持 Outperform); JPMorgan 目標價升至 $575 但維持 Neutral。
- 目標價區間來源之間數字不一致 (一則引用共識目標價約 $642, 另一則引用區間 $525–$1,250), 不宜當成精確值, 需以 MarketBeat 或 Benzinga 即時頁面核對。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: 直連被封鎖, 無法取得 2026-12 貼文樣本。WebSearch 未找到可用的 WSB 或 r/stocks 特定資料。上一則可見的 Reddit 聚合讀數為 2025-12 的情緒分數 64 (偏多), 已逾一年, 僅供參考。
- **StockTwits / 聚合平台**: AltIndex 將 AMD 情緒分數標為 70/100 (Bullish), 2026-05 至 10 月月度分數介於 71–76。StockTwits 相關報導顯示散戶情緒在財報後曾進入 "extremely bullish" 區間, 之後在股價大跌 (一則報導指兩個交易日跌約 14%) 時轉為 "bullish"。這些報導日期不明, 不應當成本週讀數。
- **X / 新聞評論**: Michael Burry 公開表示 AMD "too expensive as eternal alternative" (日期未明), 是少數明確的看空公開意見。
- **Themes (可辨識的重複主題)**:
  - AI 資料中心與 Nvidia 競爭敘事 (多數正面)。
  - 估值偏高的質疑 (Burry 與部分分析師對 valuation 的疑慮)。
  - 目標價上調後股價未跟漲 ("chip rally looking exhausted" 類說法)。
  - Lisa Su 的 10b5-1 賣股被解讀為例行性, 散戶反應有限。
- **Retail 整體傾向**: 偏多但讀數陳舊, 信心低。低品質來源 (old.media-azi.md) 有矛盾描述 ("bearish-neutral"), 權重低。

## Insider activity

6 個月窗口 (2026-06-07 至 2026-12-07) 共 51 筆交易紀錄 (含 gift、選擇權 conversion、稅務相關無金額列)。

Net 6mo: **$0.00B 公開市場買進** / **$0.22B 賣出** (17 筆 Sale 紀錄, 合計約 $219.8M)。

依人員的賣出金額:

| 人員 | 職位 | 6 個月賣出 (USD M) | 備註 |
|---|---|---|---|
| SU LISA T | CEO | 148.4 | 4 次 Sale (6/10, 8/18, 9/10, 11/16); 依 Form 144 為 10b5-1 計畫 (2026-06-08 採用) |
| NORROD FORREST EUGENE | Officer | 31.0 | 多次定期賣出, 並有選擇權 conversion ($84.85 履約價) |
| PAPERMASTER MARK D | CTO | 23.9 | 含 6/15, 7/15 等固定月份賣出 |
| GRASBY PAUL DARREN | Officer | 7.7 | 8/17 單次賣出 |
| HU JEAN X | CFO | 7.1 | 8/25 單次賣出 |
| HAHN AVA M | General Counsel | 1.6 | 多筆小額賣出, 11/17 最新 |

Notable:
- CEO Lisa Su 2026-11-16 賣出 70,000 股, 價格區間 $502–$526, 金額約 $35.5M。Form 144 顯示為 10b5-1 計畫; 其直接持股仍約 2.95M 股 (WebSearch 來源)。
- 董事與部分高層以 gift 方式轉讓股份 (如 CEO 2026-09-10 gift 35,000 股), 不計入賣出。
- 整體解讀: 大多數為重複、固定節奏的計畫性賣出, 且無公開市場買進, 屬於中性偏空的內部人信號, 但信息量有限 (計畫性交易不反映內部人對短期股價的判斷)。
- 6 個月內賣價區間約 $449–$556 (6 月 CEO 約 $449–$476; 11 月約 $502–$544), 價格高點集中在 8 月中至 10 月; 內部人賣出多發生在股價 $450 以上。

## Institutional flow

- 機構持股比率 **75.3%** (institutionsPercentHeld), 機構數 **5,253**; 內部人持股比率 **0.45%**。
- 2026-09-30 前十大持股 (USD B 市值):
  - BlackRock: 9.21%, 152.5M 股, $68.8B, 季增 +1.5%
  - Vanguard Capital Management: 6.45%, $48.2B, +0.3%
  - State Street: 4.55%, $34.0B, +1.5%
  - Invesco: 3.26%, $24.4B, +1.6%
  - FMR LLC (Fidelity): 3.22%, 53.3M 股, $24.0B, **季增 +108.5%** (為前十大中最大增幅, 需注意 13F 口徑與基金申報變動)
  - Geode: 2.44%, $18.2B, +2.1%
  - JPMorgan: 2.30%, $17.2B, **-5.7%**
  - Vanguard Portfolio Management: 2.30%, $17.2B, +0.6%
  - T. Rowe Price: 2.21%, $16.5B, +2.0%
  - Morgan Stanley: 1.45%, $10.8B, -1.2%
- 流向判讀: 前十大持股多數為小幅增持, 被動與主動大型機構均維持持有。FMR 大幅增持為最明顯的主動型買進訊號; JPMorgan 與 Morgan Stanley 小幅減持。整體機構流向偏正面但變動幅度溫和。
- 注意: 此為 Q3 快照 (13F 申報滯後約 45 天), 不反映 11 月的機構動向。

## Net sentiment score

- **Analyst tilt**: 偏多 (強)。87% 買進、0 賣出、hold 數下降。
- **Retail tilt**: 偏多但陳舊 (中低信心)。AltIndex 70/100 (截至 10 月), 無 2026-12 的 Reddit/StockTwits 樣本。
- **Insider tilt**: 偏空/中性 (中信心, 信息量有限)。6 個月 $0.22B 賣出、無公開買進, 但以計畫性賣出為主。
- **Institutional tilt**: 偏多 (中信心)。前十大多數增持, FMR 大增, 持股比率高。

**Composite: 偏多 (bullish), 信心中低 (medium-low)**。分析師與機構面支持偏多; 內部人賣出與缺乏近期散戶數據是主要保留因素。

**Divergence flag: 否** — 散戶 (陳舊讀數) 與分析師同向偏多, 無明顯反向。但內部人賣出與分析師偏多方向相反, 屬於值得留意的分歧 (內部人持續例行減持, 而賣方維持買進評等)。

**資料缺口**: (1) Reddit / StockTwits 2026-12 樣本缺失; (2) yf 快取無逐筆評等變動紀錄; (3) 機構數據為 Q3 快照; (4) 目標價數字來源不一致。建議後續以即時來源補齊。

SENTIMENT REPORT COMPLETE
