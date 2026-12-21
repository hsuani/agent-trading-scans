# Sentiment — QUBT as of 2026-12-22

> 資料時點注意：本報告依指令標示為 2026-12-22，但執行當日系統日期為 2026-12-21，所有數據為可取得的最新資料（約 2026-12-21 以前）。Reddit 與 StockTwits 本次無法取得，零售情緒部分為缺口，詳見下文。

## Analyst consensus

4 buy / 2 hold / 0 sell（無 strong buy、無 strong sell）。買進佔比約 67%。

- 評級分布在 `rec_summary` 與 `recommendations` 工具回傳中完全相同（0m 至 -3m 皆為 4 buy / 2 hold），無法從此工具看出近期升降評等變化。此數字是否為最新快照需要再確認，不宜當作逐月趨勢。
- 近期可見的券商動作（來自網路搜尋，日期已標註）：
  - Ascendiant Capital 維持 Buy，目標價由 $30 調高至 $32（2026-08-26）。
  - Northland Capital Markets 首次覆蓋，給予 Outperform（2026-04）。
  - Wedbush 首次覆蓋，給予 Neutral（日期未確認）。
  - Lake Street 首次覆蓋，給予 Buy（日期未確認）。
- 目標價分歧大：TipRanks 平均目標價約 $27.67，Zacks 約 $17.40（兩者皆為未標日期的聚合頁面，時點不明）。
- 價格背景：2026-07 年內區間約 $6.18 至 $25.84；2026-08 內部人授予價約 $8.14 至 $8.95，可推估 8 月附近股價在 $8 至 $9 區間。本次未取得 12 月的最新報價，評級與目標價的時點與現價可能有落差。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本次 WebFetch 回傳 "unable to fetch"，無法取得貼文樣本與情緒傾向。此來源缺失。
- StockTwits：DNS 解析失敗（api.stocktwits.com 不在本次允許的網路範圍內），本次未取得。需於 session 網路設定允許該網域後才能重試。
- X / 新聞聊天：網路搜尋未找到 2026-12 的相關輿論。搜尋結果多為 2026 年中以前的券商評論與股價波動報導，無法判斷年末的散戶情緒。
- 聲量（buzz volume）：無法量化，無法與平時比較。
- 傾向：無法判定（資料缺口）。
- 主題：本次無法從零售端抽出可靠的重複主題。網路搜尋中較常出現的長期論點是券商所稱的「市占與產業成長」，以及較早期的估值與營收規模疑慮（來源為 2025 年底與更早的評論文章），這些是券商與媒體的觀點，不是零售貼文。

## Insider activity

Net 6mo（2026-06-21 至 2026-12-21）：$0 買入 / $0 賣出（以公開市場的 open-market 買賣計）。

此期間的所有申報皆為授予（Stock Award）或衍生性證券轉換（Conversion of Exercise），無公開市場買入或賣出：

| 日期 | 申報人 | 職稱 | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-08-20 | HUANG YUPING | CEO | 授予 + 衍生性轉換（價 $8.14 至 $8.95） | 584,897（多筆） | 約 4.8 至 5.2（估值，非現金買入） |
| 2026-05-28 | HUANG YUPING / DIANAT POUYA / BEGLIARBEKOV MILAN | CEO / Officer / COO | 授予（價 $0） | 58,558 / 24,774 / 24,774 | 0 |
| 2026-04-13 | 董事會五位成員（TURMELLE、FAGENSON、WEIMER、SHABANI、SCHWARTZ） | Director | 董事授予（價 $6.78） | 22,123 每人 | 約 0.15 每人 |

6mo 之前較近期的公開市場交易（僅供參考，不計入本期）：
- 2026-03-11 General Counsel ROBERTS CHRISTOPHER BRUCE 賣出 78,262 股，價 $7.85，約 $0.61M；同日另有 400,000 股衍生性轉換（價 $6.85）。
- 2026-01-07 COO BEGLIARBEKOV MILAN 賣出 2,860 股，價 $11.85，約 $0.03M。
- 2025 下半年至 2025 年中：CEO HUANG YUPING 多筆賣出（如 2025-09-04 以 $14.42 賣 1,000,000 股，約 $14.4M；2025-05-19 以 $11.70 賣 500,000 股，約 $5.9M），CFO BOEHMLER 與董事 SHABANI、FAGENSON 亦有賣出。

解讀：近六個月沒有公開市場的買賣，內部人活動以薪酬授予為主。前一年度（2025）的 CEO 與 CFO 賣出規模較大，但較早期。此處不以 6mo 之前的賣出推論當前情緒。

## Ownership shifts

- 內部人持股：約 12.1%。
- 機構持股：約 48.7%（流通股口徑約 55.4%）；機構數量約 443 家。
- 趨勢：本次工具只回傳單一時點快照，無法判斷近期增減持趨勢。若要判定機構集中度是否上升，需要過去幾季的 13F 資料。

## Net sentiment score

Composite: **中性偏多（neutral-to-mildly-bullish），信心度低**。

- 分析師端：偏多（4 buy / 2 hold / 0 sell，目標價區間寬且時點不明）。
- 內部人端：中性（6mo 無公開市場交易，僅薪酬授予）。
- 零售端：無資料（Reddit、StockTwits 皆無法取得，X 無可用的 2026-12 樣本）。

信心度低的原因是零售情緒完全缺失，而分析師評級快照可能不是最新。若要提高信心，需要：(1) 允許 api.stocktwits.com 的網路存取後重試，(2) 取得 Reddit 的可用來源，(3) 取得 2026-12 的現價與近期評級變更。

Divergence flag: **無法判定**。零售傾向資料不足，無法判斷是否與分析師傾向相反。

SENTIMENT REPORT COMPLETE
