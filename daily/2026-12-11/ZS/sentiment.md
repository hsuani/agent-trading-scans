# Sentiment — ZS as of 2026-12-11

注意事項：
- ZS 為 CRWD 全股票併購標的（1.135x 換股比例），以下以併購套利脈絡解讀分析師與散戶情緒。
- WebSearch 未能獨立確認此併購案細節（僅見一則未經證實的頁面），併購條件以任務說明為準，未獨立驗證。

## Analyst consensus

資料來源：`pipeline/tools/yf ZS rec_summary`（當前快照，單位：分析師家數）

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 | 買方占比 |
|---|---|---|---|---|---|---|---|
| 當期 (0m) | 3 | 16 | 23 | 0 | 1 | 43 | 44% |
| -1m | 4 | 17 | 22 | 0 | 0 | 43 | 49% |
| -2m | 7 | 29 | 11 | 0 | 0 | 47 | 77% |
| -3m | 7 | 29 | 10 | 0 | 0 | 46 | 78% |

當期 19 家買方（Strong Buy + Buy）、23 家 Hold、1 家 Strong Sell、0 家 Sell，共 43 家，買方占比 44%，持有占比 53%。

近期動向：-2m 至 -1m 買方由 36 家降至 21 家，Hold 由 11 家升至 22 家；-1m 至 0m 再降 2 家買方、新增 1 家 Strong Sell。整體看，近兩個月評級由偏多明顯轉為持有為主，屬於評級下修集中發生的跡象。併購消息的時點可能與此相關，但工具無法確認日期，此為推論。

- 個別升降評、目標價變動：DATA_UNAVAILABLE（`recommendations` 工具僅回傳彙總計數，不含逐筆事件與目標價）。

## Retail social

- Reddit：DATA_UNAVAILABLE（沙盒封鎖 reddit 網域，依規定未重試）。
- 第三方彙整（AltIndex，經 WebSearch 取得）：約 2 則/日提及；2026 年 10 月月提及 2 則，5 月高峰 11 則，當前討論量屬低檔。AltIndex 情緒分數 73/100，標示為中性。
- StockTwits：API 被封鎖（DATA_UNAVAILABLE）。僅能從 WebSearch 標題取得輪廓：
  - 「ZS Stock Tanks To 30-Month Lows: Analysts Slash Target Price, But Retail Wants To Add More」
  - 「ZS Stock Plunges Premarket On Weak Sales Forecast: Retail Rushes To Buy The Dip, Calls Selloff Excessive」
  - 以上標題未標註日期，無法確認是否為當期。Stocktwits 另一則摘要顯示 10 月初散戶情緒偏空。
- X / 新聞：CEO 公開反駁「SaaSpocalypse」AI 顛覆論述（標題級別，未確認日期）。
- 主要論述主題（依標題歸納）：
  1. 低點抄底：散戶認為下跌過度，「buy the dip」。
  2. AI 顛覆疑慮：市場對 SaaS 被 AI 取代的擔憂，CEO 出面回應。
  3. 成長放緩：FY2027 營收指引 39.1 億–39.4 億 USD，對應成長約 16.6%–17.5%，低於 FY2026 的 25%。此為 WebSearch 摘要數字，未由工具二次驗證。
  4. 併購套利：部分來源將 CRWD 併購列為股價主要驅動，屬未經證實的說法。
- 散戶傾向：混合偏中性。低點買盤與 AI 擔憂並存，整體討論量低，缺乏明確一致的多空方向。

## Insider activity

6 個月窗口：2026-06-11 至 2026-12-11。單位：USD M。

- 公開市場買進：0 筆、0.00 M USD。
- 公開市場賣出：約 25 筆、合計約 15.05 M USD。
- 另有 Option 行權（conversion）後賣出，已併入上述賣出金額；無獨立行權價值計入。
- 配股（Stock Award）與 0 元轉贈不計入金額。

淨額：-15.05 M USD（淨賣出）。

主要交易（USD M）：

| 日期 | 姓名 | 職稱 | 交易 | 股數 | 金額 |
|---|---|---|---|---|---|
| 2026-10-12 | Adam Geller | Officer | 行權後賣出，約 225.9 | 25,000 | 約 5.65 |
| 2026-09-17 | Adam Geller | Officer | 賣出，約 192.4 | 10,162 | 約 1.96 |
| 2026-09-21 | Robert Schlossman | Officer | 賣出，200.00 | 5,394 | 約 1.08 |
| 2026-09-16 | Kevin Rubin | CFO | 賣出，192.76 | 5,957 | 約 1.15 |
| 2026-09-16 | Jagtar Singh Chaudhry | CEO | 賣出，192.76 | 2,852 | 約 0.55 |
| 2026-06-16 | Jagtar Singh Chaudhry | CEO | 賣出，126.43 | 2,878 | 約 0.36 |
| 2026-06-16 | Kevin Rubin | CFO | 賣出，126.43 | 1,686 | 約 0.21 |
| 2026-11-25 | Kevin Rubin | CFO | 賣出，215.65–229.88 | 514 | 約 0.11 |

觀察：
- 賣方集中於 CEO、CFO 及多位 Officer，董事僅有少量賣出（Beer、Brown 等）。
- 2026-09-16 同日多名高管以同一價 192.76 成交，形態較像同一套計畫或同日行權後賣出。工具無法確認是否為 10b5-1 計畫，此為推論。
- 窗口內無任何公開市場買進，為明確的單向賣出。
- 內部人成交價區間（2026 年 6 月約 122–127，9 月約 192–200，11 月約 215–238）顯示窗口內股價大幅上行，賣出多在上行段發生。

## Ownership

- 內部人持股：34.5%（insidersPercentHeld）。
- 機構持股：54.75%；機構占流通股 83.6%；機構家數 1,283。
- 機構持股趨勢：DATA_UNAVAILABLE（工具僅提供當期快照，無歷史比較）。

## Net sentiment score

綜合判斷：偏空，信心中低。

理由：
- 分析師：買方占比由約 77% 降至 44%，Hold 成為主流，評級方向轉弱。
- 內部人：6 個月淨賣出約 15.05 M USD，無公開買進，屬強烈單向訊號。
- 散戶：討論量低，情緒混合，低點買盤與 AI 擔憂並存，未形成明確方向。
- 併購脈絡：ZS 股價與 CRWD 股價（1.135x 換股）掛鉤，ZS 自身的散戶情緒對估值影響有限，此項資料對方向判斷權重低。

Divergence flag：是（部分）。散戶「buy the dip」論述與內部人持續賣出方向相反；分析師整體仍偏 Hold 而非 Sell，與內部人的偏空訊號亦不完全一致。

資料缺口：Reddit、StockTwits 即時資料、分析師目標價逐筆變動、機構持股歷史趨勢均為 DATA_UNAVAILABLE。

SENTIMENT REPORT COMPLETE
