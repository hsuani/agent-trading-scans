# Sentiment — 8046.TW 南電 (Nan Ya PCB) as of 2026-12-10

資料來源狀態：Yahoo 即時來源不可用，analyst / insider / holders 皆取自 prices/yf/ 快取（_refreshed_at 2026-12-09）。Reddit、StockTwits、PTT 直接貼文無法取得，零售情緒以 WebSearch 新聞與媒體報導作代理指標，信心較低。

## Analyst consensus

rec_summary（快取，當前月）：strongBuy 3 / buy 10 / hold 1 / sell 0 / strongSell 0，共 14 家，買方佔 93%（13 of 14 偏多，賣方 0）。yfinance recommendationMean 1.36（strong_buy 區間）。

| 項目 | 數值 | 單位 / 備註 |
|---|---|---|
| 目標價 mean | 1,733.9 | TWD（快取） |
| 目標價 high / low | 2,700 / 1,100 | TWD（快取） |
| 收盤價（快取最後一根 2026-12-09） | 649 | TWD |
| 目標價 mean 相對現價 | 約 +167% | 由快取數字推算 |
| 52 週高 / 低 | 1,560 / 232 | TWD |

Recent moves：近四個月 rec_summary 幾乎不變（3/10/1/0/0），快取沒有逐筆升降評等紀錄（recommendations 僅有彙總計數），無法確認近期 upgrade / downgrade。

資料一致性警示：
- 快取 targetMeanPrice 1,734 與 WebSearch 找到的較舊頁面（平均目標約 886 TWD）差距極大，目標價很可能是過時數字，不應直接當作當前共識價位。
- 快取 forwardPE 約 12.1 與 trailingPE 約 52 的落差，與近期 EPS 水準不一致，視為未校正數字，不納入判斷。
- 快取 earnings_dates 顯示最近一季（2026-11-05）Reported EPS 5.1 vs 估計 5.57，Surprise -8.39%。以 EPS 5.1 × 646,165,487 股 ≈ 32.9 億 TWD 淨利作粗略檢核，與 Q3 營收 163.78 億 TWD（WebSearch）對照，淨利率約 20%，量級合理。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：DATA_UNAVAILABLE（egress 封鎖）。
- StockTwits：DATA_UNAVAILABLE（egress 封鎖）。
- PTT 股市版：WebSearch 未回傳任何 PTT 貼文，無法評估。
- X / 新聞代理指標：WebSearch 以中文新聞為主，未找到可引用的散戶貼文。
- 緩衝量能（代理）：快取日線顯示 11 月底至 12 月初成交量明顯放大（12/1 約 2,280 萬股、12/2 約 2,505 萬股、12/3 約 1,639 萬股，對比 11/24 僅約 42 萬股），12/7 量縮至約 743 萬股，12/8 回升至約 1,155 萬股（12/9 快取量為 0，疑為未完整資料，不採計）。量能屬於高於平時的關注度，但無法拆出散戶比例。
- 價格行為（代理）：12/1 盤中漲停 821 TWD，12/2 高點 826 TWD，之後連續回落，12/9 收 649 TWD，較 12/1 收盤 792 跌約 18%，較 12/2 盤中高點跌約 21%。媒體報導 1.5 個月修正幅度接近 64%。

Themes（媒體敘事，非散戶直接發言）：
1. ABF 供需：外資提醒 2026 下半年 ABF 仍可能供過於求，但會逐步緩解。
2. 基本面轉強：Q3 營收 163.78 億 TWD、年增 49.34%，毛利率 29.31%；11 月營收 66.88 億 TWD、年增 89.2%。
3. 成長題材：樹林廠 AMD 伺服器 CPU 認證，被視為 2027 年潛在動能；昆山廠 ABF 載板產能若加速開出，有調升空間。
4. 淡季風險：PCB 業務受淡季影響，法人預估季減約 2 成。
5. 板塊連動：ABF 載板四雄（欣興、南電、景碩、臻鼎-KY）同步重挫，媒體解讀為 AI 高成長預期重新定價，而非單一公司基本面轉弱。

注意：部分 WebSearch 結果日期混雜（如標示 12 月營收 39.24 億 TWD 的報導與 11 月營收 66.88 億 TWD 不一致，疑為不同年度文章），本報告不採用該 39.24 億數字。

零售情緒傾向：無直接貼文樣本，無法判定。依價格行為與媒體語氣推論為「偏空整理、基本面仍正面」，信心低。

## Insider activity

Net 6mo：DATA_UNAVAILABLE。Yahoo insider 快取回傳空陣列（[]），但台股內部人申報主要走 TWSE / MOPS，Yahoo 空值不能推論為零交易。本報告不以 0 計入淨買賣。
Notable：無可引用的 CEO / CFO 交易資料。

## Ownership shifts

- insidersPercentHeld：61.14%（快取，內部人持股集中度高，多數為控股結構）
- institutionsPercentHeld：16.01%；institutionsFloatPercentHeld：41.21%
- institutionsCount：143 家
- inst_holders 快取為空，無法計算季度趨勢。目前只有單一時點快照，持股變化方向 DATA_UNAVAILABLE。

## Net sentiment score

Composite：**中性偏多（信心：中低）**
- 分析師面：偏多（14 家中 13 家買進方向、0 家賣出；但目標價數字需打折看待）
- 零售 / 媒體面：中性偏空整理（價格自 12/2 高點回落約 21%，媒體聚焦 ABF 供需與板塊重定價；無直接零售貼文可證實）
- 內部人面：DATA_UNAVAILABLE

Divergence flag：**yes（以代理指標判斷）** — 分析師傾向偏多，但近期價格與媒體敘事偏空。這類背離在 ABF 循環股中常見，可能反映分析師目標價滯後，也可能是市場對 AI 題材的情緒降溫。因零售直接樣本缺失，此背離判定信心偏低，建議待 PTT / StockTwits 資料可得後複核。

本報告為情緒資料彙整，不構成交易建議。

SENTIMENT REPORT COMPLETE
