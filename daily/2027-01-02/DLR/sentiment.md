# Sentiment — DLR as of 2027-01-02

資料說明：yf 的 Yahoo 端點本次連線被代理拒絕（403），rec_summary 與 recommendations 回傳相同的計數彙總，未提供逐筆評等變動明細。Reddit、StockTwits 未取得可用的近期資料。以下分析師動態部分取自網路搜尋，日期不一，已逐項標註。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期（0m） | 7 | 24 | 3 | 0 | 0 | 34 |
| 前 1 個月（-1m） | 6 | 24 | 4 | 0 | 0 | 34 |
| 前 2 個月（-2m） | 5 | 24 | 5 | 0 | 0 | 34 |

目前分布：31 buy（含 strong buy）/ 3 hold / 0 sell。

近兩個月趨勢：Buy 類由 29 增至 31，Hold 由 5 降至 3，Sell 維持 0。評等傾向持續往買方集中。

近期評等與目標價（來自網路搜尋，非 yf）：
- HSBC 升評至 Buy，目標價 240 USD（2026-08-14，Benzinga 頁面所列）。
- Evercore ISI 目標價由 230 USD 上調至 240 USD，維持 Outperform（2026-08-18，Benzinga 頁面所列）。
- Barclays 由 Underweight 升至 Equal-Weight（2026-01-13，Fintel 所列，屬較舊動作）。
- 共識目標價：Benzinga 頁面平均 210 USD（27 位分析師，日期未標示）；TipRanks 平均 218.90 USD（近 3 個月 24 位分析師，高 250 / 低 192 USD，日期未標示）。兩者來源與日期不同，不混用。
- 2025-12 至 2026-12 之間未找到其他評等動作，12 月的評等變動資料缺漏。

## Retail social

- Reddit：
  - r/wallstreetbets：搜尋無法取得 DLR 近期討論串，資料不足。
  - r/stocks：唯一找到的 DLR 討論串為 2025 年中，情緒分數約 -0.40（輕度負面），已過時，不納入當前判斷。
  - 當前 Reddit 情緒傾向：資料不足（DATA_UNAVAILABLE）。
- StockTwits：搜尋結果中的 StockTwits 情緒頁顯示 "N/A"，無可用的多空比例，且頁面日期較舊（DATA_UNAVAILABLE）。
- X / 新聞：SentiSense 綜合分數 17（偏多），但日期不明；其來源拆解顯示 Reddit 佔提及 7%、中性，新聞占多數。
- 選擇權部落：Nasdaq 文章列 DLR put/call ratio 2.81，屬偏空定位的訊號，但日期不明，僅作參考。
- 提及量（buzz volume）：DATA_UNAVAILABLE，無法與歷史基準比較。

Themes（依搜尋結果歸納，未取得原始貼文）：
- 多方論點：AI 資料中心需求、既有約 2.8 GW 容量加上約 0.75 GW 在建、租金調升能力。
- 空方或保守論點：估值偏高（約 21 倍 FFO 的說法）、KeyBanc 中性評等，以及過去數次以 DeepSeek 等事件為由的拋售疑慮。
- 引述樣本（搜尋摘要，非原始貼文）：「Bulls point to AI-driven data center demand」式的論述為主流說法。

## Insider activity

統計窗口：2026-07-02 至 2027-01-02。

| 日期 | 人員 | 職稱 | 交易 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-08-27 | PATTERSON MARK R | Director | 賣出 @ 193.96 | 200 | 0.04 |
| 2026-12-17 | LAPERCH WILLIAM G | Director | 贈與（無對價） | 1,000 | 0 |

- Net 6mo：買入 0 USD M ／ 賣出 0.04 USD M（淨賣出 0.04 USD M）。
- 未見 CEO 或 CFO 於窗口內之公開市場交易。
- 窗口外參考（不計入）：CEO POWER ANDREW P 於 2025-09-15 賣出 58,000 股，金額約 10.16 USD M，屬較舊資料。
- 整體判讀：內部人交易量小，無明顯的買進訊號，亦無大規模出脫。

## Ownership shifts

- 機構持股比例（yf major_holders）：約 100.5%（1.00455）。此數值超過 100%，屬資料異常（疑似重複計算），不可直接採信。
- 機構家數：1,821。
- 內部人持股：約 0.03%（0.0003）。
- 持股趨勢：僅有單一時點快照，無法判斷集中度變化（趨勢 DATA_UNAVAILABLE）。

## Net sentiment score

Composite：**偏多（bullish），信心中低**

- 分析師面（權重高）：偏多。31/34 為買方評等、0 賣方評等，近兩月持續升評，目標價上修。
- 散戶面：資料不足，無法判定傾向。僅有的情緒指標（SentiSense 偏多 17、選擇權 put/call 2.81 偏空）日期不明，方向相互矛盾。
- 內部人面：中性偏弱，窗口內僅一筆小額賣出與一筆無對價贈與。
- 信心降低原因：散戶端與 Reddit、StockTwits 資料缺漏，ownership 趨勢缺漏，12 月評等資料缺漏，以及機構持股數值異常。

Divergence flag：**無法判定**。散戶傾向資料不足，無法確認是否與分析師傾向相反。若未來取得的 put/call 資料仍維持在偏空區間，則可能出現「分析師偏多、選擇權偏空」的分歧，屆時應重新檢視。

SENTIMENT REPORT COMPLETE
