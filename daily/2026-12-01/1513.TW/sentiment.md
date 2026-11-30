# Sentiment — 1513.TW (中興電) as of 2026-12-01

資料時點說明：價格與評等快照來自 repo cache `prices/yf/1513.TW.json`（refreshed 2026-11-30T18:57 UTC），live yf 子指令僅 `rec_summary` / `recommendations` / `major_holders` 有回傳，`insider` 與 `inst_holders` 為空。搜尋結果多為非同日的快照，已逐項標註。依規定，2026-12-01 之後的資料一律視為未知。

## Analyst consensus

8 家分析師（yf 口徑）：1 strongBuy / 6 buy / 1 hold / 0 sell / 0 strongSell，即 7 買 / 1 持有 / 0 賣。

| 項目 | 數值 | 備註 |
|---|---|---|
| 評等分布（0m） | 7 買 / 1 持有 / 0 賣 | yf rec_summary |
| 近 4 個月評等變動 | 無 | 0m、-1m、-2m、-3m 分布完全相同，窗口內無升降評 |
| 目標價 平均 / 高 / 低 | TWD 183.9 / 214 / 166 | yf info，8 家 |
| 相對現價上行空間 | 約 +27.7% | 以 144 元計算 |
| 最近收盤 / 前收 | TWD 144.0 / 137.0 | cache 快照 |

Recent moves: 過去 4 個月無評等調整紀錄，目標價區間沒有可取得的歷史變動。搜尋結果（Investing.com 類頁面，日期不明）顯示「6 家分析師、5 買、0 賣、0 持有」，與 yf 的 8 家口徑不一致，兩者應視為不同資料源的統計差異，不宜混用。

## 機構與內部人持股（institutional / insider flow）

- Insider 交易：yf `insider` 回傳空陣列，**本期無可驗證的 6 個月內部人買賣明細**，標記為 DATA_UNAVAILABLE。無法判斷 CEO / CFO 等人員是否有買賣。
- 內部人持股比例：約 19.9%（yf major_holders）。
- 機構持股比例：約 14.1%，機構家數 56（yf major_holders）。
- 機構持股趨勢：只有單一時點快照，`inst_holders` 為空，**無法判斷集中度變化方向**。
- 股本與庫藏股：流通股約 4.94 億股（Ordinary Shares 494,074,000），庫藏股 903.9 萬股，未見異常增減。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：本期未抓取。本 agent 的 Reddit 來源不涵蓋台股個股討論，未產出樣本。
- StockTwits：未抓取（該來源對台股覆蓋薄弱，未嘗試）。
- PTT / Dcard 股版：本沙箱封鎖台灣財經論壇與網站，依規定不做 WebFetch、不重試。WebSearch 也未回傳 PTT 討論串，**散戶原始留言無法取得**。
- 聲量：無法量化（無可靠聲量樣本），定性判斷為近期聲量偏低，搜尋結果中以公司新聞與數據頁為主。
- 新聞與題材敘述（非散戶，但可反映市場論述）：
  - 台電強韌電網計畫受惠，GIS 與變電工程市占據報導約 80%。
  - 在手訂單報導數字不一（431 億 / 超過 400 億），並指訂單能見度延伸至 2031 年。
  - 晶圓廠 GIS 設備認證，報導稱 Q4 起出貨。
  - AIDC（AI 資料中心）機電整合仍在效益評估階段。
  - 股價由 3 月約 162 元、10/22 約 160 元，走到 11/06 收盤 138.5 元，近期偏弱。
- 搜尋結果中有一則報導的「11 月營收 23.2 億、EPS 8.2」實為 2025 年數據，已排除，不採用。

## Themes（主題）

1. AIDC / 晶圓廠題材：市場論述正面，但 AIDC 尚未有明確營收貢獻。
2. 電網投資與訂單能見度：支撐基本面敘事的主軸。
3. 股價回檔與估值：股價自 160 附近回落，PE 約 15.7x（trailing）/ 13.7x（forward），與分析師目標價相比有上行空間。
4. 獲利波動：Q2 EPS 出現 -45% 的 miss（1.00 vs 1.82 預估），Q3 EPS 2.61 優於預估 4.4%，獲利波動仍是爭議點。

## Net sentiment score

- 分析師面：偏多。7 買 / 1 持有 / 0 賣，目標價均值高於現價約 28%，評等近 4 個月未見下調。
- 散戶面：無法量化（PTT / Dcard / Reddit 樣本皆缺）。
- 內部人與機構面：內部人交易資料缺失，機構持股趨勢無法判斷。
- 合成判斷：**偏多（bullish），信心低**。判斷主要依賴分析師評等與目標價，散戶與內部人兩個維度缺乏可驗證資料，且股價近期走弱，市場實際買盤強度無法確認。

Divergence flag: **無法判定**。散戶 tilt 未取得樣本，無法比對與分析師 tilt 是否反向。本報告不做交易建議。

## 資料缺口

- Insider 6 個月買賣明細：DATA_UNAVAILABLE（yf 回傳空）
- 機構持股趨勢：DATA_UNAVAILABLE（單一快照）
- Reddit / StockTwits / PTT / Dcard：未取得有效樣本
- 目標價歷史與評等變動：cache 內無時間序列

SENTIMENT REPORT COMPLETE
