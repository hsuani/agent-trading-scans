# Sentiment — 4977.TW (眾達-KY, PCL Technologies) as of 2026-12-21

資料來源狀態: Yahoo 即時端點 (rec_summary / recommendations / insider / inst_holders) 經 agent proxy 回 403, 快取 `prices/yf/4977.TW.json` (refreshed 2026-12-21T14:54:33Z) 中對應欄位同為空陣列。僅 `major_holders` 與 `info` 有值。Reddit 與 StockTwits 無法取得 (StockTwits DNS 解析失敗)。網路搜尋未找到 2026 年 12 月的散戶或法人買賣超資料。

## Analyst consensus

- 覆蓋家數: 1 家 (`info.numberOfAnalystOpinions = 1`)。`recommendationKey = none`, `recommendationMean = null`。
- 買進 / 持有 / 賣出分布: DATA_UNAVAILABLE (`rec_summary` 空)。第三方彙整 (Investing.com) 顯示 0 買進、0 賣出, 總體共識「中性」, 推定為 1 持有。n=1, 百分比無統計意義。
- 目標價: 12 個月目標價 132.0 TWD (high = low = mean = 132.0)。
- 近期升降評等: DATA_UNAVAILABLE (`recommendations` 空, 無歷史評等變動紀錄)。
- 目標價變動: DATA_UNAVAILABLE (無前次目標價可比)。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE (WebFetch 被擋)。
- StockTwits: DATA_UNAVAILABLE (api.stocktwits.com 無法解析, 需在 session 網路設定中放行)。
- X / 新聞與論壇: 搜尋未找到 2026 年 12 月的散戶貼文。可辨識的零散來源如下, 日期不一致, 僅供背景參考, 不代表 12 月情緒:
  - PoorStock 站上一則 AI 自動技術分析 (標示日期 2026-07-29), 結論偏空, 提及 RSI 超賣。這是系統生成內容, 不是散戶共識。
  - CMoney 股市討論頁: 無日期, 無可用討論內容。
  - 一則經濟日報報導提及公司宣布收購品固集團 100% 股權, 當日盤中急拉並一度漲停。報導日期無法確認, 不能判定為 12 月事件。
- 聲量 (mention count vs 平常): DATA_UNAVAILABLE。
- 散戶傾向 (bullish / bearish / mixed): DATA_UNAVAILABLE (無 12 月可靠樣本)。
- 主要話題: 僅能確認收購品固相關消息與技術面超賣討論, 其餘無法判定。

## Insider activity

Net 6mo: DATA_UNAVAILABLE (`insider` 空)。
- 內部人持股比例 (`insidersPercentHeld`): 9.83%。這是持股水準, 不是交易紀錄。
- 具名 CEO / CFO 買賣: DATA_UNAVAILABLE。

## Ownership shifts

- 機構持股比例 (`institutionsPercentHeld`): 1.06%。流通股口徑 (`institutionsFloatPercentHeld`): 1.18%。
- 機構家數 (`institutionsCount`): 5。
- 機構持股趨勢 (季度變化): DATA_UNAVAILABLE (`inst_holders` 空)。
- 法人買賣超 (三大法人, 外資, 投信): 搜尋僅找到 2026 年 3 月至 4 月的零散報導, 數字彼此不一致, 無法採用於 12 月判斷。例如 4 月下旬一則報導提及近 5 日三大法人買超 3,534 張, 但未附 12 月資料。12 月法人流向: DATA_UNAVAILABLE。
- 流通股與散戶比例 (Investing.com 快照, 日期不明): 上市公司與散戶合計約 75.6%。

## Market context (供換算用)

- 市值 (`info.marketCap`): 12,511,102,976 TWD = 125.1 億 TWD。
- 驗算: 股本 90,989,841 股 × 約 137.5 TWD ≈ 12.51B, 與 市值 吻合。隱含股價約 137.5 TWD 為推算值, 非當日收盤。
- 52 週區間: 高 273.0 / 低 103.0 TWD (`info`)。另一來源列 87.2 – 273.0, 兩者下限不一致, 以 `info` 為準並標註差異。

## Net sentiment score

Composite: **neutral (confidence: 低)**

理由:
- 分析師面只有 1 家覆蓋, 評等中性, 目標價 132 TWD。樣本太小, 不足以代表分析師共識。
- 散戶面 12 月無可靠資料, 無法判定傾向。唯一偏空的訊號來自系統生成的 2026-07 技術分析, 不計入散戶情緒。
- 內部人與法人資料皆為 DATA_UNAVAILABLE 或過期, 無法做淨買賣判斷。

Divergence flag: **DATA_UNAVAILABLE** — 無法判定散戶傾向與分析師傾向是否背離。因此既不能確認也不能排除背離。

## 資料缺口與後續

- 需要恢復 Yahoo 端點 (或更新 `prices/yf/4977.TW.json` 快取) 以取得 `rec_summary`, `recommendations`, `insider`, `inst_holders`。
- 需要放行 api.stocktwits.com 與 www.reddit.com 才能取得社群聲量。
- 12 月法人買賣超建議直接查證交所或 Wantgoo 個股頁面。
- 本報告未使用 2026-12-21 之後的資料。

SENTIMENT REPORT COMPLETE
