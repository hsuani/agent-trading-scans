# Sentiment — AMZN as of 2026-12-21

> 資料時效註記：本機日期為 2026-12-20，工具端最新一筆內部人交易為 2026-12-01，WebSearch 未找到 2026-12 月的散戶討論或分析師異動。以下散戶部分多為 2026 年中以前的第三方彙整，屬低時效參考。

## Analyst consensus

rec_summary（USD 不適用，單位為家數）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 14 | 46 | 3 | 0 | 0 | 63 |
| -1m | 14 | 45 | 3 | 0 | 0 | 62 |
| -2m | 16 | 43 | 2 | 0 | 0 | 61 |
| -3m | 16 | 44 | 2 | 0 | 0 | 62 |

結論：60 家買進評級（含 Strong Buy）/ 3 家持有 / 0 家賣出，即 **60 buy / 3 hold / 0 sell**。近四個月結構穩定，Strong Buy 由 16 降至 14，Buy 增加 2 家，無賣出評級。

Recent moves：`yf recommendations` 回傳內容與 rec_summary 相同，沒有逐筆升降評等紀錄，因此無法確認近期個別券商的升降級與目標價調整。WebSearch 的次要來源（247wallst，2026-11-06）提到共識目標價約 USD 326.74，未經工具端驗證，僅供參考。以 insider 交易價格（2026-11 約 USD 252–262）推算，目標價隱含上行空間約 25%–30%，這只是數字換算，不是建議。

## Retail social

- Reddit：r/wallstreetbets 與 r/stocks 搜尋的 WebFetch 被封鎖（無法連線），本次無直接樣本。
- StockTwits / X：api.stocktwits.com 無法解析（DNS 被 session 網路設定擋下），本次無直接訊息樣本。
- WebSearch 替代來源（第三方情緒分數，數字不同平台間不可直接比較）：
  - 2025 年底：提及量仍偏多，情緒分數約 62–75（100 分制）。
  - 2026 年 1 月：WSB 年度投票中 AMZN 排名第一，但同月裁員消息後 Reddit/X 情緒轉負（約 -0.15）。
  - 2026 年 2 月：財報後 Reddit 情緒分數一度觸底 23（2/5），2/18 回升至 72。
  - 2026 年中：StockTwits 情緒以 bearish / neutral 為主，有報導指出上半年股價可能出現年度跌幅。
- 散戶聲量：無法取得本期提及數，定性判斷為中等，且缺乏 2026 年 12 月的資料。
- Retail tilt：2026 年中以前偏空至中性，2026 年底缺乏資料，**定性為 mixed，偏中性**。
- Themes（取自次要來源標題，非原文）：AI 資本支出（約 USD 2,000 億等級的投入是否值得）、Trainium3 晶片與 Nvidia 的競爭、裁員與成本結構、AWS 成長動能、假期銷售表現。

## Insider activity

Net 6mo（2026-06-21 至 2026-12-21，USD）：**買入 USD 0，賣出約 USD 3.84 億（USD 383.6M，22 筆）**。Stock gift 3 筆（Bezos，無市場金額）未計入。

| 內部人 | 職位 | 6mo 賣出 (USD M) | 備註 |
|---|---|---|---|
| BEZOS JEFFREY P | Officer and Director | 346.5 | 2026-08-03，1,209,649 股 @ USD 286.41 |
| JASSY ANDREW R. | CEO | 10.3 | 2026-11-23 約 20,000 股，USD 251–260 |
| ZAPOLSKY DAVID A. | Officer | 7.9 | 2026-11-24 與 2026-08-24 各約 15,430 股 |
| GARMAN MATTHEW S | Officer | 7.5 | 2026-11-23 約 14,541 股 |
| HERRINGTON DOUGLAS J | Officer | 6.8 | 每月約 1,000 股小額賣出，另 11 月有較大筆 |
| OLSAVSKY BRIAN T. | CFO | 3.2 | 2026-11-23 與 2026-08-21 各約 6,172 股 |
| REYNOLDS SHELLEY L | Officer | 1.2 | — |
| HUTTENLOCHER DANIEL P | Director | 0.2 | — |

Notable：
- 最大單筆為 Bezos 2026-08-03 賣出約 USD 3.47 億，佔 6 個月賣出總額約 90%。資料未標示是否為 10b5-1 計畫，無法判斷其動機。
- 高階主管（CEO / CFO / 其他 Officer）於 2026-11 集中有賣出，股價區間約 USD 252–262。
- 過去 6 個月內無任何公開市場買入紀錄。
- 11-13 與 11-20 有大量無金額的 Director / Officer 紀錄（多為股權授予或行權，未標示金額），未納入計算。

## Ownership shifts

- insidersPercentHeld：8.86%
- institutionsPercentHeld：69.13%（float 口徑 75.85%）
- institutionsCount：8,014 家
- 工具僅提供單一時點快照，無法判斷機構持股的季度趨勢。

## Net sentiment score

Composite：**中性（neutral），信心：低**。

- 分析師面：偏多（60 buy / 3 hold / 0 sell，結構穩定），信心高（但缺乏逐筆評等變化）。
- 散戶面：2026 年中以前偏空至中性，2026 年底無資料，信心低。
- 內部人面：6 個月淨賣出約 USD 3.84 億，其中 Bezos 單筆佔大部分，C-suite 賣出金額約 USD 0.29 億，屬偏空訊號，但解讀需考慮 10b5-1 計畫與股權結構，信心中等。

Divergence flag：**yes**。分析師評級明顯偏多，而可取得的散戶情緒（2026 年中）與內部人淨賣出偏空或中性，兩者方向相反。這種分歧本身是需要留意的訊號，但因散戶資料過時，分歧的強度難以精確判斷。

資料缺口：Reddit、StockTwits 直接來源無法存取；2026-12 散戶與分析師異動資料缺失；ratings 逐筆變化未取得。若要提高信心，需允許 api.stocktwits.com 與 Yahoo 相關主機，並於 12 月底後重新執行。

SENTIMENT REPORT COMPLETE
