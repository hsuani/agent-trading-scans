# Sentiment — IBM as of 2026-12-16

## Analyst consensus
目前評級分布（yf rec_summary，0m）：Strong Buy 3 / Buy 10 / Hold 11 / Sell 1 / Strong Sell 1，共 26 家。

- **BUY% = 50.0%**（Strong Buy + Buy = 13 / 26）。單看 Buy 不含 Strong Buy 為 38.5%。
- Hold 42.3%，Sell + Strong Sell 合計 7.7%。

近四個月趨勢（yf recommendations）：

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 總家數 | BUY%（SB+B） |
|---|---|---|---|---|---|---|---|
| -3m | 3 | 9 | 10 | 1 | 1 | 24 | 50.0% |
| -2m | 3 | 9 | 11 | 1 | 1 | 25 | 48.0% |
| -1m | 3 | 10 | 11 | 1 | 1 | 26 | 50.0% |
| 0m | 3 | 10 | 11 | 1 | 1 | 26 | 50.0% |

- 近三個月評級結構穩定，BUY% 維持在 48% 至 50% 區間。家數由 24 增至 26，新增一家為 Buy。
- 本次工具只回傳彙總分布，沒有個別券商的升評、降評明細。
- 目標價變動：DATA_UNAVAILABLE（yf 未回傳目標價資料）。
- 次要來源（WebSearch，非 yf 原始資料，待核實）：Fintel 平均一年目標價約 256.74 USD，日期不明。另有一則 Stocktwits 文章提到 Goldman 對 IBM 量子安全題材的正面看法，以及「多家券商於某週五調高目標價」，但未標明具體券商與幅度，無法驗證。
- 注意：一則 WebSearch 摘要稱「10 家 Strong Buy」，與 yf 的 Strong Buy 3 家不一致。本報告以 yf 為準。

## Retail social
- **Reddit（r/wallstreetbets、r/stocks）**：DATA_UNAVAILABLE。WebFetch 遭 reddit.com 拒絕，無法取得貼文樣本與 tilt。
- **StockTwits**：DATA_UNAVAILABLE。api.stocktwits.com 在本 session 無法解析（DNS 失敗），需在 session 網路設定中允許該網域後再試。
- **X / 新聞 WebSearch（次要參考，時間不一致）**：
  - 一則 Stocktwits 文章（2026-05-28 更新）描述零售情緒為「extremely bullish」、訊息量「extremely high」，但資料已超過六個月，不代表目前狀態。
  - 另一則 Stocktwits 文章（2026-12-04 前後）提到零售情緒仍在最樂觀區間，且 IBM 12 月初因量子計畫再受關注。此為摘要轉述，未直接驗證原始訊息。
  - Seeking Alpha 文章「IBM: Quantum Hopium」以約 26x 前瞻本益比認為股價偏貴，認為過去漲幅多來自估值擴張而非獲利成長。
- **Buzz 量（相對常態）**：DATA_UNAVAILABLE。無可靠的提及次數資料，無法判斷相對於平常是放大或縮小。
- **Themes（從次要來源歸納）**：
  1. 量子運算路線圖（2029 年大規模量子電腦投資約 100 億美元，文獻中提到 2026 年底可能達到 quantum advantage 的說法）。
  2. 估值（前瞻 P/E 偏高、多數漲幅來自倍數擴張）。
  3. 後量子安全題材（Goldman 的 2027 年相關看法）。
- **Retail tilt**：無法以一手資料判定。次要來源偏樂觀，但時效不足，標示為**低信心**。

## Insider activity
過去 6 個月（2026-06-16 至 2026-12-16）yf insider 紀錄：

| 日期 | 申報人 | 職位 | 類型 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-08-26 | THOMAS ROBERT DAVID | Officer | Sale @ 230.32 | 25,000 | 5.76M |
| 2026-07-01 | ROBINSON ANNE | Officer | 無類型說明（金額空白） | 7,295 | 不詳 |

- **Net 6mo：買入 0 USD ／ 賣出約 5.76M USD（僅一筆有價交易）**。
- CEO（KRISHNA ARVIND）與 CFO（KAVANAUGH JAMES J.）在此區間無公開市場交易紀錄。
- ROBINSON ANNE 的 7,295 股無價格與交易說明，性質無法確認，可能是獎勵股歸屬或稅務扣繳，不計入買賣淨額。

區間外的紀錄（僅作背景，不計入 6mo）：
- 2026-01-30 FARR DAVID N（Director）買入 1,000 股 @ 304.00，約 0.30M USD。
- 2026-02-25 MIEBACH MICHAEL（Director）買入 434 股 @ 233.33，約 0.10M USD；HOWARD MICHELLE J.（Director）買入 50 股 @ 237.83，約 0.01M USD。
- 2026-01-30 與 2026-02-20 前後有大量獎勵股（Grant）紀錄，CEO 與 CFO 亦在內，屬薪酬結構性配股，不視為市場買入。

## Ownership shifts
- 機構持股比例：64.6%（institutionsPercentHeld）；機構家數 4,298。
- 內部人持股比例：0.16%。
- 機構家數歷史趨勢：DATA_UNAVAILABLE（只有當期數字）。
- 前十大持股（截至 2026-09-30，13F 資料）合計約 32.75%：

| 股東 | 持股比例 | 季度股數變化 |
|---|---|---|
| BlackRock | 8.04% | -1.0% |
| Vanguard Capital Mgmt | 6.52% | +0.5% |
| State Street | 5.91% | -0.3% |
| Vanguard Portfolio Mgmt | 3.01% | +0.5% |
| Geode Capital | 2.53% | +2.1% |
| Morgan Stanley | 1.79% | -3.0% |
| Bank of America | 1.66% | +4.8% |
| Capital World Investors | 1.16% | -32.5% |
| JPMorgan Chase | 1.13% | -13.9% |
| Northern Trust | 1.00% | -7.7% |

- 解讀：前十大變動方向分歧，主動型大型機構（Capital World、JPMorgan、Northern Trust）減碼較明顯，被動指數型（Vanguard、Geode）小幅增持。整體無集中度大幅改變的訊號。

## Net sentiment score
**Composite：中性（neutral），信心：低。**

- 分析師面：中性偏多。BUY% 50.0%，近三個月穩定，但 Hold 仍占 42%。
- 內部人面：偏中性。6 個月內僅一筆約 5.76M USD 的 Officer 賣出，無 CEO/CFO 公開市場買賣；較早的 Director 買入金額小。
- 零售面：無一手資料，次要來源偏樂觀但時效不足。
- 機構面：中性。前十大持股合計約 32.75%，變動方向分歧。

**Divergence flag：無法判定。** 零售端資料缺失，無法確認零售是否與分析師方向相反。次要來源顯示零售偏樂觀、分析師 BUY% 為 50%，兩者可能並無明顯背離，但這是基於時效不足的資料，不能作為結論。

**資料缺口摘要**：Reddit 與 StockTwits 不可用；目標價與個別升降評明細不可用；buzz 量不可用；機構家數歷史不可用。yf 在本次執行中多個 Yahoo 網域遭 proxy 403 拒絕，資料可能部分來自快取，但工具未標示各欄位來源，未能逐項確認時效。

SENTIMENT REPORT COMPLETE
