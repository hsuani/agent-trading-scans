# Sentiment — MP as of 2026-12-25

資料限制: Yahoo 相關端點 (query2 / guce / fc) 於本次執行被 proxy 403 阻擋, Reddit / StockTwits 主機不可達。以下 insider 資料為 yf 回傳空陣列 `[]`, 因網路阻擋而無法確認是否真為零交易, 不可解讀為「無內部人交易」。Reddit / StockTwits 內容改以 WebSearch 聚合頁摘要替代, 屬二手快照, 時間戳不明。2026-12-25 之後的資料一律視為未知。

## Analyst consensus

18 buy (5 strong buy + 13 buy) / 1 hold / 0 sell (yf rec_summary, 0m 期)。

- 評級分布: 近 4 個月期間 sell 始終為 0。hold 在 -2m 期為 1, -1m 與 0m 期為 0, 代表一家 hold 已轉為 buy 或退出, 方向為上調。
- 近期目標價異動 (WebSearch, 非 yf 原始資料):
  - Morgan Stanley (12/10): 維持 Overweight, 目標價由 $66 下調至 $58 (當時收盤約 $36.29)。
  - D.A. Davidson (12/11): 重申 Buy, 目標價 $65。
  - 12 月期間未搜得任何升評或降評紀錄。
- 不採信來源: TipRanks 顯示共識目標價約 $1,355 (明顯資料錯誤); Simply Wall St 約 $80 為 6 月資料, 已過期。
- 價格基準不一致: 不同來源提到 $33.17、「低於 $35」、12/10 收盤 $36.29。本報告未能以 yf 價格驗證, 標示為價格待核。

## Retail social

- Reddit (WebSearch 聚合頁, 非直接抓取): AltIndex 估計約 5 則/日的提及量, 較近期均值高約 163%, 情緒分數 80/100 (標示為 bullish)。未能取得 r/wallstreetbets 或 r/stocks 的 12 月個別 thread, 無法列出代表性貼文。判斷: 偏多, 來源信心低。
- StockTwits / X: 
  - StockTwits 摘要稱情緒由 3 個月前的 bearish 轉為 bullish。直接串流 API 未能取得。
  - LunarCrush 聚合 24h 社群情緒約 87% 正面 (跨平台混合, 非 Reddit 單一來源), 貼文數約 401, 創作者約 250。
  - 與此相反, Motley Fool (12/22) 稱近幾個月投資人情緒對稀土公司轉向負面, 但當日股價上漲。
- 提及量相對: 屬於 spike 型態 (較近期均值高), 絕對量仍低於大型科技股, 屬中等偏低。
- Themes:
  - 中國稀土報復的押注: 12/22 股價上漲 7%, 交易者押注中國可能以稀土出口限制反擊。
  - 華府政策搖擺: 12 月跌幅被歸因於中美貿易緊張緩和, 以及政策方向不確定。
  - CEO 敘事: 「warp speed」打破中國稀土壟斷, 在散戶圈被引用。
  - 估值與回撤: 相對 2026 年 5 月高點回落約 57%, 過去一年約 -41%, 常被用作「便宜」或「接刀」的論點。
  - 分析師目標價落差: 散戶與分析師目標價差距被拿來爭論 (例如 D.A. Davidson 目標價隱含 65x 2028 EPS 的質疑)。

## Insider activity

Net 6mo (2026-06-25 至 2026-12-25): DATA_UNAVAILABLE。yf insider 回傳空陣列, 且網路受限, 無法確認。

聚合網站 (非 SEC 原始資料) 顯示的歷史數字, 時間窗互相不一致, 僅供參考:
- 12 個月至 2026-10-26: 內部人公開市場賣出約 $146.8M, 共 14 筆申報。
- 12 個月至 2026-12-10: 內部人公開市場賣出約 $105.6M, 共 11 筆申報。
- 2025-11 至 2026-06 期間, CEO / Chairman James Litinsky 賣出約 2,118,578 股 (約 $137.2M), 其中約 $38.5M 依 10b5-1 計畫。
- 單筆可查紀錄: 2026-04-17 約 300,000 股 (約 $19.2M); 2026-05 下旬多筆合計 400,000 股, 價格在 $60 中段; 2026-06-03 約 185,167 股 (信託帳戶)。
- 買方: 一則聚合資料提到 COO 買入約 $1.5M, 另一則稱 12 個月內 3 位內部人買入 $5.1M。兩者互相矛盾, 未能查證個別買方。
- 最新可找到的 Form 4 為 2026 年 6 月, 6 個月窗內的 7–12 月交易未能確認。

Notable: James Litinsky (CEO / Chairman), 反覆賣出, 多筆為 10b5-1 計畫。淨方向偏賣, 但因窗口與數字不一致, 不作精確量化。

## Ownership shifts

- insidersPercentHeld: 19.67%
- institutionsPercentHeld: 79.42%
- institutionsFloatPercentHeld: 98.87%
- institutionsCount: 966
- 機構持股趨勢 (季度變化): DATA_UNAVAILABLE。本次僅有單一時點快照, 無法判斷增減。

## Net sentiment score

Composite: **偏多 (bullish), 信心低 (low)**。
- 分析師面偏多, 18 buy / 0 sell, 且 hold 轉 buy。目標價仍高於股價, 但 12 月內 MS 下修目標。
- 散戶面 (聚合來源) 偏多, 但來源品質低, 時間戳不明, 且 Motley Fool 指出近幾個月情緒轉負。
- 內部人面偏空: CEO 持續減持, 多筆為 10b5-1 計畫, 6 個月窗數據缺失。

Divergence flag: **否** (散戶與分析師方向同為偏多)。
但需注意: 內部人賣出方向與分析師及散戶偏多方向相反, 此為獨立的警示訊號, 不構成散戶與分析師背離。

待補資料 (DATA_UNAVAILABLE 清單):
- Reddit 個別 thread 及 r/wallstreetbets 直接取樣
- StockTwits 串流原始資料
- 6 個月內部人交易明細 (需 SEC EDGAR Form 4 直接查詢)
- 機構持股季度變化
- 價格基準 (與 yf 價格對照)

SENTIMENT REPORT COMPLETE
