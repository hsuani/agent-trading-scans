# Sentiment — 6515.TW (穎崴 WinWay Technology) as of 2026-11-29

資料狀態說明: Reddit、StockTwits 依沙箱限制未抓取 (DATA_UNAVAILABLE)。yf 工具多數結果來自 repo cache (屬正常)。網路搜尋結果的股價與日期彼此不一致, 以下凡標示「未確認」者不作為結論依據。

## Analyst consensus

12 buy / 0 hold / 0 sell (4 strongBuy + 8 buy)。

| 期間 | strongBuy | buy | hold | sell | strongSell |
|---|---|---|---|---|---|
| 0m (當期) | 4 | 8 | 0 | 0 | 0 |
| -1m | 4 | 8 | 0 | 0 | 0 |
| -2m | 4 | 7 | 0 | 0 | 0 |
| -3m | 4 | 7 | 0 | 0 | 0 |

- 分析師家數由 -3m 的 11 家增至當期 12 家, 評等全部維持買入, 無調降或轉為中性的紀錄。
- `recommendations` 工具回傳內容與 `rec_summary` 相同, 沒有逐筆升降評等與目標價變動, 因此個別券商的升降級與目標價調整: DATA_UNAVAILABLE。
- 網路搜尋曾見 Nomura 2026 年 7 月新評等, 目標價 TWD 8,315 (來源為 Investing.com 快取頁面, 日期未確認)。另一頁顯示平均 12 個月目標價約 TWD 12,112, 但同一批頁面的股價區間差異很大 (約 TWD 4,020 至 7,220), 目標價與現價的對照無法確認: 目標價共識 未確認。

## Retail social

- Reddit: DATA_UNAVAILABLE (沙箱封鎖, 未重試)。
- StockTwits: DATA_UNAVAILABLE (沙箱封鎖, 未重試)。
- X / 新聞與投資人論壇 (WebSearch): 未找到 11 月底的散戶貼文或情緒指標。Investing.com 頁面的投資人情緒 widget 無資料。
- 聲量 (mention volume) vs 常態: DATA_UNAVAILABLE, 無法做量化比較。
- 可取得的媒體語調 (非散戶直接發言): 偏正面。UDN 報導標題如「股后穎崴Q1每股賺19.54元 在手訂單充裕、新產能開出」(引述僅為標題用字)。此為法人與媒體敘事, 不等同散戶情緒。
- 近期股價事件 (來源: UDN, 2026 年中): 5 月漲停, 盤中觸及 TWD 5,250; 法說會後一度漲停, 收近 TWD 9,795; 6 月下旬遭證交所列為注意股, 6/26 收 TWD 8,190, 本益比約 167.8, 近三日跌幅約 13%。這些是 2026 年中的資料, 不代表 11 月底的現況。

### 主要論述主題 (以媒體與法人敘事為主)
1. AI 高階測試需求與 probe card / test interface 訂單能見度 (法說會稱可見 5 至 6 個月)。
2. 新產能陸續開出, 營收預期逐季成長, 今年營收預期續創高。
3. 估值與波動: 本益比偏高, 股價大幅震盪, 注意股紀錄。

Tone: 媒體與法人偏多; 散戶語調 DATA_UNAVAILABLE。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。
`insider` 工具回傳空陣列 []。空陣列不代表沒有內部人交易, 也可能是 cache 缺漏, 因此不以 0 計算。
Notable: DATA_UNAVAILABLE (董監事 / 經理人個別交易未取得)。

## Ownership shifts

- 內部人持股 (insidersPercentHeld): 29.37%
- 機構持股 (institutionsPercentHeld): 26.40%
- 機構持股佔浮通股數 (institutionsFloatPercentHeld): 37.38%
- 機構家數 (institutionsCount): 118
- `inst_holders` 工具回傳空陣列: 個別機構買賣與持股變化趨勢 DATA_UNAVAILABLE。
- 持股集中度與歷史趨勢: 無法判定 (只有單一時點快照, 無前期比較)。

## Net sentiment score

Composite: **偏多 (bullish lean)**, 信心 **低至中**。

依據:
- 分析師面 (12 buy / 0 sell, 4 季內僅小幅增加買入家數) 為偏多, 信心中。但共識資料時點不明, 且目標價與股價不一致。
- 媒體 / 法人敘事偏多 (AI 測試需求、訂單能見度、產能開出)。
- 散戶面 DATA_UNAVAILABLE, 無法獨立評估。
- 內部人交易 DATA_UNAVAILABLE, 無法確認內部人方向。
- 扣分因素: 估值偏高、2026 年中有注意股紀錄與大幅回檔, 顯示短期情緒波動大。

Divergence flag: **無法判定 (DATA_UNAVAILABLE)** — 缺少散戶語調, 無法確認是否與分析師傾向相反。

## Structured summary

| 項目 | 結果 | 狀態 |
|---|---|---|
| 分析師共識 | 12 buy / 0 hold / 0 sell, 近 4 期未改變方向 | 已確認 (cache) |
| 評等升降級與目標價變動 | 無逐筆資料 | DATA_UNAVAILABLE |
| 機構持股比例 | 26.40% (浮通 37.38%), 118 家 | 已確認 (cache), 無趨勢 |
| 機構逐筆買賣 | 無資料 | DATA_UNAVAILABLE |
| 內部人淨買賣 (6mo) | 無資料 (空陣列) | DATA_UNAVAILABLE |
| 內部人持股比例 | 29.37% | 已確認 (cache) |
| 散戶情緒語調 | 無直接來源; 媒體面偏多 | DATA_UNAVAILABLE (散戶) |
| Reddit / StockTwits | 沙箱封鎖 | DATA_UNAVAILABLE |
| 綜合情緒 | 偏多, 信心低至中 | 依上述 |
| 背離旗標 | 無法判定 | DATA_UNAVAILABLE |

## 資料單位備註
- 本檔未包含 TWD 市值或營收金額。股價以 TWD 每股表示。
- 交叉檢核: UDN 報導 Q1 稅後純益 7 億元 (TWD), 每股盈餘 19.54 元, 隱含流通股數約 3,580 萬股 (7 億 ÷ 19.54 元), 量級合理, 與 yf 回傳的持股比例無衝突。

SENTIMENT REPORT COMPLETE
