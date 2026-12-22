# Sentiment — AAOI (Applied Optoelectronics) as of 2026-12-23

資料說明: yf 工具回傳 Yahoo 端 cookie/crumb 取得失敗 (proxy 403)，但評級與內部人交易資料仍有回傳，視為可用。Reddit 與 StockTwits 直接頁面未能取得，零星社群訊號來自 WebSearch 的二手摘要，日期多不明確，可信度低。

## Analyst consensus
目前 7 家: 5 buy (strongBuy 3 + buy 2) / 2 hold / 0 sell。
- 一個月前 (-1m): 4 buy / 2 hold / 0 sell
- 兩個月前 (-2m): 3 buy / 3 hold / 0 sell
- 買進端家數近兩個月增加 2 家，持有端減少 1 家，無賣出評級。
- 近期動向 (WebSearch 摘要，需以券商原始公告再確認):
  - Rosenblatt 於 12/11 維持 Buy，目標價 $115 (工廠參訪後)。
  - Piper Sandler 於 12/15 首次評等 Overweight，目標價 $45。
  - 二手資料提到 Needham 於 2026-08-07 將目標價下調至 $190 (較舊，僅供背景)。
- 注意: yf 的 `recommendations` 指令回傳內容與 `rec_summary` 相同，只有期間彙總計數，沒有逐家券商的升降評等紀錄，因此無法列出個別升降級日期。
- 價格與目標價落差大: 股價約 $30 附近，遠低於多數目標價 (WebSearch 摘要提到平均目標價自 8 月高點 $163 降至約 $109)。二手來源的目標價數字彼此差異大，僅供參考。

## Retail social
- Reddit: r/wallstreetbets 與 r/stocks 的 AAOI 搜尋在 WebSearch 中無直接結果，未能取得討論串樣本與多空傾向。 (soft-fail)
- StockTwits / X: StockTwits 直接串流未取得 (WebSearch 無法讀取)。二手摘要顯示:
  - 一則 StockTwits 相關報導稱散戶情緒曾由 bearish 轉 bullish，但日期不明。
  - AltIndex 綜合論壇情緒分數 81/100，頁面未標示時間點，只能作粗略參考。
  - 社群分歧: 多方聚焦 AI 光收發模組需求與 hyperscaler 擴產，空方聚焦稀釋與近期大跌。
- 聲量 (qualitative): 二手摘要描述討論量「高」，但無法與歷史基準比較，無法量化提及次數。
- 主要論點 (themes):
  1. AI 資料中心光通訊需求 (bullish 主軸)
  2. 股權稀釋: 11/17 公告與 Raymond James、Needham 簽訂最多 $550M 的股票銷售協議 (bearish 主軸)
  3. 股價大幅回落: 相對 5 月高點約下跌 85%，12 月單月約 -34% 至 -39% (bearish 主軸)
  4. Piper Sandler 與 Rosenblatt 的高目標價是否可信 (分歧)
- 樣本引言: 無可靠可引用的原始貼文，不編造引言。
- 零售傾向: 無法可靠判定，暫列為「分歧，偏空的價格面與偏多的故事面並存」。

## Insider activity
資料窗口: 2026-06-23 至 2026-12-23 (6 個月)。
Net 6mo: $0.00M 買進 / $8.15M 賣出 (USD M，以交易價 × 股數計算，已核對)。

| 內部人 | 職稱 | 窗口內賣出 (USD M) | 筆數與股數 | 備註 |
|---|---|---|---|---|
| MURRY STEFAN J | CFO | 2.24 | 6 筆，各 4,000 股 (7/10, 8/10, 9/10, 10/12, 11/10, 12/10) | 每月約 10 日固定股數，疑似 10b5-1 定期計畫 (推斷，未經確認) |
| CHANG HUNG-LUN FRED | Officer | 3.55 | 1 筆，32,172 股 (9/8，$110.21) | 單筆金額最大 |
| YEH SHU-HUA JOSHUA | Officer | 2.36 | 4 筆 (7/21, 8/4, 8/18, 10/5) | 分批賣出 |
| LIN CHIH-HSIANG THOMPSON | CEO | 0.00 | 窗口內無公開市場賣出 | 7/31 有股票獎勵 9,251 股 (非市場交易) |
| BLACK RICHARD B | Director | 0.00 | 窗口內無賣出 | 11/20 與 9/15 有贈與 (1,000 與 2,200 股，無現金價值) |

- 驗算: CFO 6 筆合計 $2.24M，CHANG $3.55M，YEH $2.36M，合計 $8.15M，與總數吻合。個別一筆核對: 4,000 股 × $36.87 = $147,480，與工具回報值一致。
- 窗口外背景: 2026-06-17 CHANG 賣出 40,329 股 (約 $6.88M)、2026-06-12 多名高層大量賣出 (約 $166.53/股，CEO 59,000 股) 不在窗口內，但顯示高層在 6 月高點附近集中減持。
- 窗口外買進: 最後一次公開市場買進為 2025-08-13 至 08-14 (CEO、董事 Lin Che-Wei、William Yeh、Chen Min-Chu 等)，價格約 $21–23。窗口內 0 筆買進。
- 解讀: 窗口內全數為賣出，無買進，就內部人訊號而言偏空。CFO 的固定月度賣出較可能是計畫性減持，參考價值低於 CEO 或大額非定期賣出。

## Ownership shifts
- yf 快照 (無時間序列): 內部人持股 9.10%；機構持股 69.97%；機構佔流通股 76.97%；機構家數 640 (yf 口徑)。
- HoldingsIntel 2026-09-30 口徑: 202 家機構持有。Q3 2026 新增或建倉 127 家，減碼或出清 100 家，淨人數略偏增加。
- 前十大持有 (HoldingsIntel): BlackRock 約 $631M、Vanguard Portfolio Management 約 $408M、Vanguard Capital Management 約 $363M。
- BlackRock 持股比例兩個來源分別為 7.01% 與 7.12%，日期不同，屬近似值。
- 機構家數口徑 (640 vs 202) 不一致，原因推測為 yf 與 HoldingsIntel 的計算定義不同，兩者不宜直接比較。
- 結論: 機構集中度高 (約七成)，Q3 人數淨增，但缺乏完整時間序列，無法判定 12 月的機構流向。

## Net sentiment score
- 分析師面: 偏多 (5/7 buy，近兩月 buy 家數增加，無 sell)，但目標價與股價落差大，共識可信度中等。
- 內部人面: 偏空 (6 個月 $8.15M 賣出，0 買進，CEO 窗口內未賣出)。
- 散戶面: 資料不足，二手訊號呈分歧 (AI 故事偏多，稀釋與跌幅偏空)。
- 綜合: **中性 (neutral)**，信心 **低**。原因是分析師偏多與內部人偏空方向相反，散戶面幾乎無可靠資料。

Divergence flag: **是 (分析師與內部人方向相反)**。散戶與分析師的背離無法判定，因 Reddit 與 StockTwits 直接資料缺失。內部人賣出為主要的偏空訊號，但固定金額的 CFO 賣出可能為計畫性交易，解讀需保守。

## 摘要表

| 面向 | 結論 | 方向 | 信心 | 主要依據 |
|---|---|---|---|---|
| Analyst consensus (分析師共識) | 5 buy / 2 hold / 0 sell，近兩月 buy 家數增加 | 偏多 | 中 | yf rec_summary；Rosenblatt Buy $115 (12/11)、Piper Sandler Overweight $45 (12/15) |
| Institutional flow (機構流向) | 機構持股約 70%，Q3 新增 127 家、減碼 100 家，缺乏 12 月資料 | 中性偏多 | 低 | yf major_holders；HoldingsIntel 2026-09-30 |
| Insider flow (內部人交易) | 6 個月 $0 買進、$8.15M 賣出 (USD M)，CEO 窗口內無賣出 | 偏空 | 中 | yf insider，已驗算 |
| Retail sentiment (散戶情緒) | Reddit 與 StockTwits 直接資料缺失，二手訊號分歧 | 分歧 | 低 | WebSearch 二手摘要，日期不明 |
| 綜合 | 中性，分析師與內部人背離 | 中性 | 低 | 見上 |

SENTIMENT REPORT COMPLETE
