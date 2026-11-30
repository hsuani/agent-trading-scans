# Sentiment — LAES (SEALSQ Corp) as of 2026-12-01

資料說明：LAES 為 SEALSQ Corp。本沙盒無法直接存取 Reddit、StockTwits 與財經網站，且 yf.py 即時 ratings/holders 子命令不存在（正確子命令為 recommendations / rec_summary / major_holders / inst_holders），因此分析師與機構資料改讀 repo 快取 prices/yf/LAES.json（refreshed 2026-11-30T19:01Z）。散戶情緒只能使用 WebSearch 的間接結果，最新可得的 StockTwits 情緒讀數停在 2026-01。以下 2026-12-01 之後的資料一律視為未知。

## Analyst consensus
2 buy / 0 hold / 0 sell（strongBuy 1、buy 1；hold、sell、strongSell 皆為 0）。
- 覆蓋家數只有 2 家，樣本過少，不足以代表市場共識。
- 近一期（0m）與前一期（-1m）分布相同，快取中沒有近期評等變動、升降評、目標價變動紀錄。
- 網路搜尋的 AAII 摘要提到「過去一個月分析師既有降評也有升評」，但快取無對應明細，無法核實，本報告不採計。
- 下一次財報日（快取 earnings_dates）為 2027-03-22，未在本期範圍內。

## Retail social
- Reddit：DATA_UNAVAILABLE（沙盒封鎖，未查詢）。
- StockTwits：即時頁面無法存取。搜尋結果中最新的情緒讀數為 2026-01-22，當時在 MoU 消息後屬「extremely bullish」；2025-11-21 則為「bearish」。這些都已超過 10 個月，不代表 2026-11 的現況。
- X / 新聞討論：2026-11 的 WebSearch 結果以價格與技術面自動化文章為主（AAII 2026-11-16 一則寫股價約 1.155 美元、單日跌 7.6%、當月跌約 21%；Tickeron 2026-11-09 指股價低於 50 日與 200 日均線；2026-11-18 因收購意向書上漲 9.39%）。沒有找到具代表性的散戶原文，因此不引用。
- 聲量：無法取得可比的提及次數，聲量評估標示為 DATA_UNAVAILABLE。
- 主要議題（依較早期的 StockTwits 報導歸納）：股權稀釋疑慮（直接增資 $10M 之後討論熱烈）、量子安全與衛星相關題材的追捧、股價跌破均線後的抄底與觀望分歧。這些是歷史主題，不是 2026-11 的實測結果。
- 散戶傾向：2026-11 無可靠讀數，標示為 unknown。

## Insider activity
過去 6 個月（2026-06-01 至 2026-11-30）：
- 公開市場買入：$0（無）。
- 公開市場賣出：約 $0.42M（10 筆，合計約 42.2 萬美元）。
- 選擇權行使（Conversion of exercise，行權價 $0.01）：約 241 萬股，行權成本約 $0.024M。這類行權不是買進，但會增加持股，且多數後續是否賣出需等 Form 4 確認。

主要人員：
| 日期 | 姓名 | 職位 | 交易 | 股數 | 金額（USD） |
|---|---|---|---|---|---|
| 2026-06-03 | MOREIRA CARLOS CREUS | CEO | 公開市場賣出 @ 3.53–3.69 | 17,005 | 61,649 |
| 2026-06-03 | O'HARA JOHN CHARLES | CFO | 公開市場賣出 @ 3.53–3.69 | 15,582 | 56,635 |
| 2026-06-05 | MOREIRA / O'HARA | CEO / CFO | 小額賣出 @ 3.51 | 300 / 143 | 1,053 / 502 |
| 2026-07-08 | ENGUENT JEAN-PIERRE | Officer | 賣出 @ 2.82 | 15,000 | 42,267 |
| 2026-08-05 | ENGUENT JEAN-PIERRE | Officer | 賣出 @ 2.46 | 15,000 | 36,856 |
| 2026-09-03 | ENGUENT JEAN-PIERRE | Officer | 賣出 @ 2.40 | 15,000 | 36,030 |
| 2026-10-06 | ENGUENT JEAN-PIERRE | Officer | 賣出 @ 2.46 | 35,000 | 85,936 |
| 2026-11-03 | ENGUENT JEAN-PIERRE | Officer | 賣出 @ 1.38 | 35,000 | 48,328 |
| 2026-11-13 | MOREIRA CARLOS CREUS | CEO | 選擇權行使 @ $0.01 | 1,606,226 | 16,062 |
| 2026-11-16 | O'HARA JOHN CHARLES | CFO | 選擇權行使 @ $0.01 | 160,624 | 1,606 |

觀察：
- 賣出集中在 Enguent（Officer）的定期小額賣出，2026-11-03 價位 1.38 美元，明顯低於 6 月的 3.5 美元區間。
- CEO 與 CFO 最後一筆公開市場賣出在 2026-06-05，之後未見公開市場交易，只有 11 月的選擇權行使。
- 2026-11-13 CEO 行使約 160 萬股（行權價 $0.01），是本期最大的單一內部人交易。快取中無後續出售紀錄，需等 Form 4 確認是否持有。
- 2026-04 至 2026-05 期間 CFO 有多筆賣出，價位 2.08–3.06 美元。

## Ownership shifts
- 機構持股：約 7.56%（institutionsPercentHeld），機構家數 119；內部人持股約 3.79%。
- 最新申報期為 2026-09-30，股數變化混雜：
  - 增加：Susquehanna International 2.70M 股（佔 1.41%，季增 +91.7%）、Millennium Management（+11.1%）、Jane Street（+1.0%）。
  - 減少：HRT Financial（-62.5%，剩 0.42M 股）、Two Sigma（-23.0%，0.85M 股）、UBS（-11.6%）、Kessler（-9.2%）。
- 機構持股比例低、進出頻繁，無一致的集中化或去集中化趨勢。

## Net sentiment score
- 分析師：偏多，但只有 2 家，信心低。
- 內部人：偏空，6 個月無公開市場買入、有持續小額賣出，CEO/CFO 在 6 月後無公開市場交易；11 月的大額行權不等於買進。
- 機構：中性，淨增減互相抵消。
- 散戶：無法判定（DATA_UNAVAILABLE / unknown）。最新可得讀數已過期。

Composite: **偏空（bearish-leaning），信心低**。理由是內部人持續賣出與價格明顯下跌，分析師樣本過少，散戶端沒有當期資料。

Divergence flag: **無法判定**。分析師（偏多）與內部人（偏空）方向不同，但散戶當期資料缺失，無法確認散戶是否與分析師反向。

## 資料缺口與限制
- Reddit、StockTwits 即時資料無法取得（沙盒封鎖）。
- 分析師只有 2 家，無升降評與目標價歷史。
- 內部人 Form 4 行權後的後續處分未知。
- 機構持股為 2026-09-30 申報，較舊。

SENTIMENT REPORT COMPLETE
