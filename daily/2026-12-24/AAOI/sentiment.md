# Sentiment — AAOI (Applied Optoelectronics) as of 2026-12-24

資料品質提示: Reddit 與 StockTwits 直接抓取均被擋 (Reddit 無法連線, api.stocktwits.com 無法解析), 社群面只能依搜尋摘要, 且多數摘要日期落在 2026-03 至 2026-06, 缺乏 12 月的社群資料。yf 的 Yahoo 端點在本次執行中連線失敗, 但 recommendations / rec_summary / insider / major_holders 仍回傳資料。分析師目標價各來源互相衝突, 以下以日期與來源標明。

## Analyst consensus
5 buy (其中 strong buy 3) / 2 hold / 0 sell (rec_summary, period 0m)。
趨勢: 一個月前為 4 buy / 2 hold, 兩個月前為 3 buy / 3 hold, 評等有小幅上移但樣本僅 7 家, 變動不大。

近期動作 (搜尋摘要, 年份未全部確認):
- Piper Sandler 首次評等 Overweight, 目標價 $45, 摘要所載日期為 12/15 (股價約 $30.43, 當日下跌約 8%)。
- B. Riley 目標價由 $92 下修至 $45, 維持 Neutral (年份未確認)。
- Rosenblatt (Mike Genovese) 維持 Buy。目標價來源不一致: 8 月 Benzinga 快照為 $220, 另一篇摘要為 $115, 需以即時來源確認。
- Needham 維持 Buy, 目標價由 $220 下修至 $190 (8 月 7 日快照)。
- 10/21 一篇文章引述平均目標價 $160, 當時股價 $76.74。Investing.com 約 $102、MarketScreener 約 $109 (日期不明)。

解讀: 分析師目標價普遍高於 12 月股價 (約 $30 至 $36), 評等仍偏多, 但目標價本身多次下修或仍停留在 8 至 10 月的價位水準, 與近期股價落差大。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法抓取, 搜尋也未回傳近期 AAOI 討論串。無法判定語氣。
- StockTwits / X: StockTwits 直接 API 無法連線。搜尋摘要顯示 3 月至 6 月的 StockTwits 新聞偏多 (連續上漲、hyperscaler 訂單約 $124M、Serenity 在 $28 附近加碼的說法), 反映當時散戶偏多。Citron Research 有空方論點 (估值接近 Nvidia 等級獲利, 但毛利明顯較低)。12 月的社群聲量無資料。
- 聲量 (定性): 無法量化 12 月聲量。從新聞數量推測, 2 至 6 月討論度高, 12 月可見的財經報導以下跌與增資為主。
- 語氣: 歷史摘要偏多 (中期); 近期可見的價格與新聞走勢偏空 (下跌 34% 於一個月內, 摘要稱 12/5 前後)。社群近期語氣: 無法判定。

主要主題 (依搜尋摘要):
1. AI 資料中心與 800G / 1.6T 光模組需求, 支持多頭論點。
2. 增資稀釋: 摘要稱公司規劃以 Raymond James 與 Needham 為承銷商, 出售最多 $550M 股票, 約占當時市值 15%。
3. 供應瓶頸: 晶片短缺限制 1.6T 出貨, 電力延遲影響美國擴產。
4. 估值爭議: 空方質疑本益比與毛利率落差, 多方以 2026 年成長與目標價上緣為據。

## Insider activity
Net 6mo (2026-06-24 至 2026-12-24, 14 筆): 買入 $0M, 賣出 $8.15M (USD)。
非現金交易 (不計入金額): 董事 Richard B. Black 的贈與 (11/20, 9/15), CEO Lin Chih-Hsiang Thompson 的股票獎勵 (7/31, 9,251 股)。

Notable:
- CFO Stefan J. Murry: 6 月後共 6 筆賣出 (7/10 至 12/10), 每筆 4,000 股, 成交價由 $122.09 降至 $36.87, 為最頻繁的賣方。
- Officer Shu-Hua Joshua Yeh: 4 筆賣出 (7/21 至 10/5), 累計約 $2.1M。
- Officer Hung-Lun Fred Chang: 9/8 賣出 32,172 股, 價格 $110.21, 金額約 $3.55M, 為window內單筆最大。

解讀: 6 個月內無公開市場買入, 全部為賣出或贈與/獎勵。賣出價格由 $100 以上降到 $37 左右, 內部人在高檔賣出後股價大幅回落, 此為偏空訊號, 但注意: 部分賣出可能屬於預定交易計畫 (10b5-1), 資料中未標示。

## Ownership shifts
- 內部人持股: 8.9%
- 機構持股: 66.4% (流通股中 72.9%), 機構數量 639 家
- 趨勢: 僅有單一快照, 無法判定機構集中度的變化方向。

## Net sentiment score
Composite: **neutral 偏空 (confidence: 低至中)**

依據:
- 分析師面: 偏多 (5 buy / 2 hold / 0 sell), 信心中等 (樣本 7 家, 目標價差異大)。
- 內部人面: 偏空 (0 買入, $8.15M 賣出, CFO 持續出售), 信心中等。
- 散戶面: 無近期可靠資料, 歷史摘要偏多, 近期價格與新聞偏空, 信心低。
- 價格與事件面: 一個月內跌約 34%, 增資計畫使稀釋風險升高。

Divergence flag: **無法判定 (資料不足)**。分析師偏多與內部人偏空方向相反, 但這屬於分析師與內部人之間的分歧, 並非題目指定的散戶與分析師分歧。散戶近期語氣缺乏可靠資料, 無法確認是否與分析師相反。建議在有 Reddit 或 StockTwits 可連線的環境下, 補抓 12 月的社群樣本後再判定。

SENTIMENT REPORT COMPLETE
