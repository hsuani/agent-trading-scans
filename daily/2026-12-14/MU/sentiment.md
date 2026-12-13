# Sentiment — MU as of 2026-12-14

資料截止原則：2026-12-14 之後的資料一律視為未知。網路搜尋結果中提及 12/17 財報結果、12/18、12/26 等日期的內容已排除。

## Analyst consensus
49 位分析師：8 strong buy / 36 buy / 5 hold / 0 sell / 0 strong sell（yfinance rec_summary，0m 快照）。買進評級占比約 90%（44/49）。
相較約 3 個月前快照（9 SB / 36 B / 3 H / 0 S / 1 SS），hold 由 3 增至 5，strong sell 由 1 降至 0，評級整體微幅降溫，但未出現賣出評級。

近期評等與目標價變動（來源為新聞彙整，屬次要來源，未逐一核對原始研報）：
| 日期 | 機構 | 動作 | 目標價 (USD) |
|---|---|---|---|
| 12/03 | Goldman Sachs | 升級至 Buy | 1,100（由 1,250 下調） |
| 12/07 | Bernstein | 降級至 Market Perform | 760（由 1,300 下調） |
| 12/上旬 | RBC | 維持 Outperform | 1,000（由 1,500 下調，降幅約 33%） |

整體解讀：評級面仍偏多，但目標價普遍下修。RBC 認為過剩記憶體供給風險「有限」，Goldman 則指 2028 年需求不確定性仍是重大風險，Bernstein 直接轉為中性。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：本次無法取得。WebFetch 回報 www.reddit.com 無法存取，已軟失敗略過，無法量化貼文數與多空傾向。
- StockTwits：本次無法取得。api.stocktwits.com 解析失敗（DNS / 網路政策阻擋），已略過，需由使用者確認該網域是否允許後才能重試。
- X / 新聞聊天：僅能透過新聞彙整間接觀察，有一則彙整文章提及 StockTwits 情緒在 12/9 前後由 neutral 轉 bullish，但來源可靠度有限，不納入評分。
- 聲量（buzz volume）：無法量化，無法與平常基準比較。
- 多空傾向：無直接樣本，無法判定。
- 主要話題（由新聞標題推估，非社群原文）：
  1. AI 與 HBM 需求是否支撐 2027 年展望
  2. 記憶體過剩供給風險是否可控（RBC 認為有限、Bernstein 持保留態度）
  3. 股價自 6 月高點 1,214 回落約 44%，回檔後的進場時機爭議
  4. 財報與股票回購（董事會授權最高約 35.16 B USD 的買回額度，12/9 起生效；該數字來自單一彙整來源，未核對）

## Insider activity
統計區間：2026-06-14 至 2026-12-14（6 個月）。yfinance insider 資料覆蓋至 2024-12 起，本區間內有 13 筆交易。

Net 6mo：約 0 USD 買進，約 207.8 M USD 賣出（合計淨賣出約 207.8 M USD）。區間內無任何公開市場買進紀錄。

主要交易（USD M，依日期排序）：
| 日期 | 姓名 | 職位 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 10/16 | Scott J. DeBoer | President | 賣出 | 28,544 | 25.7 |
| 08/21 | Sanjay Mehrotra | CEO | 賣出 | 40,000 | 38.8 |
| 08/18 | Sumit Sadana | Officer | 賣出 | 15,000 | 14.0 |
| 07/24 | Sanjay Mehrotra | CEO | 賣出 | 40,000（分兩筆） | 37.3 |
| 07/23 | Scott R. Allen | Officer | 賣出 | 879 | 0.9 |
| 07/01 | April S. Arnzen | Officer | 賣出 | 40,000 | 43.4 |
| 06/30 | Lynn A. Dugle | Director | 賣出 | 1,300 | 1.5 |
| 06/26 | Sanjay Mehrotra | CEO | 賣出 | 40,000（分兩筆） | 46.4 |

註：6/30 與 6/26 另有 Director 的 stock award / gift，金額為 0，未計入。
抽樣核對：DeBoer 28,544 股 × 約 900.01 USD ≈ 25.7 M USD，與系統值吻合。

重點觀察：
- 賣出集中在 CEO 與高階主管，CEO Mehrotra 於區間內合計賣出約 122.5 M USD（6/26、7/24、8/21 共三個交易日）。
- 股價區間約 900–1,190 USD 時賣出，目前股價（約 685 USD，見下）低於多數成交價。
- 無任何董事或高管買進，屬於單向賣出。注意：大量賣出可能來自 10b5-1 預先排定計畫，本報告無法從資料確認，故僅作為中性偏空的訊號，不作定論。

## Ownership shifts
- 機構持股比例：約 70.5%（institutionsPercentHeld 0.705），機構數 5,207。
- 內部人持股：約 0.24%。
- 趨勢：本次僅取得當前快照，無歷史季度變化資料，無法判定機構集中度是增加或減少。Yahoo 端點被阻擋，無法取得 13F 季度變化，此項資料不完整。

## Price context
依新聞來源，股價約 685 USD，較 6 月 52 週高點 1,214 USD 低約 44%，年初至今仍有正報酬（來源之間數字不一致，一處寫 117%、另一處寫 126%，未能確認）。此數字未以行情工具核對，請以正式行情為準。

## Net sentiment score
- 分析師面：偏多（高信心於評級分布；中信心於趨勢，目標價普遍下修）
- 內部人面：偏空（中信心；大量單向賣出，但可能含預先排定計畫）
- 散戶面：無法判定（低信心；Reddit 與 StockTwits 皆未取得）

綜合：中性（neutral），信心低至中等。分析師評級偏多，但目標價下修與內部人持續賣出抵銷部分正面訊號；散戶情緒缺漏，無法完整評估。

Divergence flag：無法判定（no data）。若以可得資料看，分析師評級偏多而內部人淨賣出，兩者方向不一致，但這不是散戶與分析師的對比。待 Reddit 或 StockTwits 可存取後再重新評估。

## 資料缺口與限制
1. Reddit（wallstreetbets、stocks）：無法存取，散戶樣本缺失。
2. StockTwits：DNS 解析失敗，需由使用者開放 api.stocktwits.com 網域。
3. Yahoo Finance 多數端點被代理阻擋（query1、query2、guce、fc），僅 rec_summary、insider、部分 major_holders 可取得；recommendations 歷史評等變動細節未能完整取得。
4. 新聞來源中有若干內容提及 12/17 之後的財報結果與股價，依日期紀律排除。
5. 目標價與回購金額來自新聞彙整，未與原始研報核對。

SENTIMENT REPORT COMPLETE
