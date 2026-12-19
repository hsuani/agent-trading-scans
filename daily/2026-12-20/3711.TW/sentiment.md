# Sentiment — 3711.TW (日月光投控) as of 2026-12-20

資料截止: 2026-12-20。本報告不含之後日期的資料 (依 DATE 規定視為未知)。今日實際日期為 2026-12-19, 部分新聞來源的時間點不一致, 已於下方標註。

## Analyst consensus
19 家中 **19 buy / 0 hold / 0 sell** (strongBuy 6 + buy 13)。
- 近四個月 (0m / -1m / -2m / -3m) 分布: 19 / 18 / 18 / 18 家, 皆無 hold 或 sell, 評等結構幾乎沒有變化。
- 本月多一家 buy (由 18 增為 19)。工具未提供個別評等變動的日期與機構名稱, 無法確認是哪家升評或新覆蓋。
- 目標價: 工具未提供彙總目標價。搜尋到的個別目標價彼此不一致, 無法用於統一判斷:
  - 美系外資維持「買進」, 目標價由 706 元微調至 707 元 (來源 A, 2026/12 初報導)。
  - 大摩與高盛看好 LEAP (先進封測) 業務, 目標價分別為 338 元、350 元 (來源 B, 時間點不明, 可能早於法說)。
  - 本土 6 家大型投顧普遍看好先進封測需求, 但對獲利速度分歧擴大 (來源 C)。
- 時間不一致: 同期文章股價在 482.50 元 (2026/12/15 收盤) 至 535 元 (2026/12/10 盤中) 之間; 若干目標價 (338–350 元) 低於此區間, 應視為舊報導或不同基準, 不可直接比對。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): **無法取得**。WebFetch 回報 "unable to fetch from www.reddit.com", 本次 session 未允許該來源, 依規則 soft-fail。
- StockTwits: **無法取得**。api.stocktwits.com DNS 解析失敗 (session 網路未允許該網域), 依規則 soft-fail。
- X / 新聞 / 論壇: 以 WebSearch 查詢, 未找到 PTT 股板或 Dcard 上可用的散戶討論串 (搜尋結果以新聞與法人報導為主)。
- 聲量: 無法量化 (缺少社群資料來源)。新聞層面報導量偏高, 內容以法人與營收為主。
- 情緒傾向 (間接, 低信心): 新聞標題整體偏多 (營收創高、外資買進評等、LEAP 放量)。報導也提到 "外資連續賣超" 及 "股價回落", 顯示盤面的資金面偏空。這些是法人與新聞觀點, 不等同散戶情緒。
- 代表性新聞引述 (≤15 字):
  - 「營收連5個月飆新高」 (自由時報焦點股標題)
  - 「日月光後市 兩外資按讚」 (經濟日報)
- Themes:
  1. LEAP 先進封測營收放量 (目標由 37 億美元上修至 40 億美元以上)
  2. 2026 資本支出上修至約 115 億美元, 毛利率有望隨先進封測成長
  3. 月營收強勁: 11 月合併營收 950.30 億元, 年增 61.6%; 1–11 月累計 7,925.32 億元, 年增 35.1%
  4. 外資連續賣超 (2026/12/10 報導, 連續 4 日)
  5. 股價自 12 月初高點回落, 法說後隨大盤回檔

Retail tilt: 無法直接判定 (社群來源缺失)。以新聞與法人觀點代理: **偏多 (基本面) 但資金面偏空**, 信心低。

## Insider activity
Net 6mo: 工具 `insider` 回傳空陣列, 無可用的近六個月內部人交易紀錄。
- 淨買入: 0 億 TWD (無資料)
- 淨賣出: 0 億 TWD (無資料)
- Notable: 無。
- 注意: 空值可能代表資料缺漏而非真的無交易 (Yahoo cookie/crumb 取得失敗, 工具降級執行), 應以 TWSE/MOPS 公開申報資料再行核對。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 24.5%
- 機構持股 (institutionsPercentHeld): 34.2%
- 流通股中機構持股 (institutionsFloatPercentHeld): 45.3%
- 機構數量 (institutionsCount): 451
- 趨勢: 工具只提供單期快照, 無法判定增減方向, 標示為 "趨勢未知"。

## Data gaps and source status
| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | 成功 (但無個別評等變動明細與目標價) |
| yf insider | 回傳空值, 疑為資料缺漏 |
| yf major_holders | 成功, 單期快照 |
| Reddit (2 個 subreddit) | 無法存取 (session 網路限制) |
| StockTwits | 無法存取 (DNS 失敗) |
| WebSearch 新聞/法人 | 成功, 日期混雜, 需人工核對 |
| Yahoo cookie/crumb, cnyes, TWSE 直連 | 被 proxy 403 擋下 (guce / query2 / fc.yahoo.com / mis.twse.com.tw / ws.api.cnyes.com) |

## Net sentiment score
Composite: **偏多 (bullish), 信心低**。
- 分析師面: 高度偏多 (19/19 buy, 無 hold/sell, 結構穩定), 權重高。
- 散戶面: 無法量測 (Reddit / StockTwits 皆不可用)。
- 新聞與資金面: 基本面新聞偏多, 但外資連續賣超、股價自高點回落, 呈現分歧。
- 內部人: 無資料, 不計入分數。

Divergence flag: **無法判定 (缺少散戶資料)**。若以新聞/法人觀點代理, 分析師偏多與資金面偏空之間存在分歧, 值得後續 Phase 核對。

SENTIMENT REPORT COMPLETE
