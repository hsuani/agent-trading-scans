# Sentiment — PANW as of 2026-12-18

資料說明: yf 工具回傳走快取 (Yahoo 端點於本次 session 經 proxy 403, 屬預期 cache fallback)。Reddit 與 StockTwits 直連按指示未重試, 改以 WebSearch 取得間接資料, 多數條目日期不明, 已逐項標註。2026-12-18 之後資料一律視為未知。

## Analyst consensus

評級分布 (yf rec_summary, 最新期 0m):

| 評級 | 0m (當期) | -1m | -2m | -3m |
|---|---|---|---|---|
| Strong Buy | 10 | 10 | 10 | 10 |
| Buy | 33 | 34 | 32 | 32 |
| Hold | 9 | 10 | 12 | 11 |
| Sell | 1 | 1 | 1 | 1 |
| Strong Sell | 1 | 0 | 0 | 1 |
| 合計 | 54 | 55 | 55 | 55 |

- 當期: 54 家中 43 家 Buy 或 Strong Buy (約 80%), 9 家 Hold (約 17%), 2 家 Sell 或 Strong Sell (約 4%)。
- 3 個月趨勢: Buy 側比重由約 76% 升至約 80%, Hold 由 11 家降至 9 家, 賣方家數持平。偏向小幅上調, 變動幅度不大。
- 共識目標價: 本次 yf 未提供 price target 欄位。WebSearch 引用 Benzinga 約 2026-07 的資料, 33 家平均目標價約 USD 324 (日期為 2026-07, 不具當期代表性)。

近期評級與目標價變動 (WebSearch 彙整, 來源為二手新聞, 未逐一核對原始報告):

| 日期 | 券商 | 動作 | 目標價 (USD) | 備註 |
|---|---|---|---|---|
| 2026-11-23 | Phillip Securities | 升評 Neutral 至 Buy | 418 (由 346 上調) | 最新可確認的評級變動 |
| 2026-08-24 | Benchmark | 重申 Buy | 400 | 日期可確認 |
| 2026-07 | Argus Research | 重申 Buy | 425 (由 320 上調) | 月份可確認 |
| 2026-07 | Capital One | 升評 Overweight | 421 | 月份可確認 |
| 2026-05-06 | BTIG | 重申正面 | 216 (上調) | 日期可確認 |
| 2026-03 | Arete | 雙升級 Sell 至 Buy | 185 (由 150 上調) | 月份可確認 |
| 2026-02-10 | Stifel | 重申 Buy | 200 (由 225 下調) | 日期可確認 |
| 2026-02 | JPMorgan | 維持 Overweight | 200 (由 225 下調) | 2026-02 財報後 |
| 日期不明 | Mizuho | 上調 | 265 (由 200 上調) | 日期不明 |
| 日期不明 | Wells Fargo | 首次覆蓋 Overweight | 200 | 日期不明 |
| 日期不明 | Berenberg | 首次覆蓋 Buy | 215 | 日期不明 |
| 日期不明 | Citi | 重申 Buy | 400 | 來源僅列 Barchart 數據, 日期不明, 與其他數據衝突 |

解讀注意:
- 2026 年初至春季的目標價 (約 185 至 216) 明顯低於 2026 年 11 月至 12 月內部人賣出成交價 (約 USD 342 至 407)。這些舊目標價多半已被股價超越, 不能直接當作當前上檔空間。
- 2026 年夏秋以後的目標價集中在 USD 400 至 425, 與近期成交價接近。
- WebSearch 另有一則 Cantor 重申 Overweight 的報導, 內文指向 F1Q26 財報, 但發布脈絡是 2025-12, 已排除, 不納入本報告。
- 來源之間對 YTD 漲幅與股價的描述互相衝突 (例如某篇稱 YTD +91%, 另一篇稱 YTD +6.7%), 因此不採用任何 YTD 數字。

## Retail social

- Reddit: DATA_UNAVAILABLE (直連 Reddit JSON 經 sandbox proxy 阻擋, 依指示未重試)。間接資料: AltIndex 頁面顯示 Reddit 情緒 65/100 (中性偏多), 約 20 則提及/日, 頁面標示更新於 2026-08-09, 已過期。一則高讚串文質疑估值 (約 299 倍本益比), 獲約 415 讚, 屬估值爭論而非單純追價。
- StockTwits / X: StockTwits 直連 DATA_UNAVAILABLE。間接資料: AltIndex 綜合情緒 78/100 (偏多), 日期不明; StockTwits 提及量約 298 則/日, 據稱較三個月前下降約 70%, 顯示散戶討論降溫。StockTwits 自家報導多為財報後 "extremely bullish" 的描述, 日期為 2024 至 2025, 不具當期代表性。
- 代表性標題 (僅引用標題, 日期不明): "Palo Alto Networks Stock Slips Ahead Of Earnings, But Retail's Extremely Bullish"。
- 語氣: 整體偏多 (AltIndex 綜合分數), 但 Reddit 分數僅中性, 且所有數據多為 2026-08 以前或日期不明。散戶傾向的可信度低。
- 主題 (重複出現):
  1. 收購與 AI 安全布局被視為正面催化劑 (AOL 報導 2 月 Reddit 情緒由偏空轉偏多, 與併購與 AI 安全公告有關)。
  2. 估值偏高: 本益比極高, 是主要反方論點。
  3. 財報後目標價上調引發追價聲量。

## Insider activity

Net 6mo (2026-06-18 至 2026-12-18, yf insider): 買入 USD 0.0M (0 筆公開市場買入), 賣出 USD 82.0M (18 筆 Sale 交易, 7 位內部人)。資料最後一筆為 2026-12-10。

主要賣方:
- GOETZ JAMES JOSEPH (Director): 2026-12-01 賣出 95,000 股, 約 USD 38.2M (成交價 393 至 407), 本期最大單筆。另 2026-09-17 賣出 20,000 股 (約 USD 7.5M), 2026-06-12 賣出 20,000 股 (約 USD 5.6M)。
- JENKINS WILLIAM D JR (President): 2026-11-02 與 2026-11-04 合計賣出約 56,214 股, 約 USD 19.9M。
- GOLECHHA DIPAK (CFO): 2026-09-24 賣出 27,500 股, 約 USD 10.8M; 2026-06-23 賣出 5,000 股, 約 USD 1.4M。
- PAUL JOSHUA D. (Officer): 多次小額定期賣出 (約 900 至 1,100 股/次), 符合規律性交易特徵。
- 期間內有數筆董事股票獎勵 (Stock Award, 2026-12-08, 2026-10-30 等) 與股票贈與 (Stock Gift, 2026-12-10), 無現金流, 未計入上述淨額。

執行長 ARORA NIKESH 在本 6 個月窗口內無交易紀錄。

解讀: 未見任何公開市場買入, 且賣出集中在股價區間高檔 (約 USD 340 至 407)。CEO/CFO 本期賣出量不大, 但總量屬偏空訊號。部分交易可能屬 10b5-1 預定計畫, 工具無此欄位, 無法確認, 標記為 DATA_UNAVAILABLE。

## Ownership shifts

- 機構持股比例: 84.3% (流通股 84.9%), 機構家數 4,112 家。
- 內部人持股比例: 0.64%。
- 趨勢: yf major_holders 僅提供當期快照, 無時間序列, 無法判斷季度增減。機構持股趨勢: DATA_UNAVAILABLE。

## Net sentiment score

- 分析師面: 偏多 (80% Buy 側, 3 個月小幅上調)。信心: 中高。但目標價分布有明顯時序落差, 早期舊目標價偏低。
- 散戶面: 偏多但證據薄弱 (AltIndex 綜合 78/100 偏多, Reddit 65 中性, 討論量下降, 多數數據已過期)。信心: 低。
- 內部人面: 偏空 (6 個月淨賣 USD 82.0M, 零買入)。信心: 中 (交易量與集中度可見, 但計畫性交易無法排除)。
- 綜合評分: 中性偏多 (neutral-to-bullish), 信心中低。分析師與散戶方向一致偏多, 內部人賣出是主要不一致訊號。

Divergence flag: 否 (散戶與分析師同向偏多)。部分分歧: 內部人淨賣出與分析師偏多不一致, 需留意。

## 限制與 DATA_UNAVAILABLE 清單

- Reddit 直連資料: DATA_UNAVAILABLE (proxy 阻擋)。
- StockTwits 直連資料: DATA_UNAVAILABLE (proxy 阻擋)。
- 當期共識目標價 (yf 未提供): DATA_UNAVAILABLE。
- 機構持股時間序列: DATA_UNAVAILABLE。
- 內部人交易是否為 10b5-1 計畫: DATA_UNAVAILABLE。
- 2026-12-18 當日股價: 本報告未直接取得, 僅以內部人成交價區間作參考。

SENTIMENT REPORT COMPLETE
