# Sentiment — ETN as of 2026-12-08

資料來源狀態: Reddit (r/wallstreetbets, r/stocks) 與 StockTwits 無法取得 (見 Retail social 段)。yf 工具的 `recommendations` 與 `rec_summary` 回傳相同的彙總趨勢, 無個別升降評等事件; `insider` 與 `major_holders` 正常取得。

## Analyst consensus

yf 彙總 (0m 期): 5 Strong Buy / 17 Buy / 6 Hold / 0 Sell / 0 Strong Sell, 共 28 位分析師。買進方 22 家 (約 79%), 持有 6 家, 無賣出。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m (現在) | 5 | 17 | 6 | 0 | 0 | 28 |
| -1m | 5 | 17 | 6 | 0 | 0 | 28 |
| -2m | 5 | 18 | 4 | 0 | 1 | 28 |
| -3m | 5 | 18 | 4 | 0 | 1 | 28 |

近兩個月 (-2m 到 0m) 的變化: 1 家 Strong Sell 轉為 Hold 或消失, Hold 由 4 增至 6, Buy 由 18 減至 17。方向上略偏保守, 但沒有新增賣出評等。個別升降評等的日期與機構名稱 yf 工具無法提供。

網路資料 (日期不明, 僅供參考, 未與 yf 交叉驗證):
- Barchart 報導 24 家分析師: 17 Strong Buy / 2 Moderate Buy / 5 Hold, 共識 "Strong Buy"。
- Investing.com 快照: 23 Buy / 3 Hold / 1 Sell, 平均 12 個月目標價約 464.59 USD。
- Zacks 評等為 Hold, 理由為估值偏貴與分析師看法分歧。
- 一篇引用 2025 年 12 月升評的文章指出 Wolfe Research 認為股價可能已見底。

目標價缺口: 若平均目標價約 465 USD 為真, 與本報告內 insider 買進價 (11 月約 306–346 USD) 有明顯落差。但目前股價未由本次資料直接確認, 見「資料限制」。

## Retail social

- Reddit: 無法取得。WebFetch 回傳 "unable to fetch from www.reddit.com", 依規則跳過, 不推論散戶傾向。
- StockTwits / X: StockTwits 的 API 網域 (api.stocktwits.com) 在本次環境無法解析 (DNS 失敗), 需在 session 網路設定中允許該網域後才能重試。X 端無直接貼文資料。
- 替代訊號 (網路搜尋, 非 Reddit 原文): 一篇 Quiver Quantitative 頁面的 AI 摘要提到, ETN 常出現在談論超大規模資料中心電力配送與液冷方案的討論串中。此摘要為 AI 條列, 不能當作討論量統計。
- 散戶聲量 (buzz volume): 無法量化, 無從與歷史基準比較。
- 新聞 chatter 傾向: 偏多 (資料中心訂單與液冷成長為主軸), 但估值面有保留聲音。一篇 Motley Fool 分析認為公司「合理偏貴」, 以 2027 年預估計算 EV/EBITDA 約 19 倍。
- Themes (由新聞與摘要歸納, 非散戶原文):
  - AI 資料中心電力與液冷需求 (資料中心訂單, 網路文章提及年增 70% 與 200%, 期別與來源不一致, 未核實)
  - 收購 Boyd Thermal (液冷技術) 的整合與成長
  - 估值偏高, 追高風險
  - 開關設備 (switchgear) 產能擴充

## Insider activity

以 2026-06-08 至 2026-12-08 為 6 個月窗口, 只計公開市場買賣 (Purchase / Sale), 不計選擇權行使, 無價格的股票獎勵與扣繳 (無價格的 Awada 2026-11-03 2,912 股與 Wadecki 2026-10-02 997 股未計入, 性質未確認)。

Net 6mo: $0.91M 買進 (6 筆, 4 人) / $8.49M 賣出 (2 筆, 2 人) / 淨額約 -$7.58M。

| 日期 | 姓名 | 職稱 (資料標示) | 類型 | 股數 | 價格 (USD) | 金額 (USD M) |
|---|---|---|---|---|---|---|
| 2026-08-04 | Wadecki, Adam A. | Officer | 賣出 | 525 | 440.54 | 0.23 |
| 2026-08-11 | Monesmith, Heath B | Officer (2026-02 記錄為 President) | 賣出 | 18,036 | 458.04 | 8.26 |
| 2026-08-13 | Johnson, Gerald | Director | 買進 | 200 | 455.90–469.93 | 0.09 |
| 2026-11-16 | Johnson, Gerald | Director | 買進 | 300 | 338.82 | 0.10 |
| 2026-11-16 | Foster, David B | Officer | 買進 | 200 | 346.24 | 0.07 |
| 2026-11-20 | Foster, David B | Officer | 買進 | 150 | 323.60 | 0.05 |
| 2026-11-20 | Ruiz Sternadt, Paulo | Officer and Director | 買進 | 300 | 322.63 | 0.10 |
| 2026-11-25 | Trabacchin, Andrea | Officer | 買進 | 1,650 | 305.61 | 0.50 |

Notable:
- Monesmith (Officer) 2026-08-11 先行使選擇權 20,041 股 (行權價 130.86–171.31 USD), 同日賣出 18,036 股, 金額約 8.26M USD, 為窗口內最大一筆賣出, 占賣出金額約 97%。
- Trabacchin (Officer) 2026-11-25 買進 1,650 股, 約 0.50M USD, 為窗口內單筆最大買進。
- 11 月 16 至 25 日出現 4 位內部人 (含 1 位董事兩度買進) 的密集買進, 買價約 306–346 USD, 低於 8 月賣出價。
- 窗口內無 CEO 或 CFO 的公開市場買賣紀錄 (資料標示職稱中無 CEO/CFO 字樣; 職稱對應未向外部確認)。
- 前期背景 (非本窗口): 2025 年 5 月與 2026 年 2 月有較多高階主管賣出 (例如 2026-02-12 Ruiz Sternadt 賣出約 4.18M USD, 另行權 1.15M USD)。

解讀 (不構成交易建議): 金額上以賣出為主, 但賣出集中於 8 月股價較高時的單一主管行為。11 月的買進分散於多人, 且發生在股價 (依買價推估) 回落之後。兩者不能直接相加判斷方向。

## Ownership

- 機構持股比例: 88.49% (流通股 88.61%), 機構數 3,586 家
- 內部人持股比例: 0.14%
- 目前僅為單一時點快照, 無時間序列, 無法判斷機構集中度的變化方向。

## Net sentiment score

Composite: 偏多 (bullish lean), 信心中低。

依據:
- 分析師面偏多: 79% 買進, 無賣出, 近兩個月微幅轉向 Hold。
- 內部人面中性偏分歧: 窗口淨賣出 7.58M USD, 但 11 月出現多人密集買進 (買進金額 0.91M USD)。
- 散戶面: 無法取得 Reddit / StockTwits 資料, 不計分。
- 新聞面偏多 (資料中心與液冷主題), 但估值批評明確。

Divergence flag: 無法判定。散戶傾向資料缺失, 不能確認是否與分析師傾向相反。若日後取得散戶資料, 可特別比對: 分析師 79% 買進 vs 散戶 (未知)。

## 資料限制

1. Reddit 與 StockTwits 無法取得 (Reddit 被擋; api.stocktwits.com DNS 解析失敗, 需允許網域後重試)。
2. yf `recommendations` 只回傳彙總趨勢, 無個別升降評等事件, 「近期升降評」段落僅能以彙總變化推估。
3. 網路搜尋的分析師家數與目標價來源日期不一, 與 yf 數字不一致 (yf 28 家, Barchart 24 家, Investing.com 24 家), 以 yf 為主。
4. 網路搜尋的一則摘要稱 ETN 2026 年股價上漲約 41.8%, 但 insider 買價 (11 月約 306–346 USD) 與 8 月賣價 (約 458 USD) 顯示 8 至 11 月有大幅回落。兩者衝突, 本報告未能確認 12 月 8 日的實際股價, 未採用該 41.8% 數字。建議由價格資料來源另行確認現價後再解讀目標價缺口。

SENTIMENT REPORT COMPLETE
