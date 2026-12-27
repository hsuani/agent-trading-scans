# Sentiment — CBRS as of 2026-12-28

## Analyst consensus
14 家覆蓋 (yf rec_summary, 當期): 3 strong buy / 10 buy / 1 hold / 0 sell / 0 strong sell。買進類 13 家 (約 93%)，持有 1 家，賣出 0 家。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 當期 (0m) | 3 | 10 | 1 | 0 | 0 |
| -1m | 3 | 8 | 0 | 0 | 0 |
| -2m | 3 | 8 | 0 | 0 | 0 |
| -3m | 3 | 7 | 1 | 0 | 0 |

近 3 個月買進類由 10 增至 13 家，賣出評等始終為 0。Recent moves: yf recommendations 工具回傳內容與 rec_summary 相同 (僅彙總快照)，個別分析師升降級明細 DATA_UNAVAILABLE。目標價變動 DATA_UNAVAILABLE (yf 無此欄位)。

WebSearch 二手摘要 (未能逐一核對原始來源): Needham 於 12/2 維持 Buy、目標價 $200；UBS、Citigroup 於 6 月與 11 月列出較高目標價；Wedbush 列出較低目標價 (數字未取得)。另一 VCP Scanner 頁面 (12/18) 稱無共識目標價、覆蓋分析師為 0，與 yf 的 14 家不一致，本報告以 yf 為準並標註此衝突。

## Retail social
- Reddit: DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 search.json 皆無法連線 (WebFetch 回傳無法存取)，無貼文樣本，無法判定 tilt。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析網域 (session 網路未允許)，未重試。
- X / 新聞聊天 (WebSearch 標題與摘要，非原文):
  - Quiver Quant 系列標題顯示近期單週股價波動劇烈 (分別有「單週下跌 20%」「單週上漲 15%」「單週上漲 17%」「單週下跌 4%」等標題，日期未標示)。
  - Benzinga 情緒頁與 SentiSense 顯示 30 日情緒為中性 (截至 11/17)，但該時點近 7 日偏多。
  - 聲量: 無 mention count 可量化，定性 DATA_UNAVAILABLE。
- Tilt: 無法可靠判定。網路摘要整體為中性、多空並存。
- Themes (依網路摘要歸納):
  1. Meta 相關交易是否成為上行催化劑 (多方論點)
  2. 估值偏高的質疑 (空方論點)
  3. 股價大幅波動與價格資料互相矛盾 (網路上引用 $178、$218、$141.5 等不同價位，日期不一致)
  4. 內部人大額減持 (見下節)

## Insider activity
區間: 2026-06-28 至 2026-12-28 (6 個月)。採計 yf insider 中有成交價與股數的賣出列；排除贈與 (Stock Gift)、授予 (Stock Award) 與無金額的衍生列以避免重複計算。

| 指標 | 數值 |
|---|---|
| 公開市場買進 (USD M) | 0 (無) |
| 公開市場賣出合計 (USD M) | 約 444.1 |
| 淨額 (USD M) | 約 -444.1 |
| 賣出交易列數 | 26 |

按人員 (USD M，依 yf 成交金額加總，已與 Mallick 9/29 的 396,000 股 × 約 $204 ≈ $80.8M 等單筆做比對，量級一致):

| 人員 | 職位 | 賣出金額 (USD M) | 主要交易 |
|---|---|---|---|
| Sean Lie | CTO | 約 208.9 | 8/21 賣出 726,540 股，約 $151.1M；9/25 與 10/27、12/1 各 6 萬至 12 萬股 |
| Andrew D. Feldman | CEO | 約 64.8 | 8/21 賣出 237,559 股，約 $47.3M；9/4、11/18 亦有賣出 |
| Dhiraj Mallick | COO | 約 99.2 | 9/29 賣出 396,000 股，約 $80.8M；8/18 約 $8.6M |
| Steven Vassallo | Director | 約 21.4 | 8/14 與 9/4 各賣出 5 萬股 |
| Susan Lior | Director | 約 24.8 | 11/27 與 12/14 合計約 $24.8M |
| Eric Vishria | Director | 約 15.7 | 8/17 賣出 68,268 股 |
| Robert Komin | CFO | 約 6.6 | 9/29 賣出 32,500 股 |
| Yagnesh Patel | Officer | 約 2.6 | 多筆小額賣出 |

Notable: CEO 與 CFO 皆有賣出，CFO 僅 9/29 一筆。CTO 為 6 個月內賣出金額最大者。
其他: 贈與 (非市場交易) 包括 Lie 合計約 30.1 萬股、Feldman 5 萬股；授予 (Grant) 包括 Patel 9,000 股 (11/25) 與 15,000 股 (6/26)。
衍生證券轉換: 5/15 有 Vassallo 相關、Benchmark、Foundation Capital 等轉換列合計約 4,340 萬股 (轉換價 $279.72)，非市場賣出，但屬潛在供給，已留意。
價格提示: 內部人成交價由 8 月約 $196–240、9 月約 $195–216，回落至 11 月約 $89–95、12 月約 $102–117 (依成交價推估，非即時報價)。賣出在價格下跌後仍持續。
資料限制: 網路摘要引用 "130 sales / 0 purchases over six months"，日期與口徑不明，無法與 yf 的 26 筆交易列對齊，未採用。10b5-1 計畫與否無法從 yf 驗證。

## Ownership shifts
- 內部人持股 6.90%；機構持股 67.90% (流通股口徑 72.93%)；機構家數 680。
- 機構集中度趨勢 (多期比較): DATA_UNAVAILABLE，僅有單一時點快照。

## Net sentiment score
- 分析師: 偏多 (信心: 高)。13/14 買進類、賣出 0；但評等趨勢僅 4 期彙總，個別升降級與目標價缺失。
- 內部人: 偏空 (信心: 中高)。6 個月約 $444M 賣出、0 筆公開市場買進，多位高管與董事持續賣出；需留意可能為計畫性交易，無法驗證。
- 散戶: 無法判定 (信心: 低)。Reddit 與 StockTwits 皆不可用，僅有網路摘要，整體中性、多空並存。
- Composite: 中性 (信心: 低)。分析師偏多與內部人淨賣出相互抵消，散戶端資料缺失，無法形成明確方向。

Divergence flag: 是 (部分)。分析師偏多 vs 內部人大額淨賣出 為明確背離；散戶 tilt 因資料缺失，無法判定是否與分析師背離。

資料品質註記:
- 股價來源互相矛盾 ($141.5 / $178 / $218)，本報告未以網路價格做任何計算。
- 分析師家數 14 (yf) vs 0 (VCP Scanner)，以 yf 為準。
- Reddit、StockTwits 為 DATA_UNAVAILABLE，不以過往報告補位。

本報告為情緒彙整，不構成交易建議。

SENTIMENT REPORT COMPLETE
