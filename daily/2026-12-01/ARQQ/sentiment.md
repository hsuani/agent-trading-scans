# Sentiment — ARQQ as of 2026-12-01

資料時點：yf 快取 `prices/yf/ARQQ.json` 更新於 2026-11-30 19:00 UTC，即時 yf 介面部分被沙盒封鎖，以快取補足。所有數字以 2026-12-01 為界，之後日期視為未知。金額單位：USD（M = 百萬美元）。

## 資料可得性

| 來源 | 狀態 |
|---|---|
| yf `rec_summary` / `recommendations` | 即時與快取皆為空，分析師分布 DATA_UNAVAILABLE |
| yf `insider` | 可用，最新一筆 2026-10-16 |
| yf `major_holders` / `inst_holders` | 可用，13F 最新至 2026-09-30（Penserra 停在 2026-06-30） |
| Reddit (r/wallstreetbets, r/stocks) | 沙盒封鎖，DATA_UNAVAILABLE，未重試 |
| StockTwits | 沙盒封鎖，DATA_UNAVAILABLE |
| WebSearch 補充 | 可用，但多為 2025 年舊文或第三方摘要，未經核對 |

## Analyst consensus

目前 buy / hold / sell 分布：**DATA_UNAVAILABLE**（yf 即時與快取皆無評等彙總）。

次要來源（WebSearch，非官方資料，需獨立驗證）：
- 唯一常見覆蓋券商為 H.C. Wainwright，評等 Buy，目標價 $60，最後一次維持評等約 2025-12-18，已近一年，屬陳舊資料。
- Benzinga 顯示 2 位分析師共識目標價 $30.75，與「單一分析師」的描述不一致。
- TipRanks 顯示 Neutral、目標價 $11.50，屬 AI 模型輸出而非券商評等，權重低。
- 近期評等升降與目標價變動：無可驗證紀錄。覆蓋極薄，此項不具統計意義。

## Retail social

- **Reddit**：直接查詢被沙盒封鎖。WebSearch 僅找到 2025-08 的 r/wallstreetbets 每日串中一則單行喊單留言，屬舊資料，無法代表 2026 年 11 月的情緒。Tilt：無法判定。
- **StockTwits / X**：StockTwits 封鎖；X 無可驗證的近期貼文。
- **討論量**：DATA_UNAVAILABLE，無法與常態比較。
- **二手報導語氣**：偏空至中性。TipRanks 技術面情緒為 Negative；Tickeron 描述趨勢下行；Nasdaq / Motley Fool 報導本月跌幅約 19%，並指投資人從投機成長股撤出。
- **主要主題（第三方摘要，未核對）**：
  1. 後量子加密（anti-quantum）敘事，多見於 2025 年看多文章。
  2. 營收疑慮：Tickeron 摘要稱 FY2026 初步營收約 $1M，下半年因失去一名中東大客戶而下滑。此數字與約 $288M 市值相比倍數極高，需以公司公告核對。
  3. 高波動：30 日隱含波動率約 106%，beta 約 3.1（TradingView 摘要）。

## Insider activity

期間：2026-05-30 至 2026-11-30。

- 公開市場買入：**0 筆 / $0**
- 公開市場賣出：**27 筆，約 97,790 股，約 $2.68M**
- 衍生性證券轉換（行權價 $2.50）：3 筆，約 4.79M 股，帳面金額約 $11.98M。屬非現金轉換，未計入買賣淨額。
- 淨額：$0 買入 − $2.68M 賣出 = **淨賣出 $2.68M**

| 人員 | 職稱 | 期間賣出金額 (USD M) | 主要交易 |
|---|---|---|---|
| Manfredi Lefebvre d'Ovidio | Director | 1.64 | 2026-07-01 賣出 54,444 股，價 $30.07–30.24；2026-09-22 轉換 4.6M 股 |
| Andrew Leaver | CEO | 0.48 | 2026-07-02 @ $25.20；10-02 / 10-05 / 10-06 密集賣出 @ $23.78–24.47；10-13 @ $16.40 |
| Patrick Willcocks | General Counsel | 0.21 | 2026-06-30 @ $29.48；多次 Jul / Oct 賣出 |
| Jennifer Bers | Officer | 0.18 | 2026-06-22 @ $21.42 |
| Paul Feenan | Officer | 0.08 | 7 月與 10 月多次賣出 |
| Nicholas Nilan | Officer | 0.04 | 10 月賣出 |
| Ben Wilder | COO | 0.04 | 7 月與 10 月多次賣出 |
| Garth Ritchie | Director | 0.02 | 小額多次賣出；6-05 另有 73,562 股轉換 |

（加總校驗：各項相加約 $2.68M，與彙總一致。）

重點：
- 10 月初數日內，CEO 與多名高管同日賣出，價格約 $23.8–24.5；10-13 CEO 再以 $16.40 賣出。期間股價大幅下跌。
- 董事 Lefebvre d'Ovidio 為期間最大賣方，另有 4.6M 股轉換，屬大額權益變動，需確認其持股用途。
- 賣出是否屬 10b5-1 計畫，資料無法判定。
- 約 40 筆無金額交易（疑為獎勵、稅務代扣或歸屬），未計入上述金額。
- 資料中最新內部人交易為 2026-10-16，11 月無新申報紀錄。
- 前 CFO Pointon 之 4 月賣出在期間之外，未計入。

## Ownership shifts

- 內部人持股：3.15%。
- 機構持股：82.9%，共 98 家。
- 前兩大股東：
  - Penserra Capital Management：32.46%，約 5.08M 股，報告日 2026-06-30，季增 +2.50%。
  - Defiance ETFs：32.21%，約 5.04M 股，報告日 2026-09-30，季減 −1.14%。
- 兩者合計約 64.7%（yfinance pctHeld 基準）。以 17.40M 流通股反算，約 58%，兩者分母不同。持股高度集中，少數大戶動向主導流通。
- Penserra 最新報告停在 2026-06-30，可能代表 Q3 13F 資料缺漏，需確認。
- 做空：short % of float 16.19%，約 2.06M 股，days to cover 6.98（快取 info）。屬偏空持倉訊號，非散戶情緒。

## 資料衝突

- **股價**：快取 2026-11-30 收盤參考 $16.56。WebSearch 來源引用 2026-11-18 約 $12.75。兩者日期不同，無法互相核對，以本 pipeline 快取為準。
- **下次財報日**：快取為 2026-12-09，TipRanks 摘要為 2026-12-16，待確認。
- **機構資料日期**：Penserra 為 6/30，其餘為 9/30，日期不一致。

## Net sentiment score

- 分析師面：**資料不足**（僅一位券商、評等陳舊）。信心：低。
- 內部人面：**偏空**（零買入、淨賣出約 $2.68M，集中於 CEO 與董事）。信心：中（樣本有限，可能含計畫性交易）。
- 散戶面：**無法量化**，二手語氣偏空至中性。信心：低。
- 持倉與技術面：**偏空**（空單約 16% 流通股、days to cover 約 7，TipRanks 技術面 Negative）。信心：中。

**綜合：偏空（bearish），信心低。** 主要依據為內部人與持倉訊號，而非散戶情緒或分析師評等。

**背離旗標：未確認（資料不足）**。若以 H.C. Wainwright 的 Buy 評等為分析師傾向，則與內部人賣出及技術面偏空方向相反。但該評等已近一年未更新，不足以作為可靠的背離訊號。

---

來源（WebSearch 補充，皆為第三方摘要）：
- https://www.benzinga.com/quote/ARQQ/analyst-ratings
- https://www.tipranks.com/stocks/ARQQ/stock-analysis
- https://www.zacks.com/stock/research/ARQQ/price-target-stock-forecast
- https://www.aaii.com/investingideas/article/543344-why-arqit-quantum-inc8217s-arqq-stock-is-up-504
- https://www.nasdaq.com/articles/why-arqit-quantum-stock-plummeted-week
- https://marketchameleon.com/Overview/ARQQ/MultiLegOptionTrades/
- https://chartexchange.com/symbol/nasdaq-arqq/trends/reddit/

本報告不構成交易建議。

SENTIMENT REPORT COMPLETE
