# Sentiment — 4977.TW (眾達-KY) as of 2026-12-22

資料來源狀態: Yahoo 即時端點 (rec_summary / recommendations / insider) 經 agent proxy 回 403, 快取 `prices/yf/4977.TW.json` (refreshed 2026-12-22T13:52:35Z) 中對應欄位同為空陣列 (`[]`), 視為 DATA_UNAVAILABLE。`major_holders` 與 `info` 有值。Reddit (www.reddit.com) 與 StockTwits (api.stocktwits.com) 皆無法連線, 均為 DATA_UNAVAILABLE。本次以 WebSearch 補充 2026 年 11 月至 12 月的公開報導與行情頁面。

## Analyst consensus

- 覆蓋家數: 1 家 (`info.numberOfAnalystOpinions = 1`)。第三方彙整 (Investing.com) 顯示 0 買進、0 賣出、1 持有, 總體共識「中性」。n=1, 百分比無統計意義。
- 買進 / 持有 / 賣出分布: 0 / 1 / 0 (第三方彙整, 來源日期不明); 官方 `rec_summary` DATA_UNAVAILABLE。
- 目標價: 12 個月目標價 132 TWD (單一分析師)。以 2026-12-11 盤中報價 120 TWD 計, 目標價高於現價約 10%。
- 近期升降評等 / 目標價變動: DATA_UNAVAILABLE (`recommendations` 空, 無前次目標價可比)。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE (WebFetch 無法連線, 無樣本可計聲量與傾向)。
- StockTwits: DATA_UNAVAILABLE (api.stocktwits.com DNS 解析失敗, 需在 session 網路設定中放行)。
- X / 新聞與論壇: 搜尋未找到 2026 年 12 月可歸屬為散戶的代表性貼文, 無法引用原文。可替代的代理指標如下:
  - 玩股網注意股頁面列出 2026 年 11 月中至 12 月初多筆注意股紀錄, 原因包括當沖比率過高與累積跌幅過大 (來源: [玩股網 attention](https://www.wantgoo.com/stock/4977/attention))。
  - 時報資訊的歷史報導顯示, 該股 2025 年 12 月 16 日因最近六個營業日累積週轉率 147.40% 被列入注意股; 2026 年 3 月 23 日因當沖成交占比過高被列入 (來源: [時報資訊](https://wantrich.chinatimes.com/news/20251217900159-420101), [時報資訊](https://wantrich.chinatimes.com/news/20260324900189-420101))。
- 聲量 (mention count vs 平常): DATA_UNAVAILABLE。
- 散戶傾向: 無法直接判定。行情面顯示 12 月 11 日單日下跌約 9.77% (由 133 跌至 120 TWD), 近一個月跌幅超過三成 (玩股網), 同時反覆被列為注意股, 代表高週轉、投機交易活躍, 但沒有可引用的多空貼文佐證。
- 主要話題 (從新聞與注意股紀錄歸納):
  1. 收購品固集團 100% 股權 (2026-05-08 董事會決議, 目標進軍高精密塑膠與金屬機構元件, 對應 AI 資料中心與 CPO 供應鏈), 消息當日盤中一度漲停 (來源: [udn](https://money.udn.com/money/amp/story/5607/9495008))。
  2. 營收成長與獲利反轉: 2026 年 11 月營收約 2.21 億 TWD, 年增約 119%; 前 11 個月累計年增 44.5% (來源: [TechNews](https://finance.technews.tw/2026/12/09/pcl-4977-202611-financial-report/))。
  3. 高週轉、高當沖比率導致的注意股與處置股風險。

## Insider activity

Net 6mo: DATA_UNAVAILABLE (`insider` 快取為空陣列, 即時端點 403)。
- 內部人持股比例 (`insidersPercentHeld`): 9.83%。這是持股水準, 不是交易紀錄。
- 具名 CEO / CFO 買賣: DATA_UNAVAILABLE。
- 補充: 2026 年有現金增資 (Goodinfo 頁面提及), 增資屬於公司籌資, 不應計入內部人買賣判斷。

## Ownership shifts

- 機構持股比例 (`institutionsPercentHeld`): 1.06%; 流通股口徑 (`institutionsFloatPercentHeld`): 1.18%; 機構家數 (`institutionsCount`): 5。
- 機構持股季度趨勢: DATA_UNAVAILABLE (`inst_holders` 快取為空陣列)。
- 外資 / 投信買賣超:
  - 2026 年 1 月 19 日外資買超 763 張, 投信為 0 (Yahoo 股市快照)。
  - Goodinfo 頁面列出一筆 12 月 11 日外資賣超 720 張、外資持股比例 14.76%, 但頁面未明確標示年份, 無法確認是否為 2026 年資料, 本報告不採用。
  - 2025 年 12 月 24 日前 5 日外資賣超 3,273 張 (時報資訊, 屬 2025 年, 僅作背景)。
  - 2026 年 12 月三大法人買賣超: DATA_UNAVAILABLE。

## Earnings reaction (快取 earnings_dates, 供參考)

| 公告日 | EPS 預估 | 實際 EPS | 差異 |
|---|---|---|---|
| 2026-11-16 | 1.16 | 2.83 | +144% |
| 2026-08-26 | 0.80 | 2.66 | +232.5% |
| 2026-05-15 | 0.67 | -1.18 | -276% |

註: 搜尋來源將 2026-05-15 EPS 記為 -1.00, 與快取的 -1.18 不一致, 以快取為準並標示差異。

## Market context (換算用, 單位 TWD)

| 項目 | 數值 | 換算 / 說明 |
|---|---|---|
| 市值 (`info.marketCap`) | 12,511,102,976 TWD | 約 125.1 億 TWD |
| 股本 | 90,989,841 股 | 市值 / 股本 ≈ 137.5 TWD, 為隱含股價, 非當日收盤 |
| 2026-12-11 盤中報價 | 120 TWD (昨收 133) | 下跌約 9.77% |
| 52 週區間 | 103.0 – 273.0 TWD (`info`) | 另一來源列 87.2 – 273.0, 下限不一致, 以 `info` 為準 |
| 2026 年 11 月營收 | 約 2.21 億 TWD | 年增約 119% |

## Net sentiment score

Composite: **neutral (confidence: 低)**

理由:
- 分析師面: 只有 1 家覆蓋, 評等持有, 目標價 132 TWD, 高於 12 月近期價位。樣本太小, 只能當作弱中性訊號。
- 散戶面: 無可引用的 12 月社群樣本, 無法判定傾向。行情與注意股紀錄顯示 12 月籌碼與價格波動劇烈, 但原因未明。
- 基本面訊號偏多 (11 月營收與 Q3 EPS 大幅超預期), 但這屬於基本面, 不是情緒資料, 不計入情緒分數。
- 內部人與機構資料皆為 DATA_UNAVAILABLE 或缺乏季度變化, 無法做淨買賣判斷。

Divergence flag: **DATA_UNAVAILABLE** — 無法判定散戶傾向與分析師傾向是否背離。若以行情代理判斷, 12 月股價大跌而分析師目標價仍高於現價, 可視為價格面與分析師面方向不一致, 但這不能當作散戶看空的證據。

## 資料缺口與後續

- 需要恢復 Yahoo 端點 (或更新 `prices/yf/4977.TW.json` 快取) 以取得 `rec_summary`, `recommendations`, `insider`, `inst_holders`。
- 需要放行 www.reddit.com 與 api.stocktwits.com 才能取得社群聲量與傾向。
- 12 月三大法人買賣超建議直接查證證交所或 Goodinfo / Yahoo 股市個股法人頁, 以 4977 篩選 2026 年 12 月資料。
- 12 月股價下跌原因未在可取得來源中確認, 建議查閱證交所注意股與處置股公告與公司重大訊息。

SENTIMENT REPORT COMPLETE
