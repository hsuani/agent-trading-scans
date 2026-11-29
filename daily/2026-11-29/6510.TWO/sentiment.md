# Sentiment — 6510.TWO (中華精測 Chunghwa Precision Test Tech) as of 2026-11-29

資料可信度提醒: 本次可取得的分析師評等來自 yfinance 快照 (cache, 2026-11-29 刷新), 但評等日期不明。Reddit、StockTwits 依指示未嘗試連線。新聞與法人目標價多數停在 2026 年 1 月至 5 月, 沒有 11 月的最新資料。下列結論應視為「截至資料可得時點」的判讀, 不是 11/29 當日行情。

## Analyst consensus

| 項目 | 數值 | 備註 |
|---|---|---|
| 覆蓋家數 | 10 | rec_summary 0m 快照 |
| Strong Buy | 4 | 佔 40% |
| Buy | 6 | 佔 60% |
| Hold | 0 | 佔 0% |
| Sell / Strong Sell | 0 / 0 | 佔 0% |
| 買進比例 (BUY) | 100% | 樣本僅 10 家, 單家變動即影響 10 個百分點 |

近期變化: 歷史快照顯示 0m 至 -3m 期間, 覆蓋家數維持 9 至 10 家, 一家在 -2m 至 -1m 之間轉為 Buy (由 5 家 Buy 增至 6 家)。未見任何 Hold 或 Sell 評等出現, 也沒有降級紀錄。recommendations 工具只回傳彙總計數, 無個別券商與日期, 無法確認評等變動的券商名稱。

目標價: 工具無目標價欄位。網路資料彼此矛盾, 未能確認單一共識:
- 中信投顧 (2026/4/30 報導): Buy, 合理股價 5,400 元 (TWD)。
- Investing.com 快照: 平均 12 個月目標價 TWD 1,566.4 (高 2,050 / 低 777), 時點不明。
- StockAnalysis 快照 (2026/6/18 前後): 目標價 3,000 至 5,000 (幣別未標示)。
- 2025/8 的本土法人目標價 1,050 元, 與 2026 年數字差距過大, 可能為不同時點或股本基準。

結論: 評等方向一致偏多, 但目標價區間過寬, 不能作為共識價位使用。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): DATA_UNAVAILABLE (依環境限制未連線)。
- StockTwits: DATA_UNAVAILABLE (同上)。
- PTT Stock 板、Dcard: DATA_UNAVAILABLE (搜尋未回傳相關討論串)。
- X / 新聞媒體情緒: 有限度可得。WebSearch 找到的主流財經媒體報導 (UDN、工商時報、Money Weekly 等) 語氣偏正面, 主軸為 AI 與 HPC 測試需求、2026 年第一季獲利創高、三廠擴建。報導中未見明顯負面觀點的散戶引述。
- 聲量 (buzz volume): DATA_UNAVAILABLE, 無可比較的提及次數基準。

Themes (僅來自新聞與媒體, 非散戶社群原文):
- 「AI 與 HPC 測試介面需求」是最主要的敘事。
- 「產能與交期競賽」, 管理層稱市場已由價格競爭轉為產能競爭。
- 「三廠擴建」, 預計 2028 年完工。
- 風險敘事: 股價在 2025 年底至 2026 年初大幅上漲後, 估值與波動受關注; 新產品初期毛利率偏低; 原物料成本壓力。

Retail tilt: 無法直接量測。依媒體與法人報導的語氣, 推定偏多, 信心低。

## Insider activity

Net 6mo: DATA_UNAVAILABLE

insider 與 inst_holders 工具在即時抓取與 cache 中皆回傳空清單 (`[]`)。空清單不等於零交易, 可能是資料源未覆蓋台股內部人申報, 因此不能推論為「無內部人交易」。不得把此處解讀為淨買或淨賣。

## Ownership shifts

Single snapshot (major_holders):
- insidersPercentHeld: 36.82%
- institutionsPercentHeld: 25.70%
- institutionsFloatPercentHeld: 40.68%
- institutionsCount: 72

趨勢: DATA_UNAVAILABLE (僅單一時點快照, 無前後期比較)。法人持股家數 72 家, 但個別機構的增減資料缺漏。

基本面交叉檢核 (來自新聞, 非 yfinance):
- 2025 全年合併營收 48.06 億元 (年增 33.33%)。
- 2026 Q1 獲利 3.42 億元 (年增 54.6%), EPS 10.43 元。
- 以 3.42 億 ÷ 10.43 元 推算流通股數約 3,280 萬股, 與台股正常股本量級相符, 單位換算無誤。
- 2026 年法人預估營收年增 30% 至 40%, 2026 年營收約 72.6 億元 (來源為新聞轉述)。

## Net sentiment score

- 分析師面: 偏多 (10 家中 10 家 Buy, 無 Hold/Sell), 樣本小、時點不明。
- 散戶面: 無法量測 (DATA_UNAVAILABLE)。
- 內部人與法人流向: 內部人資料 DATA_UNAVAILABLE; 法人持股家數與比例僅有單點快照, 無法判斷方向。
- 媒體語氣: 偏多。

Composite: **偏多 (bullish), 信心低 (low)**。主要依據為分析師評等與媒體語氣, 缺乏散戶與內部人資料支撐, 且評等與目標價都可能已過時。

Divergence flag: **無法判定 (N/A)**。散戶語氣未能取得, 無法比較與分析師傾向是否相反。

## Data gaps and caveats

1. Reddit、StockTwits 依環境限制未連線, 不視為零聲量。
2. insider 與 inst_holders 為空清單, 無法確認內部人或法人淨流向。
3. 目標價來源彼此矛盾, 幣別與時點不一致, 不得作為共識價位。
4. 股價: 新聞最後可得快照為 2026/1/21 收盤約 2,980 元 (Yahoo 頁面快照, 來源內的漲停價與日期描述不一致), 4 月法人報導提到約 3,395 元; 2026/11/29 的當日股價與估值 DATA_UNAVAILABLE。
5. 評等與持股快照日期不明, 不能視為 11/29 當日狀態。

SENTIMENT REPORT COMPLETE
