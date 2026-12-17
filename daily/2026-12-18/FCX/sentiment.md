# Sentiment — FCX as of 2026-12-18

資料說明: Reddit 與 StockTwits 經 proxy 封鎖 (Reddit 回傳 blocked，依指示未重試，StockTwits 未查詢)，散戶社群面標為 DATA_UNAVAILABLE。yf 工具的 Yahoo 端點 (guce / query2 / fc.yahoo.com) 同樣被 proxy 403，本次資料來自 cache fallback，快取時間戳不明。2026-12-18 之後的資料視為未知。

## Analyst consensus

rec_summary 目前 (0m) 共 23 位分析師: 7 strongBuy / 11 buy / 4 hold / 1 sell / 0 strongSell，即 18 買進 (含強力買進) / 4 持有 / 1 賣出。

| 期間 | strongBuy | buy | hold | sell | strongSell | 合計 |
|---|---|---|---|---|---|---|
| 0m (目前) | 7 | 11 | 4 | 1 | 0 | 23 |
| -1m | 6 | 12 | 4 | 0 | 1 | 23 |
| -2m | 6 | 12 | 4 | 1 | 0 | 23 |
| -3m | 6 | 12 | 4 | 1 | 0 | 23 |

Recent moves: yf 的 recommendations 只提供彙總計數，沒有個別機構的升降評等明細。從 -1m 到 0m，strongSell 1 家轉為 sell，buy 轉為 strongBuy 的家數 1 家，屬於小幅正向調整，但 sell 也增加 1 家，方向不明確。

網路來源 (日期不一，非 12-18 當日快照，僅供參考):
- Investing.com 顯示 19 buy / 3 hold / 1 sell，平均 12 個月目標價約 $70.93；最近一筆可見動作為 Barclays 維持 Hold、目標 $70 (2026-08-07)。
- Freedom Capital 於 2026 年 2 月升評至 Buy，目標價由 $47 上調至 $76。
- MarketBeat 共識目標價約 $57.60，低於部分來源。
- TipRanks 顯示 Moderate Buy，平均目標價約 $47，看起來已過時。
- 各來源目標價差距大，無法合併為單一數字，需以 12-18 當日的實際報價源再核對。

## Retail social

- Reddit: DATA_UNAVAILABLE (proxy 封鎖，未重試)。
- StockTwits: DATA_UNAVAILABLE (依指示未查詢)。
- X / 新聞散戶聊天: WebSearch 未找到散戶討論串，結果幾乎全為專業分析與財經媒體文章，無法評估散戶 tilt 與提及量。Buzz volume 無法與常態比較。
- Themes (由新聞與分析文章歸納，非散戶原文):
  - 多方: 長期銅需求與供給受限、金價曝險 (Grasberg 含金量高)、Goldman 對銅價長期看法偏多。
  - 空方 / 保留: 估值與近期漲幅已反映、Grasberg 事故後 2026 年銅產量指引下調 (減 50 百萬磅至 34 億磅)、單位淨現金成本由 $1.40 升至 $2.22/磅。
  - 技術面: 股價曾測試 50 日均線，跌破可能轉弱 (單一來源觀點)。

## Insider activity

視窗: 2026-06-18 至 2026-12-18 (最後一筆交易日期 2026-11-27，為贈與，無公開市場買進)。

| 日期 | 內部人 | 職稱 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-07-30 | HIGGINS STEPHEN T | Officer | 賣出 | 7,550 | 0.48 |
| 2026-08-05 | HIGGINS STEPHEN T | Officer | 賣出 | 14,277 | 0.99 |
| 2026-08-05 | MIKES ELLIE L. | Officer | 賣出 | 4,773 | 0.33 |
| 2026-08-25 | CURRAULT DOUGLAS NICHOLAS II | General Counsel | 賣出 (選擇權行使後) | 80,000 | 6.28 |
| 2026-08-27 | KENNARD LYDIA H | Director | 賣出 | 3,798 | 0.30 |

Net 6mo: 公開市場買進 $0.0M，賣出合計 $8.4M (約 $8.39M)，淨賣出 $8.4M。
- 合計驗算: 0.48 + 0.99 + 0.33 + 6.28 + 0.30 = 8.38 (與原始加總 8,386,947 美元一致)。
- CURRAULT 8/25 的 80,000 股同日有選擇權行使 (行使價 $12.04–$28.14，金額約 $1.20M)，此賣出與行使相關，並非純粹看空。
- 董事 / 高階主管的定期股票獎勵 (如 STEPHENS、GRANT 每季獲配約 $20–34K，QUIRK 等 CEO 年度授予) 屬薪酬性質，未計入買賣。
- CEO (QUIRK KATHLEEN L.) 與 CFO (ROBERTSON MAREE E) 在 6 個月視窗內無公開市場交易紀錄。CFO 的最近一筆賣出在 2026-02-13 (視窗外，$2.99M)。
- ADKERSON RICHARD C (董事長) 本視窗內僅有 2026-11-27 的贈與 (2,253 股，$0)，無賣出。

## Ownership shifts

- insidersPercentHeld: 0.72%
- institutionsPercentHeld: 89.1% (float 佔比 89.8%)
- institutionsCount: 2,657
- 趨勢: 僅有單一時點快照，無法判斷機構持股變化方向 (DATA_UNAVAILABLE)。

## Net sentiment score

Composite: 偏多 (leaning bullish)，信心度低至中。
- 分析師面: 偏多 (18 買 / 4 持 / 1 賣，目前看不出明顯轉向)。
- 內部人面: 偏空 (6 個月淨賣出 $8.4M，主要為高階主管 / 總顧問在 $63–79 區間的賣出，部分與選擇權行使有關)。
- 散戶面: DATA_UNAVAILABLE，未納入計分。
- 信心度下調原因: 散戶資料缺失、yf 快取時間不明、分析師目標價來源差距大。

Divergence flag: 無法判定 (DATA_UNAVAILABLE)。散戶 tilt 缺失，無法比較與分析師 tilt 是否相反。若之後補得散戶資料，可再比對。

SENTIMENT REPORT COMPLETE
