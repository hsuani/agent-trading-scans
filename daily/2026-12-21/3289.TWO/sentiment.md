# Sentiment — 3289.TWO (宜特) as of 2026-12-21

資料可信度低，多項欄位為 DATA_UNAVAILABLE。

## 資料來源狀態

| 來源 | 狀態 |
|---|---|
| yf rec_summary | DATA_UNAVAILABLE（回傳空陣列，Yahoo 連線遭 proxy 403） |
| yf recommendations | DATA_UNAVAILABLE（回傳空陣列） |
| yf insider | DATA_UNAVAILABLE（回傳空陣列） |
| yf major_holders | 有資料（見下方持股表） |
| Reddit r/stocks | DATA_UNAVAILABLE（www.reddit.com 無法存取） |
| Reddit r/wallstreetbets | 未查詢（同一網域，預期同樣失敗） |
| StockTwits | DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需由使用者於 session 網路設定放行） |
| WebSearch（新聞與網站聚合） | 可用，但多為 2026 年中至 9 月資料，未找到 2026-12 當月評等 |

## Analyst consensus

0 buy / 0 hold / 0 sell（yf 無資料，DATA_UNAVAILABLE）。
WebSearch 的投資網站快照顯示 1 位分析師、1 買入、0 持有、0 賣出，12 個月平均目標價 205.00（約 +41%）。此快照日期不明，很可能是 2026 年中而非 12 月，且僅 1 人參與，不足以代表共識，**分析師共識 % 無法計算**。
Recent moves: DATA_UNAVAILABLE。未找到 2026-12 內的評等升降級或目標價變動。
媒體轉述法人看法：全年營收有機會挑戰 50 億元，EPS 回到 6 元以上。此為二手轉述，無發布日期與券商出處，不計入評等。

## Retail social

- **Reddit**: DATA_UNAVAILABLE。無法取得 r/stocks 或 r/wallstreetbets 的 3289 相關貼文，無法估計聲量或語氣。
- **StockTwits / X**: StockTwits DATA_UNAVAILABLE。X 未查詢。
- **中文社群（histock 個股討論區）**: 搜尋結果摘要顯示討論多為技術面，例如詢問周 K 高點 53.6 元能否突破、壓力與支撐位在哪。摘要無法提供完整文章，無法量化情緒。
- **Retail buzz volume**: DATA_UNAVAILABLE（無可比對的提及次數）。
- **Themes（來自媒體報導，非散戶原文）**: AI 驗證、矽光子與先進制程材料分析需求升溫；法說釋出 2026 年營運展望後資金回流。
- **Retail tilt**: 無法判定。以技術面提問為主，多屬中性偏觀望，信心低。

## Fundamental context（TWD 億）

| 指標 | 數值 | 來源與註記 |
|---|---|---|
| 2026 年 11 月營收 | 4.31 億 TWD | 年增 +7.5%（WebSearch，nStock 轉述） |
| 2026 年累計 1–11 月營收 | 41.89 億 TWD | 年減 -4.9%（同上） |
| 2026 年 8 月營收 | 3.71 億 TWD | 月減 -7.33%、年減 -7.9%（同上） |
| 去年 EPS | 4.81 TWD | 年減 26%，原因為提前投入設備研發與現金增資稀釋（MONEY WEEKLY 報導） |
| 股價參考 | 約 131–165 TWD | 不同頁面日期不一，無法拼成連續走勢；最近可見值約 132 TWD（2026-09 附近） |

核對：11 月月營收 4.31 億 × 12 ≈ 51.7 億，與「全年挑戰 50 億」的法人說法相符。但 1–11 月累計 41.89 億 ÷ 11 ≈ 3.81 億/月，與上述月營收互相印證，數字可用，唯來源為二手轉述。
市值：DATA_UNAVAILABLE（未取得流通股數，無法以 TWD 億換算）。

## Insider activity

Net 6mo: DATA_UNAVAILABLE（yf insider 回傳空陣列，無法區分 CEO/CFO 與其他人員的買賣）。
內部人持股比例：17.55%（yf major_holders，`insidersPercentHeld`）。此為持股比例，不是交易資料，無法判斷近 6 個月方向。

## Ownership shifts

- insidersPercentHeld: 17.55%
- institutionsPercentHeld: 2.77%
- institutionsFloatPercentHeld: 3.35%
- institutionsCount: 6

法人持股僅 2.77%，對台股個股偏低，疑為 yfinance 對 .TWO 標的覆蓋不全，不宜直接解讀為法人極低持股。**法人持股趨勢（增減）DATA_UNAVAILABLE**，只有單一時點快照，無歷史比較。

## Net sentiment score

- **Composite: neutral（信心：低）**
- 理由：分析師面無有效樣本，散戶面無 Reddit、StockTwits 原文，內部人交易資料缺失。可用訊號只有基本面的營收年減與 EPS 下滑，與媒體「營運展望回溫」的敘述並存，兩者相抵。
- **Divergence flag: 無法判定**。缺少有效的分析師分布，無法與散戶語氣比較。

## 限制與後續

1. 需放行 `query2.finance.yahoo.com`、`fc.yahoo.com`、`guce.yahoo.com` 與 `api.stocktwits.com`，`pipeline/tools/yf` 才能回傳評等與內部人資料。
2. 需放行 `www.reddit.com` 才能取得 Reddit 原文。
3. 建議由券商研究報告或 MOPS 內部人申報頁面補足 2026-12 當月評等與內部人交易。
4. 本報告不含交易建議。

SENTIMENT REPORT COMPLETE
