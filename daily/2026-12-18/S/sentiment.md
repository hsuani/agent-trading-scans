# Sentiment — S (SentinelOne) as of 2026-12-18

資料說明: 本報告以 2026-12-18 為基準日。12-18 當日股價與 12-18 之後的資料視為未知。Reddit 與 StockTwits 因 proxy 封鎖無法取得 (DATA_UNAVAILABLE)，未重試。yf 的 Yahoo 端點部分連線失敗，但 cache fallback 取得 rec_summary、insider、major_holders 數據。

## Analyst consensus

| 項目 | 數值 (count) | 備註 |
|---|---|---|
| Strong Buy | 3 | |
| Buy | 14 | |
| Hold | 15 | |
| Sell | 0 | |
| Strong Sell | 1 | |
| 合計 | 33 | 買方 17 (約 52%)、持有 15、賣方 1 (約 3%) |

3 個月趨勢 (yf rec_summary 各期快照): 買方 (Buy + Strong Buy) 由 -3m 的 19 降至 0m 的 17；持有由 15 升至 15 (持平)；強烈賣出由 0 變為 1。

注意: yf `recommendations` 回傳的內容與 `rec_summary` 相同，屬於期間彙總快照，不是逐筆評等變動紀錄，因此無法從 yf 取得單一評等的調整日期。以下調整動態來自 WebSearch 摘要，日期與數字在來源之間有衝突，屬暫定資料:

| 日期 | 券商 | 動作 | 目標價 (USD) |
|---|---|---|---|
| 2026-02-07 | Goldman Sachs | 目標價下調 (軟體估值重設) | 16.50 |
| 2026-05-29 | Bank of America | 升至 Buy (MarketScreener 摘要) | 20 |
| 2026-05-29 | Raymond James | 降至 Market Perform (同來源，與 BofA 同日) | 未提供 |
| 2026-06-07 | Scotiabank | 升至 Sector Outperform | 23.50 (由 16 調升) |
| 2026-09-17 | Bernstein | 由 Outperform 降至 Market Perform (單一 Fintel 紀錄) | 未提供 |
| 2026-10-06 | FBN Securities | 降至 Sector Perform | 未提供 |
| 2026-10-07 | Yorkville | 首次評等 Outperform | 32 |
| 2026 Oct (日期不明確) | Rosenblatt | 維持 Buy | 25 升至 28 |
| 2026 Oct (日期不明確) | Wedbush | 維持 Outperform | 25 升至 27 |
| 未標註 | Deutsche Bank | 降至 Hold | 17 升至 24 |
| 未標註 | Piper Sandler | 降至 Neutral | 17 |

2026-12 月內的評等變動: DATA_UNAVAILABLE。

目標價共識 (來源與快照時點各異):
- Investing.com 平均目標價約 19.68 USD (31 位分析師，快照日期不明)
- Benzinga 約 21 USD (24 位分析師)
- Fintel 平均 21.65 USD (約 2026-09)
- StreetInsider 近 12 個月平均 23.98 USD
- StockStory 報導平均目標價 20.82 USD

股價比對: 2026-12-03 收盤 26.58 USD；2026-12-04 財報後上漲約 16%，報導之 52 週新高約 28.89 USD；內部人於 2026-12-07 以 32.88 USD 出售。12-07 之後的股價: DATA_UNAVAILABLE。以已知價位看，股價已高於多數目標價平均值。

## Retail social

- Reddit: DATA_UNAVAILABLE (proxy 封鎖 r/wallstreetbets 與 r/stocks 的 JSON 端點，未重試)。
- StockTwits: DATA_UNAVAILABLE (proxy 封鎖)。
- X / 新聞討論 (WebSearch 替代):
  - 一篇 StockTwits 文章描述零售情緒為 "extremely bullish"，但其標題指涉 2024 年 2 月的高點，時效性存疑。
  - 另一篇報導指零售情緒曾飆升至非常看多，但未轉化為股價持續回升，且發布於 12 月上漲之前。
  - 2026-12-04 之後的新聞與零售討論: 未取得。
- 聲量 (buzz volume): 無法量化與歷史基準比較，定性判斷為財報後討論度升高，但缺乏可驗證的提及次數。

## Retail tilt

- 傾向: 偏多 (bullish)，但信心低。依據為 StockTwits 摘要與財報後的新聞氛圍，證據時效性不足。
- 主要主題 (來自新聞摘要，非社群原文):
  - 財報超預期與上調全年展望 (2026 年 12 月初)
  - 年度經常性收入 (ARR) 突破 10 億美元里程碑
  - 股價自 2026 年 4 月低點幾乎翻倍後，「該不該獲利了結」的質疑
  - 成長放緩與 CFO 於 2026 年 1 月離職的疑慮
- 代表性摘要 (非原文引用，已改寫): 散戶情緒偏多，但對估值與持續性有分歧。

## Insider activity

統計區間: 2026-06-18 至 2026-12-18 (6 個月)。金額為 USD，單位 M。

Net 6mo: 公開市場買入 0.0 M，公開市場賣出約 29.6 M (依 yf 回傳之 Value 欄位加總，未計入無金額之衍生性證券行使列)。淨額 約 -29.6 M (淨賣出)。

買賣分項 (USD M, 依職稱):

| 職稱 | 人員 | 賣出金額 (M) | 佔比 (約) | 備註 |
|---|---|---|---|---|
| CEO | Tomer Weingarten | 約 22.0 | 74% | 2026-10-05 單筆賣出約 13.3 (527,368 股，約 25.26 USD)；同日行使 500,000 股衍生性證券 (行使價 9.74) |
| CFO | Sonalee Parekh | 約 2.6 | 9% | 2026-10-06 賣出約 1.3 |
| President | Barry Padgett | 約 1.1 | 4% | 多次定期賣出 |
| 其他 | Conder、Tomasello、Pinczuk 等 | 約 3.9 | 13% | 董事與其他高管 |

- 最大單筆: CEO Weingarten 2026-10-05 賣出約 13.3 M USD (527,368 股 × 25.26 USD，已以手算核對)。
- 賣出價格區間由 2026-06 的約 14.6 USD 上升至 2026-12-07 的 32.88 USD，屬股價大幅上漲期間的持續減持。
- 交易型態觀察: CEO 於多個月份出現約 57,941 股的重複性賣出，符合 10b5-1 排程的可能性，但本資料未能驗證是否依 10b5-1 計畫執行。
- 6 月 25 日與 4 月 15 日的董事與高管股票獎勵 (0 USD) 不計入買入。
- 2025-12-16 有董事 Mark Peek 公開市場買入 40,000 股 (約 0.6 M USD)，已超出 6 個月區間。

## Ownership shifts

- 機構持股: 89.3% (institutionsPercentHeld)，機構持股占浮動籌碼 90.1%，機構數量 686 家。
- 內部人持股: 0.875%。
- 持股比例趨勢 (季度變化): DATA_UNAVAILABLE (yf 僅提供單一快照，無歷史比較)。

## Net sentiment score

- 分析師面: 中性偏多。買方約 52%、持有約 45%、賣方約 3%。目標價平均值 (約 20-24 USD) 低於最近已知股價 (約 27-33 USD)。信心: 中。
- 散戶面: 偏多。來源為 StockTwits 摘要與新聞，缺乏 Reddit 與 StockTwits 原始資料。信心: 低。
- 內部人面: 偏空。6 個月內 0 筆公開市場買入，約 29.6 M USD 賣出，主要由 CEO 執行。信心: 中。無法判斷是否為 10b5-1 排程性質。
- 綜合: 中性 (neutral)，信心低至中。分析師與散戶偏多，內部人持續減持，且股價已高於多數目標價。

Divergence flag: 否 (按定義比較散戶與分析師方向，兩者皆為偏多/中性偏多，同向)。
補充旗標: 是 — 內部人淨賣出與分析師/散戶偏多方向相反，值得留意。另一項值得注意的落差為股價高於分析師平均目標價。

資料缺口: Reddit、StockTwits、2026-12-18 當日與之後的股價與評等變動、持股比例的時間序列趨勢。

SENTIMENT REPORT COMPLETE
