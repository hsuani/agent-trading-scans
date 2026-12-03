# Sentiment — ABBNY (ABB Ltd ADR) as of 2026-12-04

資料時效註記：yf 數據來自 `prices/yf/ABBNY.json` cache（`_refreshed_at` 2026-12-03 06:58 UTC）。live 呼叫（Yahoo cookie/crumb）失敗，改用 cache，屬正常情況。cache 內 `_misses` 為空。報告以 as-of 2026-12-04 標示，實際資料為 2026-12-03 前後快照。2026-12-04 之後的資訊一律視為未知。

## Analyst consensus

ADR 覆蓋（yf rec_summary，當期 0m）：0 strong buy / 0 buy / 5 hold / 0 sell / 1 strong sell，共 6 家。`recommendations` 指令回傳的同樣是彙總計數序列，沒有逐筆機構評等明細。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m（當期） | 0 | 0 | 5 | 0 | 1 | 6 |
| -1m | 0 | 0 | 5 | 0 | 1 | 6 |
| -2m | 0 | 0 | 5 | 0 | 1 | 6 |
| -3m | 0 | 0 | 3 | 0 | 2 | 5 |

- 近期變化：相較 -3m，覆蓋家數由 5 增至 6；Strong Sell 由 2 減至 1，Hold 由 3 增至 5。0m 與 -1m 之間無變化。
- 評級結構：無 Buy 或 Strong Buy，屬 Hold 為主、少數 Strong Sell 的偏中性結構。
- 個別機構升降評等（名稱與日期）：DATA_UNAVAILABLE（yf 僅有彙總計數）。
- 目標價變動：yf 無時序資料。網路來源（WebSearch）以下列片段拼湊，日期與口徑不一，僅供參考：
  - Investing.com ADR 頁：5 家分析師，0 buy / 3 hold / 2 sell，平均 12 個月目標價約 93.3 USD。
  - Zacks ABBNY 頁：4 個目標價，平均約 71.5 USD，低於近期 ADR 股價區間。
  - TipRanks：平均目標價 52.58 USD，與其他來源差距過大，疑為過時數據。
  - StockAnalysis ADR 頁：Hold，平均目標價 85.25 USD，目標價最後更新為 2026-02-10。
- 瑞士本地 ABBN 覆蓋（CHF，非 ADR，口徑不同，不應與 ADR 直接混用）：
  - Kepler Cheuvreux 於 2026-04 下調至 Hold，目標價 CHF 80（[placera 報導](https://www.placera.se/telegram/kepler-cheuvreux-downgrades-abb-to-hold-lifts-pt-20260427)）。
  - Deutsche Bank 於 2026-04 為 Hold，目標價 CHF 68。
  - Barclays 2026-07 首次覆蓋，Hold，目標價 CHF 76。
  - RBC 2026-07-21 維持 Hold，目標價 CHF 83。
- 來源差異註記：yf 顯示 1 家 Strong Sell，Investing.com 顯示 2 家 Sell，計數口徑不一致。本次 WebSearch 找不到 2026-12 當月的 ADR 評等變動公告。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE。WebFetch 回報 "unable to fetch from www.reddit.com"，兩個 subreddit 的 search.json 皆未取得。
- StockTwits：DATA_UNAVAILABLE。`api.stocktwits.com` 解析失敗（ENOTFOUND），該域名不在本沙箱允許網路內。依指示不再重試，須由使用者於 session 網路設定中允許後才可補抓。
- X / 新聞聊天（WebSearch）：未找到 ABBNY 針對性的散戶貼文串。搜尋結果多為聚合頁與分析師摘要。
  - mboum.com 的 Reddit 情緒頁內容為舊貼文（約 2023 至數月前），不具時效性。
  - Seeking Alpha ABBNY 留言頁僅見極少留言，樣本不足。
  - Investing.com 的 ABB 多空投票僅顯示投票結構，未見票數。
- 討論量（相對典型）：無法量化。依搜尋結果，定性判斷為低。
- 散戶傾向：DATA_UNAVAILABLE。唯一可見的聚合情緒訊號為 TipRanks 頁面的 "Investor Sentiment: Positive"（無日期、未說明樣本數），僅作參考，不列為散戶直接樣本。
- 主要主題（來自新聞與社群敘事，非散戶貼文直接抽樣）：
  1. 電氣化與自動化的長期成長敘事（Simply Wall St 社群敘事，無日期）。
  2. 估值分歧：某社群敘事給出約 CHF 78.4 公允價值，認為股價低於該值約 10.7%（日期不明，單一觀點）。
  3. 分析師分歧：部分券商調升目標價，部分維持 Hold 或調降，整體偏謹慎。
- 可引用散戶原話：無（樣本不足，不做引述）。

## Insider activity

Net 6mo（2026-06-04 至 2026-12-04）：DATA_UNAVAILABLE，無法確認淨買賣金額。

- yf insider（live 與 cache 皆為空陣列 `[]`）：無資料，不能視為「無交易」。
- 網路來源（未能核對原始 Form 4 或瑞士 SIX 申報，均未驗證）：
  - 2026-05-04 董事集中買進，由董事長 Peter Voser 領銜，另有其他董事參與。
  - Voser 於 2026-02 出售 30,000 股。
  - 同批來源的交易單價互相矛盾（例如同一董事條目出現 466.22 與 78.42 CHF 等差距極大的數字），數據品質存疑。
- 窗口判定：2026-05-04 買進與 2026-02 賣出皆早於本次 6 個月窗口（2026-06-04 起），不納入淨買賣計算。
- 高階主管（CEO / CFO）交易：未見可驗證紀錄。
- Notable（未驗證）：Peter Voser（董事長）— 2026-05 買進；2026-02 賣出 30,000 股。

## Ownership shifts

- 機構持股家數：83（yf major_holders，institutionsCount）。
- `institutionsPercentHeld` 回報 0.00151、`insidersPercentHeld` 回報 0.0。ABB 為大型股，機構持股比例不可能僅約 0.15%，判定為資料單位或欄位異常，DATA_UNAVAILABLE，不採用。
- 機構持股變動與集中度趨勢：本次未取得 `inst_holders` 明細，無法判定集中或分散趨勢。前一期報告（2026-11-27）所列的 13F 樣本僅為局部名單，未在本次重新驗證。

## Net sentiment score

- Composite：neutral（信心：低）
  - 分析師面（偏中性）：ADR 覆蓋 0 buy、5 hold、1 strong sell；近 3 個月 Strong Sell 減少、Hold 增加，結構略有改善但無升評跡象。瑞士本地覆蓋偏中性（Hold 為主），目標價區間分歧大。
  - 內部人面（無法判定）：yf 無資料；網路來源的 2026-05 董事買進為正向訊號，但已超出 6 個月窗口，且數據不可驗證。
  - 散戶面（無法判定）：Reddit 與 StockTwits 皆不可達，X / 新聞樣本不足，僅 TipRanks 聚合頁顯示 Positive，樣本與日期不明。
  - 所有主要來源缺口較多，綜合判斷信心低。
- Divergence flag：無法判定。散戶傾向資料缺失，無法與分析師傾向比較。分析師面為中性偏謹慎，與任何散戶方向性判定都無法確認是否背離。

## 資料缺口與後續建議

- Reddit：DATA_UNAVAILABLE（沙箱封鎖 reddit.com）。
- StockTwits：DATA_UNAVAILABLE（api.stocktwits.com 不在允許網路內）。
- yf insider：空陣列，需以 SIX 或 SEC 申報人工核對。
- yf major_holders：機構持股比例欄位數值異常，需以 13F 原始資料補正。
- yf recommendations：僅有彙總計數，無逐筆評等變動。

## 參考來源

- [Investing.com ABB Ltd ADR 共識頁](https://www.investing.com/equities/abb-ltd-adr-consensus-estimates)
- [Zacks ABBNY 目標價頁](https://www.zacks.com/stock/research/ABBNY/price-target-stock-forecast)
- [StockAnalysis ABBNY 預測頁](https://stockanalysis.com/quote/otc/ABBNY/forecast/)
- [placera: Kepler Cheuvreux 下調 ABB 至 Hold](https://www.placera.se/telegram/kepler-cheuvreux-downgrades-abb-to-hold-lifts-pt-20260427)
- [TipRanks ABBNY 投資者頁](https://www.tipranks.com/stocks/abbny/stock-investors)

SENTIMENT REPORT COMPLETE
