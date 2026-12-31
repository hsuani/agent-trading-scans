# Sentiment — FCX as of 2027-01-01

## Analyst consensus
目前 rec_summary 快照（yf，period 0m）：18 buy（strongBuy 7 + buy 11）/ 4 hold / 1 sell（strongSell 1），共 23 家。

近四個月快照（-1m、-2m、-3m）的 buy 合計皆為 18、hold 皆為 4，sell 由 -2m 起為 1，整體結構幾乎沒變。注意：`recommendations` 工具回傳的內容與 `rec_summary` 完全相同，沒有逐家評等變動明細，因此無法從 yf 直接確認個別升降級。

近期變動（來源為 WebSearch 彙整之次級報導，未經 yf 驗證）：
- Wells Fargo：2026-12-14 由 overweight 下調至 equal weight，目標價由 $79 降至 $50。
- Jefferies：2026-12-11 維持 buy，目標價由 $90 降至 $75。
- Wall Street Zen：由 buy 降至 hold（此機構非傳統賣方券商，對分析師計數影響有限）。

目標價分歧：MarketBeat 彙整之共識目標價約 $74.07（2026-12-21 報導）；Simply Wall St（12-24 敘述）指出平均目標價下修至 $47.70（前值 $51.91）。兩者差距大，來源口徑不一，不宜直接比較。

評等歷史與 yf 快照的落差：Wells Fargo 下調至 equal weight 理應使 hold 增加，但 yf 快照 hold 仍為 4，推測快照尚未反映近期變動，此點需在下一輪以 yf 或其他資料庫確認。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 端點遭封鎖，依指示未重試）。
- StockTwits：DATA_UNAVAILABLE（端點遭封鎖，未重試）。
- X：WebSearch 未找到 2026-12 月 X 上關於 FCX 的貼文，無法判定 X 端情緒。
- 聲量（buzz volume）相對常態：DATA_UNAVAILABLE，無量化依據。
- 散見之第三方情緒指標（TipRanks 顯示 "very positive"，約 794,000 個投資組合樣本；日期不明）僅作背景參考，不能視為 2027-01-01 當下的散戶傾向。
- 其他背景：WebSearch 結果中有一篇 Zacks 報導指 FCX forward P/E 約 14.19X，低於產業平均約 11%，但文章日期無法確認。

Retail tilt：無可靠當期資料，判定為 unknown（不可用）。

Themes（僅依次級新聞與分析師報導歸納，非散戶原文）：
- 銅價與金價走勢：報導指 12-14 銅價因美元走強與交易所庫存上升，跌至兩週低點。
- 分析師目標價下修與評等分歧：多家機構在 12 月降低目標價，但總體評等仍偏買入。
- 財報續航：報導指公司過去四季皆達到或超過共識 EPS（來源為 Barchart，日期不明）。

Sample quotes：無可引用之當期散戶原文（Reddit/StockTwits 不可用）。

## Insider activity
統計窗口：2026-07-01 至 2026-12-31（6 個月）。單位：USD M。

| 日期 | 內部人 | 職稱 | 類型 | 股數 | 金額 (USD M) | 單價 (USD) |
|---|---|---|---|---|---|---|
| 2026-07-30 | HIGGINS STEPHEN T | Officer | 賣出 | 7,550 | 0.48 | 63.00 |
| 2026-08-05 | HIGGINS STEPHEN T | Officer | 賣出 | 14,277 | 0.99 | 69.50 |
| 2026-08-05 | MIKES ELLIE L. | Officer | 賣出 | 4,773 | 0.33 | 70.00 |
| 2026-08-25 | CURRAULT DOUGLAS NICHOLAS II | General Counsel | 選擇權行使後賣出 | 80,000 | 6.28 | 78.56 |
| 2026-08-27 | KENNARD LYDIA H | Director | 賣出 | 3,798 | 0.30 | 79.11 |
| 2026-11-27 | ADKERSON RICHARD C | Chairman | 贈與（無對價） | 2,253 | 0 | — |

- 6 個月內公開市場買入：0 筆。
- 6 個月內公開市場賣出合計：約 8.39 USD M（5 筆）。
- 董事與獨立董事之股票獎勵（2026-07-01、2026-10-01）合計約 0.11 USD M，屬於薪酬性質，不計入買賣淨額。
- CEO（Quirk）與 CFO（Robertson）在本窗口內無列示之交易。CFO Robertson 的大額賣出（約 2.99 USD M）發生於 2026-02-13，已超出窗口，僅作背景。
- 窗口外另有 Chairman Adkerson 於 2026-02-11 的大額賣出（約 25.46 USD M），亦僅作背景。

Notable：Currault（General Counsel）以選擇權行使後隨即賣出 80,000 股，為窗口內金額最大之交易，屬於與獎酬相關的變現，而非獨立判斷的加碼或減碼。

## Ownership shifts
- 內部人持股：0.72%。
- 機構持股：89.2%；機構家數：2,661。
- 趨勢（季度間變化）：DATA_UNAVAILABLE，yf 僅回傳當期快照，無歷史序列。

## Net sentiment score
Composite：neutral（信心：低）。

理由：
- 分析師端偏多但降溫：18/4/1 結構穩定，近期出現目標價下修與部分評等下調，整體仍偏 buy。
- 內部人端偏空：6 個月內無公開市場買入，賣出合計約 8.39 USD M，但多為選擇權行使或既定計畫性質，訊號強度有限。
- 散戶端無可靠當期資料，無法納入評分。
- 資料缺口：Reddit、StockTwits 皆不可用；yf 快照與近期評等變動不一致；目標價來源分歧極大。

Divergence flag：無法判定（散戶端資料不足）。若以分析師與內部人相對一致的偏空至中性訊號觀察，兩者方向大致相同，皆不支持強烈看多；但此判斷需待散戶資料補齊後再確認。

SENTIMENT REPORT COMPLETE
