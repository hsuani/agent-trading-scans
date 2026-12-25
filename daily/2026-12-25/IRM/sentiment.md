# Sentiment — IRM as of 2026-12-25

## Analyst consensus
快取 rec_summary (當期 0m)：4 Strong Buy / 8 Buy / 1 Hold / 1 Sell / 0 Strong Sell，共 14 家；Buy 以上佔 86%。
近 4 個月分布穩定 (-1m 至 -3m 皆為 4 SB / 7 B / 0 H / 1 S)，本期只多 1 家 Buy、多 1 家 Hold。

| 欄位 | 數值 | 來源 |
|---|---|---|
| 評等分布 (0m) | 4 SB / 8 B / 1 H / 1 S | yf rec_summary (快取) |
| 近期評等變動 | Wall Street Zen 降至 Hold (2026-07-25，MarketBeat)；Barclays 目標價 $144 → $145，維持 Overweight (2026-12-15，WebSearch) | WebSearch，單一來源，未交叉驗證 |
| 目標價 (平均) | 約 $125.6 (TipRanks, 9 家)；$126 (Benzinga)；$137.8 (Seeking Alpha)；$132.5 (Benzinga 另一快照, 11 家) | WebSearch，來源間差距約 $12 |
| 歷史評等變動明細 | DATA_UNAVAILABLE（yf recommendations 快取未含升降評明細） | — |

Recent moves：近期共識偏多，Barclays 小幅上調目標價。Wall Street Zen 2026-07 降評為 Hold，屬量化評級而非主要券商。來源數字不一致（Benzinga 顯示 10 Buy / 1 Hold / 共 11 家，與快取 14 家口徑不同），以快取為準。

## Retail social
- Reddit：WebFetch 被擋 (www.reddit.com 不可達)；WebSearch 未找到 r/wallstreetbets 或 r/stocks 的 2026-12 討論串。DATA_UNAVAILABLE。
- StockTwits：api.stocktwits.com DNS 解析失敗，軟失敗，未取得。DATA_UNAVAILABLE。
- X / 新聞：WebSearch 未取得 X 社群情緒資料。金融媒體 (Benzinga, Seeking Alpha, Barchart) 整體偏多，但這些是分析師與機構導向內容，不代表散戶情緒。
- 聲量：無法量化與常態比較 (DATA_UNAVAILABLE)。
- Themes（僅依 WebSearch 媒體內容歸納，非散戶原文）：
  - 多方論點：資料中心 (data center) 成長、records management 穩定現金流、ALM 業務、Q2 2026 營收年增 18.5% 超出預期。
  - 空方論點：Gotham City Research 空方報告，主張估值過高、合理價 $22–$40（日期不明，文中稱報告內容無新資訊）；估值偏高 (forward P/FFO 約 26.9x)；Cramer 偏空評論。
  - 空單比例：Seeking Alpha 約 2.25%，Benzinga 約 3.2%，屬溫和水準。

## Insider activity
快取 insider 交易紀錄，區間 2026-06-25 至 2026-12-25。

| 項目 | 數值 | 單位 |
|---|---|---|
| 6 個月公開市場買入 | $0 (0 筆) | USD M |
| 6 個月公開市場賣出 | $33.2M (15 筆) | USD M |
| 6 個月選擇權行使 (Conversion) | 7 筆，約 $37.00/股行使價 | 筆數 |
| 6 個月贈與 | 1 筆 (董事 Rakowich，2026-11-12) | 筆數 |

Notable：
- William L. Meaney，CEO，賣出約 $26.2M (約 9 筆，每筆約 38,474 股，2026-09 至 2026-12-01 規律出現)。同時每月行使約 38,474 股選擇權 (行使價 $37.00)。賣出規律、股數固定，疑似事先排定計畫，但快取資料未標示 10b5-1，此為推測。
- Greg W. McIntosh，Officer，賣出約 $3.75M (每次 5,000 股)。
- Mark Kidd，Officer，賣出約 $3.25M (2026-12-01，10,000 股，約 $106.21)。
- 交叉檢核：Meaney 2026-12-01 賣出 38,474 股 × 約 $106 ≈ $4.08M，與快取 Value 欄位 $4.08M 相符。
- 無高階主管或董事公開市場買入紀錄。

## Ownership shifts
- 機構持股：88.1%；機構家數 1,599。
- 內部人持股：0.87%。
- 趨勢：快取僅為單一快照，無歷史序列，趨勢判定 DATA_UNAVAILABLE。
- WebSearch 提及 Baron Real Estate Fund 於 2026 年有加碼買入 (Simply Wall St)，屬單一來源。

## Net sentiment score
Composite：**中性偏多 (信心：低-中)**
- 分析師面：偏多 (86% Buy 以上，近期目標價小幅上調)。
- 內部人面：偏空 (6 個月 $33.2M 賣出、零買入，且集中於 CEO)。內部人賣出與估值偏高的空方論點方向一致，但 CEO 的固定股數賣出有可能只是計畫性執行，未必代表看法轉變。
- 散戶面：資料不可得 (Reddit、StockTwits、X 皆未取得)，此項不納入加權。
- 整體以分析師為主要依據，內部人賣出作為降低信心的因子。

Divergence flag：**部分分歧 (分析師偏多 vs 內部人淨賣)**。
散戶與分析師的對比無法判定 (散戶資料缺失)，因此無法確認是否為「散戶與分析師反向」的典型分歧訊號。

資料缺口：Reddit、StockTwits、X 情緒、歷史評等變動明細、機構持股趨勢。來源衝突：分析師家數與目標價在各來源間不一致。

SENTIMENT REPORT COMPLETE
