# Sentiment — TSM as of 2026-12-14

資料截止：2026-12-14。晚於此日期的資料視為未知，未納入。資料缺口：Reddit 與 StockTwits 本次皆無法存取（見下方），散戶社群部分信心偏低。

## Analyst consensus
21 位分析師：6 strongBuy / 14 buy / 1 hold / 0 sell（買進評等占比約 95%，賣出為 0）。
近四個月 (0m 至 -3m) 評等分布完全相同，表示近期沒有可見的升級或降級紀錄。yf recommendations 回傳的歷史資料與 rec_summary 相同，無法從中判讀評等變化。
目標價：
- Benzinga 彙整共識目標價約 USD 520.56，同來源標示股價 USD 338.01（資料時間 2026-12-10）。
- 一家 24/7 Wall St. 分析師維持 Buy，目標價 USD 480.41（報導日期 2026-12-08）。
- BofA 與 Bernstein 於 12-10 重申 Buy，但來源未標示年份，目標價未能確認為 2026 年數字，暫不採信。
- 目標價的近期調整幅度無法從可取得資料確認。

## Retail social
- Reddit (r/wallstreetbets、r/stocks)：無法存取（WebFetch 被拒，Reddit 無法連線）。未取得討論串樣本、留言數或 tilt。
- StockTwits：無法存取（api.stocktwits.com 無法解析，需在 session 網路設定中允許該網域）。
- X / 新聞輿情（WebSearch，2026-12-08 至 12-10 的文章）：整體為「分歧但偏多」。
  - 偏空論點：股價近一個月下跌約 12%（報導於 12-08 提及）；市場對 NVIDIA 對中國晶片出貨的審查拖累 AI 晶片供應鏈情緒（來源註明屬指控未證實）；利率風險（報導提及 12 月 Fed 升息幾乎已完全計價、10 年期公債殖利率約 5%）。
  - 偏多論點：TIKR 文章指出股價約 15 倍遠期本益比，低於五年均值約 18 倍；部分分析認為下跌反映資金鏈恐慌，而非 TSMC 獲利受損。
- 聲量：無法量化與一般水準比較，僅能定性判斷為中等（新聞層面有持續討論，但無社群原始量化數據）。
- 主要主題：AI 需求與獲利能力是否能支撐估值；中國出貨審查；利率與資金鏈壓力；估值是否已便宜。

## Insider activity
6 個月窗口：2026-06-14 至 2026-12-14。
淨額 6mo：約 USD 0.81M 買入（USD 809,819），賣出 0 筆。

| 日期 | 申報人 | 職位 | 方向 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-11-17 | Ursula M. Burns | Director | 買入 | 1,375 | 0.50 |
| 2026-11-05 | Michael R. Splinter | Director | 買入 | 840 | 0.30 |
| 2026-07-28 | Bor-Zen Tien | Officer | 買入 | 15 | 0.006 |
| 2026-07-20 | Bor-Zen Tien | Officer | 買入 | 10 | 0.004 |

窗口外排除：Tien 2026-05-20 買入（USD 6,718）、Tien 2026-04-28 買入（USD 7,760）、Burns 2026-03-31 買入（USD 322,050）。
重點：近兩個月的最大金額買入來自獨立董事（非 CEO / CFO），金額遠大於 Officer 的小額買入。內部人持股比例僅約 0.02%，買入規模對持股意義有限，主要作為情緒訊號。
驗算：Burns 1,375 股 × USD 363.66 ≈ USD 500K，與回傳金額一致。

## Ownership shifts
- 機構持股比例：約 15.4%（institutionsPercentHeld 0.15445）。
- 機構數量：4,779 家。
- 內部人持股：約 0.02%。
- 無歷史快照，無法判讀機構集中度的趨勢方向。yahoo 端點在本次 session 被代理拒絕（query2 / guce / fc 皆 403），部分資料可能不完整。

## Net sentiment score
Composite: **偏多 (bullish)**，信心：**中低**。
- 分析師面：強偏多。21 位中 20 位為 buy 以上，無賣出評等，但近四個月無評等變動，動能不明。
- 內部人面：偏多。近兩個月有獨立董事的大額買入，6mo 淨買入約 USD 0.81M，無賣出。
- 散戶面：無法量化，新聞輿情分歧，偏空的短期價格面（近月跌約 12%）與偏多的估值論點並存。
- 信心下調理由：Reddit 與 StockTwits 皆缺資料；目標價來源時間不完整；yahoo 部分端點受限。

Divergence flag: **無法判定 (資料不足)**。
由於缺乏可靠的散戶社群 tilt 資料，無法確認散戶是否與分析師方向相反。若以新聞輿情作為代理，散戶/市場短期情緒偏空於價格，與分析師偏多方向存在一定分歧，但這不是社群原始資料的結論，需待補齊 Reddit / StockTwits 後再確認。

## 資料來源
- yf 工具：recommendations、rec_summary、insider、major_holders（yahoo cookie/crumb 取得失敗，部分資料可能不完整）
- WebSearch 彙整（2026-12-08 至 12-10 報導）：
  - https://247wallst.com/investing/2026/12/08/the-ai-boom-has-a-billion-dollar-backbone-taiwan-semiconductor/
  - https://www.tipranks.com/stocks/tsm?custom18=stockpage
  - https://www.webull.com/news/16031316807541760
  - https://www.tikr.com/blog/tsmc-dropped-12-in-a-month-chip-stocks-were-pricing-almost-no-forward-earnings-growth-per-morgan-stanleys-mike-wilson
  - https://www.benzinga.com/quote/TSM?nid=49603026
  - https://kr.benzinga.com/quote/TSM/sentiment
- 未取得：Reddit (r/wallstreetbets, r/stocks)、StockTwits

SENTIMENT REPORT COMPLETE
