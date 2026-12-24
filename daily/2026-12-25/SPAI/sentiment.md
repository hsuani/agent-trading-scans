# Sentiment — SPAI as of 2026-12-25

> 資料時點注意：系統日期為 2026-12-24，本報告不採用晚於 2026-12-25 的任何資料。網路搜尋結果中最新可辨識日期為 2026-12-21（Chardan 首次覆蓋）。多數社群來源無日期，已標示。

## Analyst consensus

yf 即時拉取（rec_summary，0m 期間）：**3 buy / 1 hold / 0 sell**（strongBuy 0、strongSell 0）。快取 `prices/yf/SPAI.json` 數字相同。

近期動作：
- **Chardan Capital**（2026-12-21，MarketBeat 頁面標題日期）：首次覆蓋，評級 Neutral / Hold，目標價 **$2.50**。此為單一來源摘要，未能原文核對。yf 的 1 hold 很可能即為此筆，但未能確認。
- 2025 年的 Buy 系列（已過時，目標價大幅高於現價）：Litchfield Hills 2025-07 Buy，目標價 $8，後上調至 $12；Northland 2025-09 Outperform，$13；Lake Street 2025-11 Buy，$9（Fintel 另載平均目標 $16.83，來源間矛盾）。
- 升級或降級的逐筆清單：DATA_UNAVAILABLE（yf recommendations 僅回傳計數，無機構別逐筆紀錄）。

目標價對照表（單位 USD）：

| 項目 | 數值 | 時點 / 備註 |
|---|---|---|
| 快取 targetMeanPrice | 8.625 | 快取日期不明，4 家意見，已明顯過時 |
| 快取 targetHighPrice / targetLowPrice | 13.0 / 2.5 | 同上 |
| Chardan 目標價 | 2.50 | 2026-12-21，單一來源 |

結論：分析師「計數」仍偏多（3 buy），但最新一筆動作是 Hold，且目標價中位數相對於 2025 年已大幅下修。

## Retail social

- **Reddit（r/wallstreetbets、r/stocks）**：DATA_UNAVAILABLE。Reddit 主機網路封鎖，WebSearch 也未找到 SPAI 相關 subreddit 討論串。
- **StockTwits**：DATA_UNAVAILABLE（主機封鎖）。搜尋摘要中出現一筆無日期快照，顯示價格 $3.92、市值 $75.88M，僅供參考，未能作為情緒依據。
- **X / TradingView / Investing.com 投票**：
  - TradingView 論壇有少量看多留言（預測至少 $7，提及 2026 年陸軍展示），無日期、未經驗證。
  - Investing.com 使用者投票：多數過去的看多 call 呈現虧損，例如一筆 2026-06 的 call 結束時下跌約 36%。
- **Buzz 量**：DATA_UNAVAILABLE（無法取得提及次數）。定性判斷為低能見度，搜尋可見的獨立討論串很少。
- **Retail 偏向**：混合偏空。看多留言量少且無法驗證，使用者投票歷史偏差，價格動能被描述為弱勢（Trade-Ideas 摘要稱 YTD 下跌約 32%，momentum「Poor」，日期不明）。

**主要主題**
1. 國防 / 無人機 / 防衛 AI 敘事：Seeking Alpha 將其描述為「投機性的無人機與國防 AI 機會」。
2. 軍方展示與合約期待，但缺乏可核實的近期催化劑。
3. 股價低於 2026-09 內部人賣出價，成為偏空論點的常見引用（推論，非直接引述）。

## Insider activity

6 個月窗口：2026-06-25 至 2026-12-25（yf insider，全部 10 筆）。

**Net 6mo：$0 buys，$4.0M sells（USD）。**
- 唯一窗口內的市場交易：**2026-09-09，CEO Daniyel Erdberg 賣出 1,000,000 股，價格 $4.00，合計 $4.0M**（Ownership: D，直接持有）。驗算：1,000,000 × $4.00 = $4.0M，與 yf Value 欄位一致。
- 窗口內無任何公開市場買入。
- 非現金交易（不計入買賣淨額）：
  - 2026-05-01，Brian William Mack（Officer）獲配股票 300,000 股
  - 2026-04-01，Jarret Daniel Mathews（COO）獲配股票 20,000 股
  - 2026-03-06，Erdberg 贈與 9,000 股
- 窗口外：2025-12-23 Erdberg 贈與 24,000 股；2025-08-22 CFO Theresa Carlise、董事 John Edward Miller / Arthur T. Dean / Lee Van Arsdale 各獲配股票；2025-02-28 Erdberg 獲配 400,000 股。

解讀：CEO 以 $4.00 賣出，該價格高於目前快取價 $2.55（約高 57%），此為 CEO 在高點出脫的訊號，屬偏空。賣出後是否仍有其他持股變動，DATA_UNAVAILABLE。

## Ownership shifts

- yf major_holders（單次快照）：
  - 內部人持股：**44.16%**
  - 機構持股：11.20%（占 float 20.05%）
  - 機構家數：33
- 機構持股趨勢（季度變化）：DATA_UNAVAILABLE（僅有單一快照）。
- 內部人持股比例高，實際流通股偏少，這會放大籌碼波動。

## Market context（供交叉檢查）

| 項目 | 數值 | 來源 / 時點 |
|---|---|---|
| 收盤價（快取） | $2.55（前收 $2.32） | prices/yf/SPAI.json，日期未標示 |
| 流通股數 | 20,342,862 股 | 快取 info |
| 市值 | $51.87M（0.052B） | 驗算：2.55 × 20.34M ≈ $51.9M，一致 |
| 最新 EPS（Reported） | -0.08（2026-11-16 財報，預估 -0.14） | 快取 earnings_dates |

單位說明：本檔 USD 以 M 或 B 標示，未使用億。

## Net sentiment score

**Composite：偏空（neutral-to-bearish），信心：低。**

| 面向 | 傾向 | 信心 | 依據 |
|---|---|---|---|
| 分析師 | 中性偏多（計數）/ 中性（最新動作） | 中 | 3 buy / 1 hold / 0 sell，但最新為 Hold，目標價大幅下修 |
| 零售 | 混合偏空 | 低 | 樣本少、多無日期，無法量化 buzz |
| 內部人 | 偏空 | 中 | $4.0M CEO 賣出，窗口內無買入 |
| 籌碼 | 中性 | 低 | 內部人持股高，機構參與度低，趨勢資料不足 |

信心低的主要原因：Reddit、StockTwits 無法取得；多數社群與價格快照無日期或彼此矛盾（同日 SPAI 價格在不同來源間相差很大）；分析師目標價來源之間存在衝突。

**Divergence flag：是（低信心）**。分析師計數偏多，但零售與內部人偏空。若 Chardan Hold 為最新共識方向，分析師端已開始向中性移動，分歧程度可能低於計數所示。

## 待補項目（DATA_UNAVAILABLE 彙總）

- Reddit 提及數與情緒（主機封鎖）
- StockTwits 訊息量與多空比（主機封鎖）
- 分析師逐筆升降評與目標價歷史
- 機構持股季度變化
- CEO 賣出後的持股比例與其他內部人後續交易

SENTIMENT REPORT COMPLETE
