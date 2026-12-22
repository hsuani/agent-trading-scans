# Sentiment — CRDO as of 2026-12-22

資料可得性摘要: 分析師評等與內部人交易 (yf) 為即時快取可用資料; Reddit 與 StockTwits 直接抓取被 egress proxy 阻擋, 僅能透過 WebSearch 取得彙整文章, 且多數為 2025 至 2026 年 3 月之前的內容。**Retail 社群情緒於 2026-12 期間無可驗證的直接讀數, 標記為 DATA_UNAVAILABLE (僅能參考舊資料)。**

## Analyst consensus

目前 23 位分析師: 6 Strong Buy / 15 Buy / 2 Hold / 0 Sell / 0 Strong Sell (Buy 比例約 91%, 無賣出評等)。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 (家數) |
|---|---|---|---|---|---|---|
| 0m (目前) | 6 | 15 | 2 | 0 | 0 | 23 |
| -1m | 5 | 14 | 1 | 0 | 0 | 20 |
| -2m | 5 | 14 | 1 | 0 | 0 | 20 |
| -3m | 5 | 14 | 1 | 0 | 0 | 20 |

評等結構: 最近一個月多出 1 Strong Buy、1 Buy、1 Hold, 較可能是新增覆蓋 (initiation) 而非既有評等翻轉, 因快取資料無個別券商明細, 無法確認。

近期目標價與評等動向 (來自 WebSearch 彙整頁面, 日期並非全部可驗證, 標註如下):

| 日期 (可驗證程度) | 券商 | 動作 | 目標價 (USD) | 評等 |
|---|---|---|---|---|
| 2026-03-03 (文中明示) | Susquehanna | 下修 | 230 → 170 | Positive |
| 2026-03 前後 (文中無精確日期) | Roth MKM | 下修 | 250 → 200 | Buy |
| 2026-10-05 (Benzinga 頁面) | Stifel | 下修 | 350 → 310 | Buy |
| 2026-11-20 (Benzinga 快照, 文中標註) | Stifel | 下修 | 310 → 250 | Buy |
| 財報後 (日期未明) | Bank of America | 下修 | 340 → 275 | Buy |
| 財報後 (日期未明) | Evercore ISI | 下修 | 325 → 292 | Outperform |
| 財報後 (日期未明) | JPMorgan | 下修 | 335 → 310 | Overweight |
| 財報後 (日期未明) | Rosenblatt | 上修 | 215 → 235 | Neutral |

- 目標價共識: 快取快照顯示平均目標價約 208.35 USD (Benzinga 12-01 快照); 其他來源 (Simply Wall St 約 109.5 USD, 24/7 Wall St 約 174.53 USD) 數字差異極大, 日期不明, 僅供參考。
- 2026 年趨勢: 目標價以下修為主, 券商多將原因歸於板塊估值倍數收縮, 而非公司個別基本面惡化。Rosenblatt 為唯一上修者但評等仍為 Neutral。
- 股價參照: 最近一筆可得成交價為 2026-12-11 內部人賣出區間 85.80 至 90.82 USD, 與平均目標價相比隱含上行空間極大; 但此為交易價格而非即時報價, 僅作數量級參考。

## Retail social

- **Reddit (r/wallstreetbets, r/stocks)**: DATA_UNAVAILABLE。 公開 JSON 端點被 egress proxy 阻擋, 且 WebSearch 未回傳 2026 年 12 月的 CRDO 討論串。無法判斷 thread 熱度或語氣。
- **StockTwits / X / 新聞**: 僅能從標題與文章摘要取得。 最近可定位的 StockTwits 文章日期為 2026-03 前後, 標題多為 "Retail's Extremely Bullish" 與 "Retail Feels Stock Will Recover 'Strongly'" 等。近期文章提到股價經歷近兩年最差單週 (一週跌約 29%), 但 retail 情緒仍被描述為極度看多。文章日期無法完全確認。
- **第三方彙整**: AltIndex 以 NLP 對 Reddit、StockTwits 與論壇打分, 給予 CRDO 情緒分數 87/100 (偏多), 並註記近期情緒較 30 日均值轉弱; 該頁面日期不明。Quiver Quantitative 的 AI 生成摘要指出, 社群討論多著重於 CRDO 在大盤下跌日的韌性, 但上漲日表現落後; 此為自動摘要, 僅供粗略參考。
- **聲量 (buzz volume)**: DATA_UNAVAILABLE。 缺乏 2026-12 的提及次數資料。 唯一量化線索為 StockTwits 於 2025-10 報導的散戶關注度 1 年成長約 460%, 屬舊資料, 不代表當前聲量。
- **Retail 傾向**: 歷史上偏多 (bullish), 最近可得的第三方讀數仍為偏多, 但時效性不足, 應視為低可信度。

**主要主題 (依可得資料歸納)**
1. AI 資料中心連線 (optical / 高速互連) 成長敘事, 為多方主要論點。
2. 銅纜 (copper) 與光學 (optical) 技術路線之爭: 相關新聞曾引發股價波動。
3. 大盤下跌時展現韌性、上漲時相對落後的走勢特性。
4. 2026 年多次目標價下修與股價大幅回檔, 散戶將其視為短期修正而非基本面轉弱 (依文章描述)。
5. 估值與板塊倍數收縮的擔憂。

## Insider activity

查詢區間: 2026-06-22 至 2026-12-22 (6 個月)。來源: pipeline/tools/yf CRDO insider。

**Net 6mo: 公開市場買入 0 筆 / 約 $0M; 公開市場賣出 28 筆, 合計約 $164.6M (金額已標示的部分)。**

| 內部人 | 職稱 | 賣出筆數 | 賣出金額 ($M) | 備註 |
|---|---|---|---|---|
| CHENG CHI FUNG | Chief Technology Officer | 16 | 約 85.6 | 多為每 1 至 2 週固定股數 (約 27,500 股) 賣出, 為最主要賣方 |
| LAM YAT TUNG | Chief Operating Officer | 4 | 約 67.0 | 2026-07-15 與 07-31 大量賣出, 2026-09-25 單筆 100,000 股 (約 20.6M) |
| BRENNAN WILLIAM JOSEPH III | Chief Executive Officer | 2 | 約 5.4 | 另有 2026-06-30 一筆 50,000 股, 金額欄位空白, 無法計入 |
| FLEMING DANIEL W | Chief Financial Officer | 2 | 約 3.5 | 另有 2026-06-30 一筆 25,000 股, 金額欄位空白, 無法計入 |
| LAUFMAN JAMES L | Officer | 2 | 約 2.0 | 2026-09 與 2026-10 各 5,000 股 |
| SUTARDJA PANTAS | Director | 1 | 約 0.3 | 2026-10-12 |
| HOSEIN CLYDE R | Director | 1 | 約 0.9 | 2026-07-01 |

- 贈與與獎勵 (Stock Gift / Stock Award, 金額為 0) 另有多筆, 包括 CEO 2026-07-13 贈與 150,000 股、COO 2026-09-25 贈與 175,000 股, 以及董事 2026-10-13 的 1,222 股獎勵等。這些不計入買賣淨額。
- 數量級自查: LAM 2026-09-25 一筆 100,000 股 × 約 206.5 USD ≈ 20.6M USD, 與快取金額一致。
- 解讀: 本期間內無公開市場買入紀錄, 合計賣出金額高, 且賣出集中於 CTO 與 COO。快取資料未標示 10b5-1 計畫旗標, 因此無法判定是否為預定計畫交易。**需注意: 部分高額賣出價位 (2026-07 至 2026-10 約 200 至 280 USD) 高於 2026-12 最新可得成交價 (約 86 至 91 USD), 顯示內部人在較高價位大量出脫。**

## Ownership shifts

- 內部人持股比例: 約 8.98%
- 機構持股比例: 約 77.96% (占流通股約 85.65%)
- 機構家數: 1,344
- 趨勢: DATA_UNAVAILABLE。 快取僅含單一時點快照, 無法判斷機構集中度是增加或減少。

## Net sentiment score

- **分析師面 (Bullish, 信心: 高)**: 23 位分析師中約 91% 為 Buy 以上, 無賣出評等。但 2026 年目標價持續下修, 信心應扣減。
- **內部人面 (Bearish 傾向, 信心: 中高)**: 6 個月約 $164.6M 公開市場賣出, 零買入, 集中於 CTO 與 COO。
- **散戶面 (Bullish 傾向, 信心: 低)**: 第三方與歷史文章偏多, 但 2026-12 無直接讀數, Reddit 與 StockTwits 直接資料缺失。
- **綜合**: **Neutral 偏多 (confidence: 低至中)**。 分析師與散戶歷史傾向偏多, 內部人淨賣出偏空, 三者抵銷後整體為中性偏多, 但散戶面證據薄弱, 綜合信心受限。

**Divergence flag: 否 (以散戶 vs 分析師而言)**。 散戶與分析師方向一致 (皆偏多), 但散戶面資料過時, 此判斷可信度低。**需注意的分歧**: 分析師偏多與內部人大量淨賣出方向相反, 此為本次最值得留意的訊號, 但多數高額賣出可能屬預定計畫交易, 需進一步確認。

## Data caveats

- yf 快取: Yahoo Finance 即時連線被阻擋, 本報告使用 repo 快取資料 (屬預期狀況)。
- 目標價數字來自不同日期與不同來源的快照, 彼此不一致, 僅供方向性參考。
- Reddit、StockTwits 直接抓取未執行 (依指示不直接存取這些網站), 散戶面僅依 WebSearch 彙整資料。
- 未進行交易建議。

SENTIMENT REPORT COMPLETE
