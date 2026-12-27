# Sentiment — NBIS as of 2026-12-28

資料來源狀態: yf (analyst / insider / ownership) 可用; Reddit 與 StockTwits 無法取得 (DATA_UNAVAILABLE); Serenity 推文來自本地 `serenity/serenity.json` (source_updated_at 2026-12-26); WebSearch 可用但日期混雜, 僅作主題參考。

## Analyst consensus

24 家分析師: 4 strong buy / 12 buy / 7 hold / 1 sell / 0 strong sell → 買方評級 16 家 (67%), 持有 7 家 (29%), 賣方 1 家 (4%)。

| 期間 | strong buy | buy | hold | sell | strong sell | 買方合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 4 | 12 | 7 | 1 | 0 | 16 |
| -1m | 3 | 13 | 5 | 1 | 0 | 16 |
| -2m | 2 | 13 | 6 | 1 | 0 | 15 |
| -3m | 2 | 12 | 5 | 1 | 1 | 14 |

- 近期動向: 買方評級數大致持平 (14→16), 但持有由 5 升至 7, 且 -3m 時的 1 家 strong sell 已消失。方向上屬於部分買方降為持有, 而非大規模翻空。
- 具名異動 (WebSearch, 日期未完全核實, 僅供參考): Cantor Fitzgerald 降至 Neutral, 目標價自 $182 降至 $125 (理由: 資料中心延遲、第三季獲利品質、先於營收的支出增加); Baird 降評並將目標價自 $200 降至 $110; Canaccord 維持買進, 目標價 $190; Seeking Alpha 分析師評為 Sell。
- 目標價: 有來源指平均目標價自 $291 (9 月初) 降至約 $227, 另一份調查顯示平均 $258.50, 兩者不一致, 以區間理解。
- 注意: 評級數 (yf) 與具名降評 (WebSearch) 的日期未在同一來源內對齊, 不宜單獨引用某一具名異動作為時序結論。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE。WebFetch 被拒絕存取 www.reddit.com, 無法取得貼文、分數與留言傾向。
- StockTwits: DATA_UNAVAILABLE。api.stocktwits.com 無法解析 (DNS 失敗), 需於 session 網路設定放行後才能重試。
- X / 新聞: WebSearch 有結果但多為新聞與分析文章, 非散戶情緒抽樣。
- Serenity (@aleabitoreddit) 對 NBIS 的近期提及:
  - 2026-12-26 原創推文: 表示仍看好 Nebius, 並稱其 post-training 工作有使用 $NBIS 的例子 (偏多)。
  - 2026-12-26 轉推 (回覆提問): 詢問對 NVDA 相關新聞的影響是否改變其論點 (中性, 提問型)。
  - 2025-11-02 neocloud 分類表 (過舊, 僅列為背景, 不計入當前傾向)。
  - serenity.json 彙總: NBIS 提及 5 次, 最新情緒 bull, `new_picks` 含 NBIS。
- 散戶提及量: 無法量化 (DATA_UNAVAILABLE), 不做「高於/低於平常」判斷。
- Themes (來自 WebSearch 與 Serenity, 非散戶抽樣):
  - 資料中心交付延遲與執行風險 (年化營收目標: 原定 12 月 7-9 億美元區間, 改稱 2 月超過 70 億美元)。
  - 大型供應商 (NVIDIA) 轉向由雲端業者出租新系統, 對 neocloud 需求的影響。
  - AI 雲端同業的評價修復: 有來源指 12 月 NBIS 近一週上漲約 16%, 2026-12-21 收盤約 3.3x forward sales (對比 5 年均值 10.5x)。
  - 併購想像: Wedbush Dan Ives 提及可能成為 hyperscaler 收購標的 (傳聞性質)。

## Insider activity

6 個月窗口 (2026-06-28 至 2026-12-28) 的交易, 金額為 yf 原始 USD 換算為 M:

| 類型 | 筆數 | 金額 (USD M) | 人員 |
|---|---|---|---|
| 公開市場賣出 | 約 22 筆 | 約 188.7 | CEO Volozh、CTO Shtan、Officer Korolenko、COO Nave、Director Ryan、Director Boynton、Officer Boroditsky、CFO Alonso |
| 公開市場買入 | 4 筆 | 約 0.26 | Director Grimme (2026-10-19 至 10-28) |

- Net 6mo: 約 $0.26M 買入, 約 $188.7M 賣出, 淨賣出約 $188.4M。
- 金額核算說明: 賣出金額為 yf 列出之 Value 加總 (未含 Value 為空白之 Boroditsky 轉換列, 亦未含 Stock Award 0 價授予)。
- Notable:
  - COO Ophir Nave, 2026-10-05, 賣出 500,000 股, 價格 $231.12–243.50, 約 $117.8M (窗口內最大單筆)。
  - Director Charles E. Ryan, 2026-08-14, 賣出 50,000 股, 價格 $263.32–269.64, 約 $13.3M。
  - CEO Arkady Volozh, 2026-07-01 與 2026-10-01 各賣出一次 (約 $11.0M 與 $8.8M), 同日 CTO 與 Officer 亦有大量賣出, 疑似同一計畫性出售 (非由資料確認)。
  - Director Arne Grimme, 2026-10-19 至 10-28, 四筆小額公開買入, 合計約 $0.26M, 是窗口內唯一的買入。
  - 授予列 (Stock Award) 多為 2026-09-01 與 2026-11-18 的例行授予, 不計入買賣淨額。
- 價格趨勢 (由內部人交易價推算): 10 月初約 $234 → 11 月 11 日約 $148 → 11 月 13 日約 $110–118。當前股價 DATA_UNAVAILABLE (本次未取得 quote)。

## Ownership shifts

- insidersPercentHeld: 3.13%
- institutionsPercentHeld: 70.94%
- institutionsFloatPercentHeld: 73.23%
- institutionsCount: 1,507
- 趨勢: DATA_UNAVAILABLE (本次僅有當期快照, 無歷史機構持股比例可比較)。

## Net sentiment score

- 分析師: 偏多 (67% 買方評級), 但 -1m 至 0m 持有數上升, 有部分降評。
- 內部人: 偏空 (窗口淨賣出約 $188M; 唯一買入為 Director 小額買進)。大額賣出以 COO 單筆 $117.8M 為主, 需留意是否為計畫性出售。
- 散戶 (Reddit / StockTwits): DATA_UNAVAILABLE。
- KOL (Serenity): 偏多, 樣本 2 則 (1 原創、1 提問轉推), 樣本量小。
- 綜合: **中性 (mixed)**, 信心度 **低**。理由: 分析師與 KOL 偏多, 內部人淨賣出明顯, 散戶面向缺資料, 且股價自 10 月高點之後曾大幅回落, 評級與目標價亦有下修。

Divergence flag: **yes**。分析師買方傾向 (67%) 與內部人淨賣出方向相反; 散戶與分析師的比較 DATA_UNAVAILABLE, 無法判定。

## Sources

- [Nebius Soars 16% in a Week Despite Two Downgrades (TIKR)](https://www.tikr.com/blog/nebius-stock-rallies-despite-downgrades)
- [Nebius Soars 6% on Canaccord's $190 Target (TIKR)](https://www.tikr.com/blog/nebius-soars-6-on-canaccords-190-target-analyst-says-ai-demand-is-real-and-still-compounding)
- [Nebius Is Up 14% in 2026 After a Brutal Fall (TIKR)](https://www.tikr.com/blog/nebius-is-up-14-in-2026-after-a-brutal-fall-its-ceo-insists-its-a-hyperscaler-model-time-to-buy)
- [Dan Ives loves under radar (Yahoo Finance)](https://finance.yahoo.com/news/dan-ives-loves-under-radar-123002746.html)
- Serenity 推文: `serenity/serenity.json` (2026-12-26 原創與轉推; 2025-11-02 背景)

SENTIMENT REPORT COMPLETE
