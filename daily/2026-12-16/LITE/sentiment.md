# Sentiment — LITE (Lumentum Holdings) as of 2026-12-16

## 資料來源與品質
- yf 工具: Yahoo 端點遭 proxy 403 阻擋, `rec_summary` 等數據為快取回退 (cache fallback), 快照日期不明。`insider` 與 `major_holders` 同樣為快取。
- WebSearch: 多數為聚合站摘要, 日期與價格彼此衝突 (詳見各節)。
- Reddit (r/wallstreetbets, r/stocks) 與 StockTwits 未直接抓取 (依指示以 WebSearch 代替), 子版層級資料無法取得。
- 排除: Morgan Stanley 於 12/17 將 PT 調至 $304 的資訊, 日期晚於 12/16, 未納入。

## 重大背景: Marvell 收購案 (2026-11-02 宣布)
- Marvell 以全股票交易收購 LITE, 固定換股比 **4.500 MRVL / 1 LITE**, 隱含企業價值約 $115B。
- 交易須股東與監管核准, 預計 2028 年上半年完成。
- 公告當日 LITE 收盤 $684.40 (跌 18.6%), MRVL 收盤 $171.41 (跌 12.7%)。
- 換算驗證: 4.5 × $171.41 ≈ $771, 較 LITE 收盤 $684.40 約有 10–11% 折價, 與 Motley Fool 報導的 10.6% 一致。
- **數據衝突**: 來源引用的 "$1,132/股、溢價 23.9%" 與 "$883.80、溢價 5.13%" 無法互相對應。$1,132 需要 MRVL 約 $252, 與公告後 MRVL 收盤 $171.41 不符。此處不採用該數字, 僅記錄為待核實。
- 由於 LITE 價格現與 MRVL 股價連動, 分析師評等與 PT 的參考性可能下降 (推論, 非來源明示)。

## Analyst consensus (yf rec_summary, 快取)
當前 (0m) 共 25 家: Strong Buy 3 / Buy 17 / Hold 5 / Sell 0 / Strong Sell 0。買方占比約 80%, 無賣出評等。

| 期間 | Strong Buy | Buy | Hold | Sell | 合計 | 買方占比 |
|---|---|---|---|---|---|---|
| 0m (當前快照) | 3 | 17 | 5 | 0 | 25 | 80% |
| -1m | 3 | 17 | 6 | 0 | 26 | 77% |
| -2m | 5 | 18 | 5 | 0 | 28 | 82% |
| -3m | 5 | 18 | 4 | 0 | 27 | 85% |

近三個月買方評等略減 (-3m 85% → 0m 80%), Hold 由 4 增至 5, 但無降評至 Sell。

近期評等動態 (WebSearch):
- **B. Riley**: Neutral, PT 由 $770 降至 $659 (2026-11-17, 為本次找到的最新一筆有日期動態)。
- **JPMorgan**: Overweight, 早期 12/2026 重申 (Simply Wall St 轉述, 原始來源未核實)。
- **Barclays**: 夏季曾升至 Overweight (PT $1,000), 後被 TipRanks 列為降至 Equal Weight; 兩次動作日期不明。
- **Morgan Stanley**: Equal Weight, PT 由 $900 升至 $1,000 (日期不明)。
- **Raymond James**: 由 Strong Buy 降至 Outperform, PT $145 升至 $220 (日期不明)。$220 明顯低於 Nov 之後的交易價位, 此 PT 可能已過時。
- **MarketBeat (截至 9/4 快照)**: 過去 90 天 3 次降評、1 次升評; PT 區間 $240–$1,400。
- **Benzinga (11/27 快照)**: 18 家中 14 Buy / 4 Hold, 平均 PT $987。但同頁顯示收盤約 $514, 與其他快照矛盾, 可信度低。

## Retail social
- **Reddit**: 未取得 WSB 或 r/stocks 的子版搜尋結果。AltIndex 摘要顯示主要投資子版每日提及數約 0, Reddit 單獨情緒分數 70/100 (中性)。此數據為第三方估算, 未核實。
- **StockTwits / X**: 標題傾向正向, 但與收盤價、日期不一致。例如 "Retail Is Bullish" 之類標題、財報後 "extremely bullish" 的描述; 另有一篇指稱一週內轉為 "bearish"。兩者時間點不清。
- **綜合聲量**: 相對於 LITE 的大型市值與股價漲幅, 零售討論量屬中等偏低 (定性判斷, 無可靠計數)。
- **Retail tilt**: 混合偏多。AltIndex 整合分數 85/100 (偏多) 與 Reddit 單項 70/100 (中性) 有落差。
- **主要主題**:
  1. AI 光學需求與 1.6T 收發模組、OCS 營收目標 (公司指引約 $100M 季度規模, 目標 2026 年 12 月)。
  2. 估值偏高 (Morgan Stanley 提出 "stretched valuations" 警示)。
  3. Marvell 收購的套利空間與股東反應 (媒體報導部分股東反對)。
  4. 超大規模客戶集中度風險。
  5. 內部人持續賣出。

## Insider activity (6 個月: 2026-06-16 至 2026-12-16)
Net 6mo: **$0 buys / $65.4M sells**, 淨賣出 $65.4M, 共 21 筆賣出交易。另有多筆董事與高管的 $0 股票獎勵, 不計入金額。

| 內部人 | 職稱 (資料欄位) | 賣出金額 (M USD) | 期間 |
|---|---|---|---|
| RETORT VINCENT D | Officer | 37.9 | 8/18–8/25, 8/25 單筆 33.0 |
| KIM JAE | General Counsel (另有 CFO 紀錄) | 13.0 | 8/18–8/25, 8/25 單筆 10.2 |
| WUPEN YUEN | Officer | 13.0 | 8/21–9/29 及 11/17–11/25 |
| HURLSTON MICHAEL E. | CEO | 0.8 | 8/27 與 11/17, 各 548 股 |
| LUNDSTROM PAUL R. | Director | 0.6 | 11/18, 1,000 股 |

- 主要賣出集中在 8/18–9/29 (價格約 $825–$988), 以及 11/17–11/25 (價格約 $448–$578)。後者發生於收購公告之後。
- CEO 的 548 股交易規模小、且與 RSU 相關的獎勵日期接近, 可能屬於稅務扣繳式賣出, 但來源未說明, 此為推論。
- Quiver 摘要聲稱 6 個月內有 69 筆內部人交易、全為賣出; 本工具可解析的窗口內為 21 筆, 口徑不同, 以工具數據為準。

## Ownership
- 內部人持股 0.35%; 機構持股 95.3%, 機構數 2,012 家 (單一快照, 無歷史趨勢資料, 無法判斷集中度變化方向)。
- 機構持股比例高, 在收購案背景下, 持股結構可能主要受套利與 MRVL 持倉影響 (推論)。

## Net sentiment score
- **分析師 (偏多)**: 買方占比約 80%, 無賣出評等; 但近期有 B. Riley 降 PT、Barclays 降評等的動作, 且 PT 區間極寬 ($240–$1,400), 可信度不高。
- **散戶 / 零售 (中性偏多、混合)**: 標題與指標偏多, Reddit 單項中性, 時間點不一致。
- **內部人 (偏空)**: 6 個月 $65.4M 淨賣出, 零買入。
- **綜合**: **中性** (信心: 低)。原因為資料多為快取或聚合站、價格與日期衝突、收購案使 LITE 估值錨定於 MRVL。

**Divergence flag: 是**。分析師以買方為主, 但內部人持續淨賣出, 兩者方向相反。零售傾向混合偏多, 與分析師大致同向, 與內部人相反。

## Sources (主要)
- [Zacks / Simply Wall St 摘要 (Dec 2026)](https://simplywall.st/stocks/us/tech/nasdaq-lite/lumentum-holdings/news/the-bull-case-for-lumentum-holdings-lite-could-change-follow-2)
- [Benzinga 分析師評等頁](https://www.benzinga.com/quote/LITE/analyst-ratings)
- [MarketBeat LITE 預測頁](https://www.marketbeat.com/stocks/NASDAQ/LITE/forecast/)
- [Tom's Hardware: Marvell to buy Lumentum](https://www.tomshardware.com/tech-industry/semiconductors/marvell-to-buy-lumentum-in-usd115-billion-all-stock-deal-combined-company-to-supply-scale-up-and-scale-in-optics-for-ai-data-centers)
- [Motley Fool: Why Lumentum stock fell 14.9% today (Nov 2, 2026)](https://www.fool.com/investing/2026/11/02/why-lumentum-stock-fell-14-9-today/)
- [AltIndex LITE Reddit mentions](https://altindex.com/ticker/lite/reddit-mentions)
- [StockTwits LITE 新聞串](https://stocktwits.com/symbol/LITE)

SENTIMENT REPORT COMPLETE
