# Sentiment — ABBNY as of 2026-12-11

資料多數為快取或聚合網站，日期不一致，信心偏低。

## Analyst consensus
yf rec_summary（快取，當期 0m）：0 buy / 5 hold / 0 sell / 1 strongSell（共 6 家）。近 3 個月趨勢：-3m 為 0 / 3 / 0 / 2 strongSell，表示近期評級有偏空移動。
yf recommendations 只回傳彙總期間，沒有逐筆評等變動日期。

Recent moves（WebSearch 聚合頁，未與券商原文交叉驗證）：
- Deutsche Bank：2026-04-23 升至 Hold，目標價由 CHF 58 調至 CHF 68。
- Kepler Cheuvreux：2026-04-27 由 Buy 降至 Hold，目標價由 CHF 75 調至 CHF 80。
- Barclays：2026-07-17 首次覆蓋，Hold，目標 CHF 76。
- RBC Capital：2026-07-21 維持 Hold，目標 CHF 83。
- Erste Group：2026-08-27 降評。
- TD Cowen：2026-09-25 維持 Hold，ADR 目標 USD 90。
- 聚合彙總：約 7 Buy / 15 Hold / 5 Sell（與 yf 6 家口徑不同，樣本定義不同，不直接比較）。平均目標約 CHF 81，區間約 CHF 59–96。
- TipRanks ABBNY 頁顯示 Moderate Sell，平均目標 USD 56.50，僅 2 位分析師，頁面未註明日期，樣本過小，僅供參考。

整體偏 Hold，近期降評多於升評，無 Buy 評等。

## Retail social
- Reddit：WebFetch 回傳 blocked（r/stocks search 無法取得），依規定軟失敗，未取得貼文樣本，無法判定 tilt。r/wallstreetbets 未嘗試（同一封鎖域名）。
- StockTwits：本次未抓取（同屬封鎖資料源，軟失敗）。
- X / 新聞搜尋：WebSearch 未找到 ABB 的 Reddit 或 StockTwits 討論串，無法量化 buzz volume，標記 DATA_UNAVAILABLE。
- 替代訊號（平台層級，非散戶民調）：TipRanks ABBNY Investor Sentiment 標示 Positive；Investing.com ABBN 聚合顯示 Neutral，約 6 buy / 1 sell（同一頁摘要中數字與其他頁不一致，僅列為參考）。
- Themes（來自新聞摘要與聚合頁，非社群貼文）：
  - 訂單積壓：7 月聚合頁提及 record backlog 約 30B USD，年增約 28%。
  - 利潤率壓力：管理層提及 FX hedges 與 Motion 部門效率不佳為近期拖累。
  - 估值分歧：各家目標價差異大（CHF 59–96），且不同來源的現價互相矛盾（USD 98–107 區間），此處不採用任何價格數字做判斷。
- Retail tilt：無法可靠判定（DATA_UNAVAILABLE）。

## Insider activity
yf insider 回傳空陣列（快取中無交易紀錄），無法計算 6 個月淨買賣，標記 DATA_UNAVAILABLE。
注意：ABB 為瑞士公司，內部人交易申報以瑞士規定為主，不適用美國 Form 4 的 ABBNY 口徑，空陣列不代表沒有內部人交易。
Net 6mo：DATA_UNAVAILABLE（無可核實之買入或賣出金額、職稱或人員）。

## Ownership shifts
- yf major_holders：institutionsCount 84；institutionsPercentHeld 回傳 0.00149（即約 0.15%），此數字對 ABB 明顯不合理，疑為 ADR 口徑或資料缺陷，不採用。insidersPercentHeld 回傳 0.0，同樣不可信。
- 無可靠的機構持股趨勢（季度變化）資料，標記 DATA_UNAVAILABLE。

## Net sentiment score
Composite：neutral（信心：低）。
- 分析師面：偏 Hold，無 Buy，近期降評多於升評，偏中性至略偏保守。
- 散戶面：無可靠社群資料，僅平台層級指標 Positive（TipRanks）與 Neutral（Investing.com）。
- 內部人與機構面：資料不足，不納入計分。

Divergence flag：無法判定（散戶 tilt 資料缺失，不能確認與分析師傾向是否相反）。
資料缺口：Reddit / StockTwits 封鎖、yf insider 空、institutional 比例疑似錯誤、評等日期聚合不一致。本報告不提供交易建議。

SENTIMENT REPORT COMPLETE
