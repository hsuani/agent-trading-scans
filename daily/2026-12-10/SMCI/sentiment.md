# Sentiment — SMCI as of 2026-12-10

資料來源：pipeline/tools/yf（cache: prices/yf/SMCI.json，refreshed 2026-12-09 06:14 UTC，quote 為 cache 收盤價 USD 22.34）；WebSearch（僅搜到舊聞，未採計）。Reddit / StockTwits 於本沙箱無法連線，DATA_UNAVAILABLE。

## Analyst consensus

18 家評級分布（yf rec_summary，0m）：**4 buy**（strong buy 2 + buy 2）/ **11 hold** / **3 sell**（sell 2 + strong sell 1）。
註：yf `numberOfAnalystOpinions` 為 15，與評級分布加總 18 不一致，以評級分布為準並記為數據不一致。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell |
|---|---|---|---|---|---|
| 0m（當前） | 2 | 2 | 11 | 2 | 1 |
| -1m | 2 | 2 | 11 | 2 | 1 |
| -2m | 2 | 3 | 11 | 2 | 1 |

- 近兩個月：Buy 類由 5 降為 4，其餘未變。具體是哪家降評與日期 DATA_UNAVAILABLE（yf recommendations 只回傳彙總，無逐筆 upgrade/downgrade）。
- 目標價（USD，yf info cache）：mean 43.6 / median 45.0 / high 65.0 / low 18.0。對照 cache 收盤 22.34，mean target 隱含約 +95% 上行空間。目標價是否在近期調整：DATA_UNAVAILABLE（僅有當前快照）。
- 網路搜尋到的 2026 年券商目標價（Citi、JPMorgan、Mizuho、Goldman 等）日期混雜，無法確認是否為最新，未納入計算。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（網路遮斷）。
- StockTwits：DATA_UNAVAILABLE（網路遮斷）。
- X / 新聞 WebSearch：搜尋 "SMCI stock opinion sentiment December 2026" 無 2026 年 12 月的散戶情緒資料，最新可辨日期約為 2026 年 2 月。這些舊聞的情緒讀數（例如 StockTwits 曾從 bearish 26/100 升到 extremely bullish 80/100）已超過一年，不得作為當前讀數。
- 量能：無法與常態比較，DATA_UNAVAILABLE。
- 主題：無當期資料可歸納。

## Insider activity

6 個月窗口（2026-06-10 至 2026-12-10）的可分類交易（yf insider 有 Text 註記價格與性質）：

| 日期 | 人員 | 職稱 | 性質 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-11-06 | ANGEL SCOTT | Director | 買進 @ 29.12 | 1,715 | 0.05 |
| 2026-09-04 | LIANG CHARLES（與 LIU LIANG CHIU-CHU SARA 同一筆，後者為 10% 持有人） | CEO | 賣出 @ 36.60–40.00 | 200,000 | 7.72 |

- 6 個月淨額：買進 USD 0.05M，賣出 USD 7.72M，淨賣出約 USD 7.67M。
- 性質重點：唯一大額可分類交易是 CEO 的賣出，為 6 個月內最主要的負面訊號。唯一買進為獨立董事的小額買進。
- 無法分類的列：窗口內另有約 30 筆未標註價格與金額的申報（主要為 CFO、Officer、Director，多為 1,000 至 7,000 股一筆，部分為 2026-11-17 的 CEO 與 10% 持有人同批申報），性質（如 RSU 歸屬、扣繳或其他）DATA_UNAVAILABLE，不計入金額。
- 窗口外參考：2026-05-26 CEO 與 10% 持有人有 340,000 股 stock gift（金額 0）；2026-02-27 有 derivative conversion。

## Ownership shifts

- insidersPercentHeld 12.6%；institutionsPercentHeld 67.8%；機構持有人數 1,257。
- 前 10 大機構合計持股約 34.0%。最近一季（至 2026-09-30）中 8 家增持、2 家減持（Invesco 約 -9.6%，Vanguard PM 約 -0.6%）。
- 增幅較大者：JPMorgan（約 +509%）、Shaw D.E.（約 +344%）、Two Sigma（約 +88%）。BlackRock 持股 7.89%（+9.1%）。
- 解讀：機構淨加碼，但增幅大者多為小部位與量化或避險類帳戶，對方向的代表性有限。

## Net sentiment score

- 分析師面：中性偏多的弱訊號。評級以 hold 為主（11/18，約 61%），buy 4 vs sell 3，淨差 +1（約 +0.06）；近兩個月 buy 減少 1 家。目標價中位數遠高於現價，是偏多的價格訊號，但評級本身不支持強烈看多。
- 內部人面：偏空。6 個月可分類淨賣出約 USD 7.67M，主要來自 CEO 單筆賣出。
- 機構面：偏多。前 10 大多數增持。
- 散戶面：無當期資料。

**Composite：neutral（信心：低）**

理由：分析師與內部人訊號方向相反，散戶資料缺失，無法形成可靠的綜合判斷。若只看可得的三面，結論為中性。

**Divergence flag：無法判定**。散戶資料缺失，無法比較散戶與分析師的傾向。若未來取得散戶資料，應檢查散戶多方與分析師中性/偏多（以目標價衡量）是否分歧。

## 資料缺口

- Reddit、StockTwits：網路遮斷，DATA_UNAVAILABLE。
- 逐筆分析師升降評與目標價變動日期：DATA_UNAVAILABLE。
- 窗口內無法分類的 insider 申報性質與金額：DATA_UNAVAILABLE。
- yf 評級人數 15 與評級分布 18 不一致，已於上文註記。

SENTIMENT REPORT COMPLETE
