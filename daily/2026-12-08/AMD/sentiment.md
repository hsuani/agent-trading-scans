# Sentiment — AMD as of 2026-12-08

資料來源狀態: yf 工具 rec_summary / recommendations / insider / major_holders 皆回傳 (cache 模式，屬正常)。Reddit 與 StockTwits 直接抓取依沙盒規定未嘗試 (已知封鎖)，改以 WebSearch 取得公開的 StockTwits / AltIndex 二手描述，日期多不明確。

## Analyst consensus
目前 54 家: 5 strong buy / 42 buy / 7 hold / 0 sell (買方比例約 87%，無賣方評等)。
近四個期間趨勢 (yf recommendations 只給期數快照，無逐筆升降評等紀錄):

| 期間 | strongBuy | buy | hold | sell |
|---|---|---|---|---|
| 0m (現在) | 5 | 42 | 7 | 0 |
| -1m | 6 | 42 | 6 | 0 |
| -2m | 5 | 39 | 11 | 0 |
| -3m | 5 | 40 | 11 | 0 |

趨勢: hold 由 11 降至 7，偏多方向增強。

近期評等動作 (WebSearch, 可信度分級):
- Oppenheimer 由 Perform 升至 Outperform，2026-11-09 (日期來自搜尋摘要，中等可信)。
- KeyBanc 重申 Overweight，2026-11-04 (中等可信)。
- Citigroup 升至 Buy，目標價 $575 (由 $460 調升)，2026-06-12 (TheStreet，中等可信)。
- BofA (Vivek Arya) 維持 Buy，目標價 $500 (由 $450 調升)，日期不明。
- Daiwa 由 Buy 降至 Outperform，以估值為由，日期不明。
- 一則 Benzinga 條目列 UBS Buy、目標價 $700，搜尋摘要本身也標示與其他數字不一致，**未驗證，不採用**。
- 共識目標價均值約 $641.72、中位數 $643.62 (截至 2026-11-02，來源為二手摘要，未經 yf 驗證)。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE (沙盒封鎖 reddit)。
- StockTwits: 直接 API 未嘗試 (沙盒封鎖)。二手報導提到貼文情緒曾為 "extremely bullish"，訊息量 "extremely high"；財經 Benzinga 週報提到 11 月初隨 AI 股拋售情緒轉弱。日期不明確，僅供定性參考。
- X / 新聞: 搜尋結果多為 2025 年舊文，無法確認 2026-12 的即時情緒。
- AltIndex 綜合情緒分數 70/100 (標示 bullish)，10 月為 73；該頁未註明 70 分的計算日期。
- 聲量: 定性判斷為 "高"，無可靠的提及次數基準，不做量化。
- 反向聲音: Michael Burry 認為 AMD 屬 "too expensive as eternal alternative"，屬逆勢看空。
- 主要主題:
  1. AI 資料中心與 Helios 機櫃的成長敘事 (多頭主軸)。
  2. 估值偏高與 AI 基建資金、電力的疑慮 (空方論點)。
  3. $500 附近為心理與技術支撐，跌破會引發情緒轉弱。
  4. NVDA 連動: 同業股價波動常帶動 AMD 情緒。

Tilt: 偏多，但對拉回敏感，屬「回檔情緒轉弱、反彈快速回溫」型態。信心: 低至中 (社群資料多為二手且日期不明)。

## Insider activity
區間 2026-06-08 至 2026-12-08 (6 個月)，只計公開市場 "Sale" 交易:
- 公開市場買入: 0 筆、$0M。
- 公開市場賣出: 17 筆、約 $219.8M (USD)。
- 另有 "Conversion of Exercise" (選擇權行使，多伴隨當日賣出)、"Stock Gift" (無對價)、以及無金額的稅務/歸屬類申報，未計入淨額。

依人員 (賣出金額，USD):
- CEO Lisa Su: 約 $148.4M，4 筆 (2026-06-10 125,000 股 約 $57.6M；2026-09-10 95,000 股 約 $48.1M；2026-11-16 70,000 股 約 $35.5M；2026-08-18 15,000 股 約 $7.2M)。
- Forrest Norrod (Officer): 約 $31.0M，含 2026-10-15 1 萬股 約 $9.3M。
- Mark Papermaster (CTO): 約 $23.9M。
- Paul Grasby (Officer): 約 $7.7M。
- Jean Hu (CFO): 約 $7.1M (2026-08-25，15,000 股)。
- Ava Hahn (General Counsel): 約 $1.6M。
- Director Nora Denzel: 2026-06-02 約 $5.5M。

Notable: CEO 與主要高管持續性賣出，且有多筆「行使選擇權後當日賣出」模式 (Norrod、Papermaster)。無法確認是否為 10b5-1 計畫，故不推定其動機。

## Ownership shifts
- 機構持股: 75.3% (流通股 75.7%)，機構家數 5,253。
- 內部人持股: 0.45%。
- 趨勢: 工具僅提供單一時點快照，無歷史序列，**趨勢 DATA_UNAVAILABLE**。

## Net sentiment score
Composite: **中性偏多 (mildly bullish)**，信心 **中**。
- 分析師面: 強烈偏多 (買方 87%，零賣方，hold 數逐期下降)，信心高。
- 散戶面: 偏多但社群資料為二手且日期不明，信心低至中。
- 內部人面: 偏空 (6 個月零買入、約 $220M 公開市場賣出，以 CEO 為主)，但高管大額賣出在大型科技股中相當常見，權重應低於評等變化。

Divergence flag:
- 散戶 vs 分析師: 否 (兩者同向偏多)。
- 內部人 vs 分析師: **是** (分析師偏多、內部人持續賣出，此背離值得在後續辯論中檢視)。
- 逆勢聲音: Burry 看空，屬少數派，不改變整體評分。

資料缺口: Reddit/StockTwits 直接數據、逐筆評等變動歷史、持股趨勢、2026-12 當月的分析師動作均為 DATA_UNAVAILABLE。本報告未使用任何舊日期 daily/ 報告的數字。

SENTIMENT REPORT COMPLETE
