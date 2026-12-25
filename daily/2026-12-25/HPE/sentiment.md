# Sentiment — HPE as of 2026-12-25

## Analyst consensus
yf rec_summary（最新期 0m）：24 家，Strong Buy 5 / Buy 10 / Hold 9 / Sell 0 / Strong Sell 0，即 15 Buy（含 Strong Buy）/ 9 Hold / 0 Sell。

| 期間 | Strong Buy | Buy | Hold | Sell | Buy 合計 |
|---|---|---|---|---|---|
| 0m（當前） | 5 | 10 | 9 | 0 | 15 |
| -1m | 5 | 10 | 9 | 0 | 15 |
| -2m | 4 | 10 | 10 | 0 | 14 |
| -3m | 4 | 10 | 10 | 0 | 14 |

- 近三個月趨勢：Hold 由 10 降至 9、Buy 由 14 升至 15，評級小幅偏多，但變動幅度極小（一家評級變動）。
- 個別券商升降評與目標價變動：yf 工具只回傳彙總家數，未提供逐家事件，**DATA_UNAVAILABLE**。
- 外部來源（WebSearch）數字不一致：Benzinga 價格目標頁（標示 12/18）為 11 Buy / 5 Hold（16 家），平均目標價約 $61.62，較當時價格高約 27%；Barchart 類來源描述為 "Moderate Buy"（19 家）。以 yf 為主，外部數字僅作交叉參照，因日期與樣本不同。
- 負面事件：WebSearch 摘要提及 Barron's 報導「HPE 股價在 2026 年上漲 159% 後遭降評」，但無法驗證原文與日期，標記為**未確認**。

## Retail social
- Reddit：本次未抓取 r/wallstreetbets 與 r/stocks 原始討論串（依任務限定只用 WebSearch 與 yf，不直接抓取 Reddit JSON）。WebSearch 找不到 2026 年 12 月的 HPE 相關 Reddit 討論串，僅見一則 2025 年 3 月的 r/TradingAnalytics 文章（已過期，不採用）。Reddit 討論量與傾向：**DATA_UNAVAILABLE**。
- StockTwits / X：StockTwits 原始串流未抓取（依任務限定）。第三方情緒追蹤站 AltIndex 顯示綜合分數 75/100（偏多）、僅 StockTwits 分數 92/100（Bullish）。這些是自動化 NLP 分數，樣本與日期不明，僅供參考。
- 討論量（相對常態）：**DATA_UNAVAILABLE**，無可靠提及次數。
- 選擇權情緒：Benzinga 摘要指出近期 HPE 選擇權交易負面情緒多於正面（日期不明）。
- 新聞情緒：MarketBeat 新聞情緒分數 0.32（範圍 -2 至 2，偏正面，日期不明）。
- 價格脈絡（yf 內部人交易價格推算）：2025 年 12 月約 $23–25，2026 年 9 月至 10 月高點約 $60–68，2026 年 12 月交易價約 $42–47。股價大幅上漲後市場討論轉為估值與獲利了結。
- 主要主題（依 WebSearch 摘要，樣本有限）：
  - 多方：AI 基礎設施與雲端營收成長、股價動能、股息殖利率（2025 年舊文）。
  - 空方／謹慎：估值已反映大部分上行空間、股價漲幅後的評級下調、內部人大額出售。
- 代表性引述（外部標題，非原文）：「HPE stock downgraded after a 159% rise in 2026」。

## Insider activity
以 yf insider 紀錄計算，區間 2026-06-25 至 2026-12-25（6 個月）。只計入公開市場 "Sale" 與 "Purchase"，排除選擇權行使（Conversion of Exercise）、股票授予（Stock Award）、贈與（Stock Gift）與無金額紀錄。

Net 6mo：公開市場買入 **$0.0M**（無），公開市場賣出約 **$59.0M**（共 12 筆）。淨額約 **-$59.0M**。

| 日期 | 內部人 | 職稱 | 方向 | 股數 | 金額（USD M） | 成交價（約） |
|---|---|---|---|---|---|---|
| 2026-12-11 | RUSSO FIDELMA | CTO | 賣出 | 212,174 | 9.05 | ~42.7 |
| 2026-12-11 | MACDONALD NEIL B | Officer | 賣出 | 165,000 | 7.05 | ~42.7 |
| 2026-12-11 | CULLOTY MAEVE C | President | 賣出 | 36,951 | 1.61 | ~43.6 |
| 2026-12-10 | MYERS MARIE ELIZABETH | CFO | 賣出 | 39,830 | 1.86 | 46.61 |
| 2026-12-11 | COX JEREMY K. | CTO | 賣出 | 28,775 | 1.28 | ~44.5 |
| 2026-12-11 | KARROS KIRT P | Officer | 賣出 | 13,804 | 0.61 | ~44.5 |
| 2026-11-16 | RAHIM RAMI | Officer | 賣出 | 25,555 | 1.18 | 46.34 |
| 2026-10-05 | NERI ANTONIO F | CEO | 賣出 | 250,000 | 17.08 | 68.31 |
| 2026-09-29 | RAHIM RAMI | Officer | 賣出 | 34,456 | 2.12 | 61.42 |
| 2026-09-14 | REINER GARY M | Director | 賣出 | 17,000 | 0.97 | 56.91 |
| 2026-09-11 | NERI ANTONIO F | CEO | 賣出 | 250,000 | 15.11 | 60.44 |
| 2026-07-22 | KARROS KIRT P | Officer | 賣出 | 23,675 | 1.11 | 47.02 |

- 最大賣方：CEO NERI ANTONIO F 於 9 月與 10 月共出售 500,000 股，約 $32.2M（9/11 $15.11M、10/5 $17.08M）。
- CTO RUSSO FIDELMA 12 月出售 212,174 股（$9.05M），且於 12/8 行使選擇權（成本約 $23.86）後隨即賣出，屬行使後出售模式。
- CFO MYERS 於 12/10 出售 39,830 股（$1.86M）。
- 無任何董事或高階主管公開市場買入紀錄。
- 董事會成員（REINER、LANE、RUSSO PATRICIA 等）於 2026 年 6 月與 9 月有股票授予，性質為薪酬，非市場買入。
- 12/15 有選擇權行使與股票授予（如 RAHIM RAMI 76,365 股），屬行使與授予，不計入買賣淨額。
- 12/07 有多筆 CEO、CTO、CFO 等無金額紀錄（如 NERI 170,792 股），性質不明，可能為稅務代扣或內部轉移，**未計入**淨額。
- 注意：部分賣出可能屬預先排定的 10b5-1 交易計畫，yf 資料無法判定，此處未假設。

## Ownership shifts
- 機構持股比例 90.08%（institutionsPercentHeld），浮動股口徑 90.40%，機構家數 2,219。
- 內部人持股比例 0.36%。
- 歷史趨勢：yf 只提供當前快照，季度變化**DATA_UNAVAILABLE**。機構集中度高，但目前無法判斷近期是增持或減持。

## Net sentiment score
- 分析師：偏多（15 Buy / 9 Hold / 0 Sell，近三月小幅改善），信心：中。
- 內部人：偏空（6 個月約 $59.0M 公開市場賣出、零買入，CEO 與多位高階主管參與），信心：中高。
- 散戶與第三方情緒：偏多但樣本薄弱（AltIndex 75 與 92，MarketBeat 0.32），選擇權流向偏空（日期不明），信心：低。
- 綜合：**中性偏空**（以內部人與選擇權流向為主要調整因子），信心：低至中。資料缺口包括 Reddit、StockTwits 原始串流、X 討論量與逐家分析師事件。

Divergence flag: **是**。分析師與第三方情緒偏多，但內部人大額賣出與選擇權流向偏空，兩者方向相反。散戶討論的樣本不足以判定是否與分析師反向，因此只能確認內部人與分析師之間存在分歧。

SENTIMENT REPORT COMPLETE
