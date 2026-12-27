# Sentiment — MU as of 2026-12-28

資料來源限制: 本次僅使用 pipeline/tools/yf 與 WebSearch。Reddit (r/wallstreetbets, r/stocks) 與 StockTwits 直接抓取未執行 (依任務指定來源範圍), 相關欄位以 WebSearch 摘要替代並標註為次級來源。Yahoo 端點於執行期間出現 proxy 403 與 cookie/crumb 失敗, yf 回傳資料可能為快取, 未逐筆核對。

## Analyst consensus

分析師分布 (rec_summary, 0m 期, 共 49 家):

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m (最新) | 9 | 34 | 6 | 0 | 0 | 49 |
| -1m | 8 | 36 | 5 | 0 | 0 | 49 |
| -2m | 9 | 36 | 3 | 0 | 1 | 49 |
| -3m | 9 | 36 | 3 | 0 | 1 | 49 |

最新期 43 買進 / 6 持有 / 0 賣出 (買進比例約 88%)。相較 -1m, Buy 與 Strong Buy 合計減少 1 家, Hold 增加 1 家, 與次級來源所述 12 月 Bernstein 由 Outperform 降至 Market Perform 的方向一致。-2m 與 -3m 的 1 家 Strong Sell 已於 -1m 消失。

近期評等與目標價異動 (WebSearch 次級摘要, 未能由 yf 直接驗證):
- 12 月 3 日: Goldman Sachs 升評至 Buy, 目標價 1,100 美元。標題強調 "Despite a Reversal in Investor Sentiment"。
- 12 月 7 日: Bernstein 降評至 Market Perform, 目標價由 1,300 美元降至 760 美元, 認為景氣接近高點。
- 12 月 14 日: 同日有 5 家分析師下修目標價。
- 財報 (FQ1 2027, 12 月 17 日) 後: Bank of America 上調 EPS 預估 (次級來源, 評等方向不明)。

注意: yf 的 recommendations 與 rec_summary 回傳相同的彙總數字, 未提供個別機構的升降評紀錄, 因此上述個別異動僅來自 WebSearch, 未獲 yf 佐證。

## Retail social

- Reddit: DATA_UNAVAILABLE (依任務來源限制未抓取)
- StockTwits / X: DATA_UNAVAILABLE (直接 API 未抓取)。WebSearch 找到的 StockTwits 新聞稿指出散戶情緒仍屬 "bearish" 區間, 標題為 "Retail Traders Aren't Buying The Hype Yet"。此為單一次級來源的敘述, 信心低。
- 聲量 (mention volume) 相對常態: DATA_UNAVAILABLE

Themes (依 WebSearch 結果歸納, 信心低):
- 多方論點: 2027 至 2028 年 DRAM 供給偏緊, CEO Sanjay Mehrotra 表示供需狀況優於 2026 年; Goldman 認為拉回為進場點。
- 空方論點: 景氣接近高點、股價在短期內大幅上漲後估值擁擠; Bernstein 目標價大幅下修; 多家分析師同日下修目標價。
- 價格數據衝突: 來源對 YTD 漲幅的描述互相矛盾 (一處稱 117%, 另一處稱 215.97%), 且一則 Stifel 條目日期與其他來源不符, 此處不採用其數字。

## Insider activity

6 個月窗口: 2026-06-28 至 2026-12-28 (依 yf insider 之 Start Date 篩選)。

Net 6mo: 買進 $0M, 賣出約 $165.4M (合計 9 筆市場賣出)。無公開市場買進紀錄。

| 日期 | 內部人 | 職稱 | 股數 | 金額 (USD M) | 性質 |
|---|---|---|---|---|---|
| 2026-12-23 | WRIGHT MARY ANN | Director | 5,000 | 3.9 | 賣出 |
| 2026-10-16 | DEBOER SCOTT J. | President | 28,544 | 25.7 | 賣出 |
| 2026-08-21 | MEHROTRA SANJAY | CEO | 40,000 | 38.8 | 賣出 |
| 2026-08-18 | SADANA SUMIT | Officer | 15,000 | 14.0 | 賣出 |
| 2026-07-24 | MEHROTRA SANJAY | CEO | 31,285 | 29.0 | 賣出 |
| 2026-07-24 | MEHROTRA SANJAY | CEO | 8,715 | 8.3 | 賣出 |
| 2026-07-23 | ALLEN SCOTT R | Officer | 879 | 0.9 | 賣出 |
| 2026-07-01 | ARNZEN APRIL S | Officer | 40,000 | 43.4 | 賣出 |
| 2026-06-30 | DUGLE LYNN A | Director | 1,300 | 1.5 | 賣出 |

Notable:
- CEO Sanjay Mehrotra 於窗口內賣出合計約 $76.0M (三筆, 2026-07 至 08)。
- 單筆最大為 April S. Arnzen (Officer) 於 2026-07-01 賣出 40,000 股, 約 $43.4M。
- 窗口外 (2026-06-26) 另有 CEO 賣出約 $46.3M, 因落在 6 個月邊界外未計入上表, 若以寬鬆窗口計算合計會更高。
- 其餘為獎勵股與贈與 (Stock Award / Gift), 不計入買賣金額。
- yf 未標示交易是否屬 10b5-1 預定計畫, 此點無法判定。

## Ownership shifts

- 內部人持股: 0.27%
- 機構持股: 79.9% (流通股比例 80.2%)
- 機構家數: 5,223
- 趨勢 (季度變化): DATA_UNAVAILABLE (yf major_holders 僅提供單一時點快照)

## Net sentiment score

Composite: **neutral (偏空混合)**, 信心 **低-中**。

分項判讀:
- 分析師: 偏多。43/49 買進, 0 賣出, 但最新期 Hold 微幅增加且目標價近期多家下修。
- 內部人: 偏空。6 個月約 $165M 賣出、0 買進, 其中 CEO 持續出售。大型股內部人賣出常見於例行計畫, 信號強度有限。
- 散戶: 偏空 (單一次級來源, 信心低)。

Divergence flag: **yes**。分析師整體偏多, 而散戶 (次級來源) 與內部人交易皆偏空。兩者方向相反, 屬值得留意的分歧訊號。

DATA_UNAVAILABLE 項目: Reddit 聲量與論點、StockTwits 直接數據、X 貼文量、機構持股季度趨勢。

SENTIMENT REPORT COMPLETE
