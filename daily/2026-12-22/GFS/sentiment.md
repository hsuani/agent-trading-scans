# Sentiment — GFS as of 2026-12-22

資料狀態：Reddit 與 StockTwits 直接抓取被 egress proxy 擋下，零售社群部分以 WebSearch 摘要替代，且多為過期快照。yf 的 Yahoo 端點同樣被擋，analyst / insider / holders 數據來自 repo 快取（`pipeline/tools/yf` 回退路徑）。

## Analyst consensus

| 評等 | 0m（當前） | -3m | 變化 |
|---|---|---|---|
| Strong Buy | 3 | 4 | -1 |
| Buy | 10 | 10 | 0 |
| Hold | 9 | 8 | +1 |
| Sell | 0 | 0 | 0 |
| Strong Sell | 1 | 1 | 0 |
| 合計 | 23 | 23 | |

目前分布：13 buy / 9 hold / 1 strong sell（約 57% buy 側）。-3m 至今僅一檔 Strong Buy 轉 Hold，其餘未變，0m 與 -1m、-2m 快照完全相同。

近期評等與目標價動態（WebSearch，日期可信度標示於括號）：
- Susquehanna：2026-05-06 由 Neutral 升 Positive，目標價後續上調至 $125（原 $100，日期不明）。
- Cantor Fitzgerald：2026-05 初升 Overweight。
- Arete：2026-06-10 由 Neutral 升 Buy。
- Evercore ISI：2026-05-19 目標價 $58 升至 $85。
- UBS：2026-02（Q4 財報後）目標價 $45 升至 $50，維持 Neutral。
- TD Cowen、Baird：2026-02 目標價分別升至 $56、$60。
- Jefferies：2026-11-04 目標價 $60 降至 $50。
- Wedbush：由 Outperform 降至 Neutral，目標價 $42 降至 $40，理由為產業下行期「更拉長」（日期不明）。

目標價共識（各來源不一致，需以即時資料源核對）：
- Investing.com：平均 $80.24（21 家），高 $125、低 $60。
- Fintel：平均 $77.10。
- StreetInsider：平均 $68.06（近 12 個月）。

注意：Wedbush $40 目標價低於 Investing.com 所列「低 $60」，顯示來源之間的目標價樣本不一致。

價格脈絡：AAII 記錄 2026-12-14 股價 $36.47，12 月區間 $36.03–$42.09；TIKR 指出股價較 5 月高點下跌約 61%。

## Retail social

- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 的 JSON 端點被 proxy 擋下，WebSearch 也未回傳 GFS 相關討論串，無法判斷散戶語氣。
- StockTwits：直接端點 DATA_UNAVAILABLE。WebSearch 找到的快照皆為舊資料：
  - 2026-03（Q4 財報超預期後）：情緒 88/100，標示「extremely bullish」。
  - 2025-01（紐約封裝設施公告）：情緒 48/100，中性。
  - 不明日期：股價 $58.50，標示 bearish，52 週區間 $31.51–$92.55。
  - 以上快照不能代表 12 月當前情緒。
- X / 新聞：WebSearch 未取得可靠的 12 月社群貼文樣本。
- 聲量（qualitative）：AltIndex 估計 StockTwits 提及約 18 則/日，在同業中排名墊底，顯示整體零售聲量偏低，與 2025 至 2026 年初相比屬低檔。此數字為第三方估計，未核實。

Themes（從新聞與快照歸納，非直接來自零售貼文）：
- 財報與產能：Q4 財報超預期、紐約 1.8 million wafers 年產能擴張，屬多頭敘事。
- 產業週期：Wedbush 點出下行期拉長，是主要空頭論點。
- 股價走勢：5 月高點後大幅回落，「是否跌破 $34」成為技術面討論焦點（TIKR 標題）。

零售傾向：無法可靠判定。最後一個有明確日期的 StockTwits 快照為 2026-03 極度多頭，但該快照已過期約 9 個月。

## Insider activity

統計區間：2026-06-22 至 2026-12-22（6 個月）。金額單位 USD，以 M（百萬美元）標示。

Net 6mo：買入 $0.38M，賣出 $1.39M，淨額約 -$1.01M（淨賣出）。換算驗證：335 股 × $37.30 ≈ $12,496，與原始 Value 一致。

| 日期 | 內部人 | 職務 | 類型 | 股數 | 金額 (USD) |
|---|---|---|---|---|---|
| 2026-11-06 | LAZAR JACK R | Director | 買入 @ $38.00 | 10,000 | 0.38M |
| 2026-11-19 / 11-27 | AZAR SAMAK L | Officer | 賣出 @ ~$40.8 / $37.3 | 335 × 2 | 0.03M |
| 2026-08-18 | RAMAN PRADHEEPA | Officer | 賣出 @ $51.12 | 6,760 | 0.35M |
| 2026-07-22 | HOGAN MICHAEL JAMES | Officer | 賣出 @ $57.81 | 707 | 0.04M |
| 2026-07-20 | DORCHAK GLENDA MARY | Director | 賣出 @ $58.22 | 4,000 | 0.23M |
| 2026-07-09 | HOGAN MICHAEL JAMES | Officer | 賣出 @ $65.9–70.9 | 2,700 | 0.18M |
| 2026-06-24 | HOGAN MICHAEL JAMES | Officer | 賣出 @ $83.53 | 2,800 | 0.23M |
| 2026-06-10 至 06-25 間 | AZAR SAMAK L（多筆週期性，每次約 335 股） | Officer | 賣出 | 約 335 × 10 | 約 0.28M |

說明：
- 賣出總額約 $1.39M，其中 HOGAN、RAMAN、DORCHAK 三筆大額賣出合計約 $1.12M，集中於 6 月至 8 月股價高點附近（$50 至 $84）。
- AZAR SAMAK 以每次約 335 股的小額賣出為規律模式，多為例行性交易，不宜解讀為強烈看空訊號。
- 唯一大額買入為董事 JACK LAZAR 於 $38 附近買入 $0.38M，屬低檔加碼訊號。
- 2026-07-28 有多位董事取得股票獎勵（無現金金額），不計入淨額。
- CEO / CFO 在此區間的交易未出現於資料中，無法確認其動向。

## Ownership shifts

- 機構持股比例：97.2%（institutionsPercentHeld 0.97195），機構數 609。
- 內部人持股比例：0.12%。
- 集中度趨勢（季度機構持股變化）：DATA_UNAVAILABLE。yf 快取僅有當前快照，無歷史序列。

## Net sentiment score

- 分析師面：中性偏多（13 buy / 9 hold / 1 strong sell，目標價共識 $68–80，高於 12 月 $36 附近價位，但來源不一致）。近 3 個月有 2 次升評（Susquehanna、Cantor、Arete），也有 Wedbush 降評與 Jefferies 降目標價。
- 內部人面：偏空，但多數為例行或高點減碼。唯一大額買入來自董事且位於低檔。
- 零售面：DATA_UNAVAILABLE（Reddit 無資料，StockTwits 僅有過期快照，聲量低）。
- 綜合：中性（信心：低）。分析師評等偏多、內部人淨賣出為主、零售情緒無法判定，三方向不一致但缺乏當期零售資料，不足以形成明確結論。

Divergence flag：無法判定（no）。現有可判讀訊號中，分析師與內部人方向有分歧（分析師偏多，內部人淨賣出），但這不是零售與分析師的分歧。零售面缺少當期資料，因此無法確認零售是否與分析師反向。

資料缺口：
- Reddit：DATA_UNAVAILABLE
- StockTwits 當期：DATA_UNAVAILABLE
- 機構持股趨勢：DATA_UNAVAILABLE
- 目標價來源不一致，需以即時 feed 核對。

SENTIMENT REPORT COMPLETE
