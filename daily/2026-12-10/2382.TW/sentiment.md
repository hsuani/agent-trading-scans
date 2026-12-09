# Sentiment — 2382.TW（廣達 Quanta）as of 2026-12-10

注意事項：本報告數字取自 `prices/yf/2382.TW.json`（`_refreshed_at` 2026-12-09T06:11Z）與今日 WebSearch。Reddit、StockTwits、TWSE 在本沙箱被阻擋，未再重試。INSIDER 與機構持股趨勢在 cache 中為空或無時間序列。

## Analyst consensus

20 位分析師：6 strongBuy / 11 buy / 2 hold / 0 sell / 1 strongSell（cache `rec_summary` period 0m）。買方占比 85%（17/20）。recommendationMean 1.65，recommendationKey = buy。

| 指標 | 數值 | 來源 |
|---|---|---|
| 目標價平均 | 391.85 TWD | info.targetMeanPrice |
| 目標價中位數 | 392.5 TWD | info.targetMedianPrice |
| 目標價高／低 | 626 / 270 TWD | info（WebSearch 彙整為 524 / 250，差異見下） |
| 現價（cache 最後收盤） | 268.5 TWD（前收 266.5） | info.currentPrice |
| 距目標價平均 | 約 +46% | 391.85 / 268.5 − 1 |
| 52 週高／低 | 438.0 / 247.5 TWD | info |

近 3 個月 rating 分布變化（-3m → 0m）：strongBuy 5→6、buy 12→11、hold 1→2、strongSell 維持 1。整體仍偏買，但 hold 票微增，屬小幅轉弱訊號，非評等下修潮。

近期事件：
- 2026-11-11 季報 EPS 6.82，低於估值 7.15，差 -4.56%。這是近期唯一的明確負面 surprise，前一季（2026-08-13）為 +15.95% 大幅優於預期。
- 下次財報 2027-02-25，EPS 估值 6.5。
- WebSearch 找到 2026-10 一則外資報告：9 月營收月減 23%，預期 10–12 月恢復成長，目標價 299→300，評等「中立」。
- WebSearch 找到凱基 2026-08-13：2Q26 EPS 7.43、目標價 430→500、「增加持股」。
- 個別目標價（WebSearch，來源未標日期，僅供參考）：Goldman 299（2026/6/17）、CLSA 415、Nomura 524、JPMorgan 400。與 cache 的高低點不一致，以 cache 為準。

## Retail social

- Reddit：DATA_UNAVAILABLE（沙箱阻擋）。
- StockTwits：DATA_UNAVAILABLE（沙箱阻擋）。
- PTT／Dcard／股市爆料同學會：WebSearch 未找到 2026-12 的散戶討論串，無法判斷散戶語氣。
- 聲量（buzz volume）：DATA_UNAVAILABLE。無可比較的基準。
- 散戶傾向：無法判定（bullish / bearish / mixed 皆無依據）。
- cache `averageVolume10days` 約 1,146 萬股，僅為量能參考，不代表聲量。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。`yf insider` 在 live 與 cache 皆回空陣列，WebSearch 也未找到 2026 年董監持股申報的具體數字。
- 誰買賣（CEO/CFO/其他）：DATA_UNAVAILABLE。
- 可查證途徑：公開資訊觀測站 MOPS「董事、監察人持股變動」申報。

## Ownership shifts

- 內部人持股（insidersPercentHeld）29.7%；機構持股（institutionsPercentHeld）34.3%，占 float 48.8%；機構數 306 家（cache major_holders）。
- 機構持股時間序列：DATA_UNAVAILABLE（僅有單期快照，無法判定趨勢）。
- 流通股數變化（cache quarterly_bs `Ordinary Shares Number`）：2026-06-30 為 3,854,518,400 股，2026-09-30 為 4,099,518,400 股，增加 245,000,000 股（約 +6.4%）。原因未在工具輸出中說明（可能為增資或股權類發行），需以公司公告核實，不能推定為利多或利空。

## Net sentiment score

- 分析師面：**偏多**。17/20 買方、均值 1.65、目標價中位數距現價約 46%。扣分因素：近 3 個月 hold 微增，最新一季 EPS 小幅低於預期，外資 2026-10 報告評等為「中立」。
- 散戶面：**無資料**（Reddit／StockTwits／PTT 皆不可得）。
- 內部人面：**無資料**。
- 綜合：**偏多（信心低）**。僅依分析師單一來源，散戶與內部人兩個維度皆缺。
- 背離旗標：**無法判定（否）**。缺散戶資料，無法確認散戶傾向是否與分析師相反。

SENTIMENT REPORT COMPLETE
