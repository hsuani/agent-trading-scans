# Sentiment — 6510.TWO (中華精測) as of 2026-12-06

資料完整度提醒: Reddit 與 StockTwits 本次皆無法取得 (見下方)，零售情緒僅能依據新聞與網頁搜尋的間接資料，信心偏低。

## Analyst consensus
10 buy (含 4 strongBuy) / 0 hold / 0 sell (yfinance rec_summary, 0m 期間)。

近四期結構:
| 期間 | strongBuy | buy | hold | sell | 合計評等數 |
|---|---|---|---|---|---|
| 0m (當期) | 4 | 6 | 0 | 0 | 10 |
| -1m | 4 | 6 | 0 | 0 | 10 |
| -2m | 4 | 6 | 0 | 0 | 10 |
| -3m | 4 | 5 | 0 | 0 | 9 |

- Recent moves: 過去三個月評等數由 9 增至 10，多出一筆 buy，未見 hold 或 sell 轉換; yfinance recommendations 歷史明細與 rec_summary 相同，沒有可辨識的個別升降評等事件。
- 目標價: 工具未提供當期目標價，無法判斷近期調整。網頁來源 (TradingView，約 2026 年初) 列出目標價區間 777 至 2,050 TWD，屬過期資料，不宜當作現行共識。另一篇 2025 年 9 月的投顧報告給予目標價 2,050 TWD，同樣已過期。
- 來源差異: 2026 年初 Investing.com 顯示 3 buy / 3 hold / 0 sell，與目前工具數據的 10 buy / 0 hold 不一致，可能是不同來源與不同時點的統計口徑差異。

## Retail social
- Reddit: 無法取得。r/wallstreetbets 與 r/stocks 的搜尋端點皆回傳 "unable to fetch" 錯誤，視為 soft-fail，未能抽樣任何討論串，因此無法判斷零售傾向。
- StockTwits / X: StockTwits API 因網路政策無法解析 (api.stocktwits.com DNS 失敗)，視為 soft-fail。需在 session 網路設定中允許該網域後才能重試。X 端未有可用的近期貼文。
- 網頁搜尋補充 (非社群，為新聞與資料站): 
  - UDN、Yahoo 台灣、uanalyze 等站台的報導聚焦於 AI 晶片測試需求、HPC 與 AP 客戶、以及新廠擴產與募資計畫，語氣偏正面。
  - 一篇分析文章引用 2025 年 EPS 30.41 元、2026 年首季 EPS 10.43 元，並推算合理價值區間 4,960 至 5,880 元，屬作者估算，非正式目標價。
  - 一篇法人報導預估 2026 年營收 72.6 億元，年增約 50.9%，可視為偏多看法。
  - 另有文章提及 11 月營收季節性回落、年底拉貨與客戶調整等短期變數，偏中性提醒。
  - 上述資料無明確發布日期，部分可能早於 2026-12-06，應視為參考而非即時共識。
- 網頁搜尋取得的股價數字彼此不一致 (例如 2,980 TWD、3,395 TWD、3,465 TWD 歷史高點)，無法在此確認 12 月的現價，因此本報告不引用特定價位作為情緒判斷依據。
- Themes (由網頁來源歸納，非社群抽樣):
  1. AI 晶片與 HPC 測試需求成長 (偏多)
  2. 產能擴充與募資 (中性偏多，視執行而定)
  3. 估值偏高 (P/E 在 Investing.com 的統計約 51.7 倍，對比同業平均約 22.2 倍，屬偏空提醒)
  4. 季節性營收波動 (中性)
- Retail tilt: 無法直接判定。依間接來源推測偏多，信心低。

## Insider activity
Net 6mo: 無資料可計算。yfinance insider 工具回傳空陣列 `[]`，無法確認 6 個月內 CEO / CFO / 其他董監事的買賣金額與方向。
- 注意: 空陣列不等同於「無內部人交易」，可能是台股內部人申報資料未被該工具涵蓋。
- Notable: 無。建議另查台灣公開資訊觀測站的董監事持股申報 (MOPS) 以補足此項。

## Ownership shifts
- 內部人持股 (insidersPercentHeld): 36.82%
- 機構持股 (institutionsPercentHeld): 25.33%
- 機構占流通股比例 (institutionsFloatPercentHeld): 40.10%
- 機構家數 (institutionsCount): 72
- 趨勢: 工具僅提供當期快照，無歷史序列，無法判斷機構是增持或減持。內部人持股比重高，代表股權相對集中。

## Net sentiment score
Composite: **偏多 (bullish)**，信心 **低**。
- 分析師端偏多且一致性高 (10 buy / 0 sell)。
- 零售端資料缺失 (Reddit、StockTwits 皆無法取得)，無法驗證群眾情緒。
- 內部人交易資料缺失，此面向不計入評分。
- 網頁新聞偏多，但多數資料日期偏早，時效性不足。

Divergence flag: **無法判定 (no)**。缺乏可靠的零售情緒資料，無法確認零售傾向是否與分析師相反。若後續取得社群資料，需重新評估。

## Data gaps
- Reddit (r/wallstreetbets、r/stocks): soft-fail，錯誤為 unable to fetch。
- StockTwits: soft-fail，DNS 解析失敗，需網路政策允許 api.stocktwits.com。
- insider: 工具回傳空陣列，無法確認。
- 當期目標價與 12 月股價: 工具與網頁皆未取得最新值。
- 金額單位: 本報告未引用市值或 TWD 金額的換算；營收預估以 億 元表示，來自新聞來源，未經獨立驗證。

SENTIMENT REPORT COMPLETE
