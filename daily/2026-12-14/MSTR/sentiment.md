# Sentiment — MSTR as of 2026-12-14

資料截止點 2026-12-14，之後的資料視為未知。Reddit、StockTwits 無法取得（見下方），本報告的零售情緒部分為資料缺口，不是中性結論。

## Analyst consensus

16 位分析師：2 strong buy / 13 buy / 1 hold / 0 sell（yf rec_summary 當期 0m）。Buy 類佔 15/16，無 sell。

近期趨勢（yf rec_summary 各期快照，無具體日期）：
- 0m：2 / 13 / 1 / 0
- -1m：2 / 13 / 0 / 1（短暫出現 1 家 sell）
- -2m、-3m：2 / 13 / 1 / 0
- 結論：評級分布基本穩定，唯一的 sell 在 -1m 期間出現後消失。

個別動作（網路搜尋，日期可靠度有限）：
- Barclays 維持 Buy，目標價 $175（標示日期 2026-11-02）
- Citigroup 維持 Buy，目標價 $240（標示日期 2026-10-30）
- Monness 曾給 Sell、目標價 $59，搜尋結果標示 12-04，但年份不明，可能是 2025 年的舊資料，未確認，不列入評分。
- 目標價來源彼此差距很大（stockanalysis 平均約 $234，TipRanks 約 $524），且搜尋結果中的股價也互相矛盾，目標價比較需先確認價格基準。

yf recommendations 工具未回傳個別評等變動明細，因此無法逐筆列出 6 個月內的 upgrade/downgrade。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：WebFetch 被拒絕（無法連線 www.reddit.com），本次無資料。
- StockTwits：api.stocktwits.com 解析失敗（ENOTFOUND），該網域未在本 session 允許清單內，本次無資料。需由使用者於 session 網路設定允許後才能重試。
- X / 新聞：WebSearch 找到的情緒文章多為 2024–2025 年，以及 2026-05 的一篇 StockTwits 報導（當時零售情緒偏多）。沒有可驗證的 2026-12 零售情緒資料。
- 提及量：無法估計，相對於平常水準也無法判斷。
- 主題：無法萃取。
- 間接參考：2026-12-04 與 2026-12-11 的 247wallst 文章標題偏多頭（「bull case 不只是比特幣」、「估值溢價可能成為催化劑」），屬於媒體觀點，不代表零售情緒。

## Insider activity

6 個月窗口：2026-06-15 至 2026-12-14。

| 項目 | 金額（USD M） | 備註 |
|---|---|---|
| 公開市場賣出 | 3.06 | 全部為賣出，無公開市場買入 |
| 選擇權行使（conversion） | 0.64 | 非現金交易，多與同數量賣出相配（含 Chow 行使 $0.19M） |
| 淨公開市場買賣 | -3.06 | 買入為 0 |

主要交易者（窗口內）：
- Patten Jarrod Michael（Director）：12 筆賣出，約 $3.00M，行使價 $18.24 的選擇權行使後賣出。賣出價區間約 $92–171，最近一筆為 2026-11-03 於 $136.04 賣出 950 股。
- Chow Thomas Chia-San（General Counsel）：2026-12-08 於 $63.57–64.99 賣出 906 股，約 $0.06M，為窗口內最近一筆。

窗口外（僅供背景）：2026-06-05 與 2026-06-09，CEO Phong Le 與 CFO Andrew Kang 有大量賣出（約 $11.1M 與 $3.9M，以及 CEO $0.68M）。窗口外不計入評分。

輔助數據：內部人持股約 0.21%，機構持股約 62.6%，機構數 1,416（僅為單一快照，無法判斷趨勢）。

觀察：窗口內無高階主管（CEO/CFO）公開市場買入。賣出集中在董事的選擇權行使後出售，行為較規律，但這段期間的賣出價從 $171 下滑到 $64，持續性賣壓值得留意。

## Net sentiment score

- 分析師：偏多（15/16 buy 類，high confidence；但評等可能落後於價格）
- 內部人：偏空至中性（僅賣出、無買入，多為選擇權行使後賣出，medium confidence）
- 零售：無資料（no confidence）
- 綜合：中性（low confidence）。分析師偏多與內部人偏空並存，零售面缺漏使整體判斷信心偏低。

Divergence flag：無法判定。零售情緒資料缺漏，無法確認零售傾向是否與分析師相反。若後續補上 Reddit 或 StockTwits 資料，優先比對零售是否偏空、分析師偏多（這種分歧常有參考價值）。

資料缺口與後續：
1. Reddit 與 StockTwits 被阻擋，需由使用者允許網域後重試。
2. 網路上的股價與目標價資料互相矛盾，正式比對前需以單一可信行情源確認 2026-12-12 至 12-14 的收盤價。
3. yf recommendations 未提供逐筆評等變動，個別升降評需另外確認。

本報告為情緒彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
