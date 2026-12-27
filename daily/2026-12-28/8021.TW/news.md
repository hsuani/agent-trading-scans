# News — 8021.TW (尖點 Topoint Technology) as of 2026-12-28

> 資料說明:本報告分析時點為 2026-12-27 (系統日期),DATE 為 2026-12-28。依日期紀律,2026-12-27 之後的事件一律視為 DATA_UNAVAILABLE。`pipeline/tools/yf` 因 proxy 回傳 403 (query1/query2.finance.yahoo.com、fc.yahoo.com 被拒) 無法取得 yfinance 新聞清單,本報告改以 WebSearch 補足。`info` 欄位僅取得快取資料 (cached_at 2026-12-27),下列財務數字為快取值,未經交叉驗證。

## Top company-specific headlines (last 14d)
- 2026-12-23 — 尖點 (8021) 盤中急跌,10:20 下跌 21 元,股價跌停報 192.0 元,成交 2,992 張 (鉅亨網 news.cnyes.com/news/id/6702367)。Impact: bearish。原因未在來源中說明;同日 IC 載板、PCB、被動元件族群同步走弱,可能為族群性下跌 (中央社 cna.com.tw 202612230156 提及 AI 晶片出口管制升級及 NVIDIA 遭降評),但報導未點名尖點,屬推論。
- 2026-12-23 — 同一頁面提及 尖點獲納入經濟部「擴大投資台灣」方案 (鉅亨網,同上)。Impact: neutral to bullish,金額與時程未確認,列為待查。
- 2026-12-23 — 旺得富 (時報) 文章稱尖點 12/23 收盤 165.50 元並列為當沖比率過高之注意股。Impact: neutral。來源網址日期為 2025-12-24,與 2026 盤中數據不符,疑為年份錯置,DATA_UNAVAILABLE 不採信。

## Sector macro
- 2026-11 (TrendForce 2026/11/09) — 中國鎢出口管制,推升 AI PCB 鑽針價格約 80%;中國約佔全球鎢產量 79% (USGS 2025)。Impact on PCB 鑽針 (尖點核心業務): bullish 於產品單價與毛利,但增加原料成本與供應鏈風險。
- 2026-11 (Taipei Times 2026/11/12, TrendForce) — 鎢供應緊縮波及台灣、日本、美國、歐洲精煉廠,鑽針價格數倍上漲 (報導用語為 soaring severalfold,與 80% 數字口徑不同,引用時需注意)。Impact: bullish 定價,bearish 成本。
- 2026-12-23 — 美晶片出口管制升級與 NVIDIA 遭降評,AI 概念股與 PCB 族群走弱 (中央社)。Impact on PCB/鑽針: bearish 情緒面。
- 2026 年整體 — 鑽針產值預估年增 29.1% 至 11.1 億美元 (TPCA/ITRI 相關報導,digitimes/iconnect007 等)。Impact: bullish 結構性需求。
- 2026 年整體 — 全球載板產值估 195.1 億美元,年增 32.3% (台灣電路板協會,經 udn 報導)。Impact: bullish 上游 PCB 需求。

## Peer signals
- 欣興 (3037) — 11 月營收 197.5 億元,月增 4.0%、年增 71.1%,創單月新高;法人目標價 1300 元;12 月初載板四雄曾一度全面漲停 (udn.com)。Note: 同屬 AI 伺服器 PCB 供應鏈,基本面強,但與 尖點 12/23 走勢分歧,顯示個股/產業資金輪動。
- 南電 — 11 月營收 66.9 億元 (月增 6%、年增 89%),ABF 產能接近滿載 (udn.com)。Note: 同上。
- 健鼎 (3044) — 富邦投顧買進,目標價 680 元 (chinatimes wantrich 20261209/20261211)。Note: 報導中 11 月營收單位誤植為「元」,應為億元,引用時已更正。
- 鑽針同業 (如 Zhen Ding 相關合作) — 2025-12-02 尖點與臻鼎簽 MOU 進行高精度 PCB 鑽針合作 (itiger),屬舊聞。

## Forward calendar (next 14d)
- 2026-12-31 — 年度結束,年底結帳與 window dressing 可能影響成交量;台股 2026-12-28 至 2027-01-05 區間視為一般交易日 (以 TWSE 行事曆為準)。Expected impact: neutral。
- 2027-01-10 前後 — 台積電與 PCB 上市櫃公司 12 月營收公告 (每月 10 日前),尖點月營收為重要觀察點。Expected impact: 可能影響情緒,方向未知。
- 尖點 Q4 2026 法說與財報 — 依 yfinance 快取 earningsTimestamp 與 2025 年慣例,預計 2027 年 3 月前後,不在 14 日窗口內。Expected impact: 窗口外,不影響本期判讀。
- 2026-12-28 至 2027-01-10 期間之 尖點 專屬重大訊息 (公開資訊觀測站) — 未查得已公告事件。DATA_UNAVAILABLE。

## Data consistency flags (must resolve before downstream use)
- 52 週高點快取值 627.0 TWD 與現價 197 TWD 差距過大 (-68.6%),疑為除權/單位調整或快取錯誤。
- 快取 trailingEps 7.03 與 epsCurrentYear 8.64 與 WebSearch 找到的 Q1 2026 EPS 1.17 TWD 不一致,無法確認。
- 現增 (2026 年 11 月上市) 每股 388 元 (goodinfo 彙整) 與 2026-12 盤中價約 192-197 元不一致,價格口徑需以交易所原始資料確認。
- 快取 freeCashflow 為 -19.5 億 TWD、operatingCashflow 為 4.7 億 TWD,與 ebitda 20.8 億 TWD 方向不一致,待核對。

## 財務快照 (快取值,單位:億 TWD;未交叉驗證)
| 指標 | 數值 | 備註 |
|---|---|---|
| 總營收 (totalRevenue) | 68.4 億 TWD | 6,837,716,992 TWD 換算 |
| 淨利 (netIncomeToCommon) | 10.5 億 TWD | 1,048,499,008 TWD 換算 |
| 市值 (marketCap) | 298.1 億 TWD | 29,811,927,040 TWD 換算 |
| 企業價值 (enterpriseValue) | 289.5 億 TWD | 28,952,762,368 TWD 換算 |
| 總債務 (totalDebt) | 19.9 億 TWD | 1,988,131,968 TWD 換算 |

換算驗算:EPS 7.03 × 流通股 1.513 億股 ≈ 10.6 億 TWD,與淨利 10.5 億 TWD 相符;價 197 × 1.513 億股 ≈ 298 億 TWD,與市值相符。

## Net read
2026-12-23 尖點跌停、盤中報 192 元,為本期最明確的負面價格事件,原因未能由可驗證來源確認,但同日 PCB 與 AI 供應鏈族群同步走弱,族群性因素為主要推論。基本面與產業面的新聞偏多:鎢出口管制推升鑽針價格約 80%、AI 伺服器需求推動鑽針用量增加、同業欣興與南電 11 月營收創高,結構上偏多。但尖點個股近期走勢與同業分歧,且快取財務數據、價格口徑與現增價格之間存在多處矛盾,無法可靠判定基本面變化。綜合來看,本期新聞標題偏空 (價格事件) 與產業面偏多並存,淨傾向為 mixed,幅度中等,且因資料不可驗證程度高,信心偏低。本報告不構成交易建議。

NEWS REPORT COMPLETE
