# Sentiment — MU as of 2026-12-08

## Analyst consensus
目前 rec_summary（0m）為 8 strongBuy / 36 buy / 5 hold / 0 sell / 0 strongSell，共 49 家；買進側約 44 家（約 90%），賣出側為 0。

單位說明：分析師家數為件數，無金額欄位。

近期變動：
- 2026-12-03 Goldman Sachs 由 Neutral 升評為 Buy（分析師 James Schneider），目標價由 $1,250 下調至 $1,100。理由是 DRAM 供給緊俏延續至 2027，但 2028 年新增產能是價格風險。來源為 WebSearch 報導，未能由 yf 歷史評等表逐筆確認。
- 近三個月 yf 歷史快照：-2m 為 3 hold / 1 strongSell，-1m 與 0m 皆為 5 hold / 0 strongSell。這表示 hold 增加、strongSell 減少，屬於評等結構的微幅調整。
- 目標價平均值：TIKR 報導平均目標約 $1,503。此數字來自第三方，未經 yf 驗證。
- WebSearch 找到的 Bank of America、Wolfe Research、Lynx 等評等資料為 2025 年日期，已排除於本報告之外。
- 本期未找到 2026 年 12 月的降評紀錄。
- 注意：0m 與 -1m 的 rec_summary 計數完全相同，可能代表快取快照未包含 12/3 的 Goldman 升評。因此 hold 數量可能偏高，需以即時資料確認。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 為本沙盒已知封鎖的來源，本次未重試。
- StockTwits / X（WebSearch 結果）：
  - 最近有日期的 StockTwits 讀數為 2026-09-30，情緒由 bullish 升至 extremely bullish，時間點在創紀錄營收季之後。
  - StockTwits 符號頁快照顯示「Bearish Sentiment」，但該頁日期標為 9/30，無法確認是否為 12 月數值。
  - 2026 年初至七月的情緒曾在 bearish、extremely bullish、neutral 之間擺動。
  - 12 月的報導標題包括「Retail Traders Aren't Buying The Hype Yet」，但其日期無法確認。
  - 結論：12 月的散戶情緒讀數無法取得，不能定論。
- 聲量（buzz volume）：無可靠的提及次數資料，無法與平時比較，記為 DATA_UNAVAILABLE。
- 散戶傾向：無 12 月可信讀數，暫記為 mixed（混合），信心低。
- 主要話題（由 WebSearch 報導歸納）：
  1. DRAM 供給緊俏延續到 2027 與 2028 年產能風險。
  2. 股價自 6 月高點（約 $1,214）大幅回落，12 月初報導價位約 $720–770 區間。來源之間的價格數字有出入，需以即時報價為準。
  3. 財報日期：多數報導為 12/17（FQ1）；StockTwits 頁面另列 12/23，兩者衝突，待確認。
  4. CEO Mehrotra 在 12/1 UBS 會議表示 2027–2028 記憶體供需將比 2026 更緊。

## Insider activity
Net 6mo（2026-06-08 至 2026-12-08）：$0.00M 買進，約 $207.8M 賣出（由 yf insider 逐筆加總，以 Value 欄位計算）。沒有任何公開市場買進紀錄。

Notable：
- Sanjay Mehrotra（CEO）：6/26 約 $46.3M、7/24 約 $37.3M、8/21 約 $38.8M 賣出，合計約 $122M，為最大賣方。
- April S. Arnzen（Officer）：7/1 賣出 40,000 股，約 $43.4M。
- Scott J. DeBoer（President）：10/16 賣出 28,544 股，約 $25.7M。
- Sumit Sadana（Officer）：8/18 賣出 15,000 股，約 $14.0M。
- 董事（Lynn Dugle、Alexis Bjorlin、Scott Allen 等）有小額賣出與獎勵或贈與紀錄，金額小。
- 賣出價格區間約 $900–1,190，高於目前報導的 12 月價位。
- 內部人士持股比例 0.24%，持股集中度低，內部人士賣出的實際佔比影響有限。
- 這些交易是否屬於 10b5-1 計畫無法由本工具確認，報告不推論動機。

## Ownership shifts
- 機構持股比例：70.5%（institutionsPercentHeld 0.705）；float 比例 70.7%。
- 機構家數：5,186。
- 單一快照，無歷史序列，無法判斷趨勢，標為 趨勢未知。

## Net sentiment score
Composite：neutral 偏 bullish（信心：低）

依據：
- 分析師面（權重高）：偏 bullish。44/49 買進，零賣出，Goldman 近期升評。
- 內部人面：偏 bearish 訊號。6 個月約 $208M 賣出，零買進，主要為 CEO 與 Officer。
- 散戶面：無可靠 12 月資料，標為 unknown。
- 兩者相抵後，整體判定為 neutral 偏 bullish，但因為散戶資料缺失與價格來源衝突，信心低。

Divergence flag：無法判定（資料不足）。
- 若散戶為偏空（依 StockTwits symbol 頁快照），則與分析師偏多相反，屬於訊號分歧。
- 但該快照日期不明，故此旗標不成立，需要 12 月實際讀數後再判斷。
- 內部人賣出與分析師偏多同時存在，這本身是值得注意的分歧，但不等同於散戶與分析師的分歧。

資料缺口與後續待確認事項：
1. 12/17（或 12/23）財報日期與 FQ1 結果。
2. 12 月 StockTwits 與 Reddit 實際讀數。
3. Goldman 升評後 rec_summary 的即時更新。
4. 價格來源之間的出入（12/2 收盤 $719.51 與 12/3 $761–769）。

本報告不提供交易建議。

SENTIMENT REPORT COMPLETE
