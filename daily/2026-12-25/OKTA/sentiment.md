# Sentiment — OKTA as of 2026-12-25

資料來源與限制：yf CLI 的 Yahoo 端點部分被 proxy 封鎖（fc.yahoo.com、query2.finance.yahoo.com、guce.yahoo.com 回 403），但 rec_summary、insider、major_holders 有回傳資料。Reddit 與 StockTwits 直連被網路阻擋，零售端資料全部來自 WebSearch 的二手摘要，未能取得原始貼文。截止日 2026-12-25，未使用該日之後的任何資料。

## Analyst consensus

目前 43 位分析師：9 strongBuy / 25 buy / 9 hold / 0 sell / 0 strongSell，即 34 買進（約 79%）、9 持有（約 21%）、0 賣出。

近四個月趨勢（yf rec_summary，期間 -3m 至 0m）：

| 期間 | Buy 類 (strongBuy+buy) | Hold | Sell 類 |
|---|---|---|---|
| 0m（當期） | 34 | 9 | 0 |
| -1m | 33 | 10 | 0 |
| -2m | 34 | 10 | 0 |
| -3m | 34 | 10 | 0 |

最近一個月 hold 減 1、buy 類增 1，屬小幅上調，全期沒有賣出評等。

- 個別分析師升降級歷程：DATA_UNAVAILABLE（yf recommendations 端點回傳與 rec_summary 相同的彙總，沒有逐家明細）。
- 目標價與目標價變動：DATA_UNAVAILABLE（工具未提供）。
- 二手摘要提到的近期動態（未經一手資料驗證，來源為 WebSearch 摘要）：
  - Bank of America 以 Buy 起始覆蓋，目標價 $250。
  - BTIG 目標價上調至 $228，維持 Buy。
  - Jefferies 的評等有衝突：一則來源稱上調目標價至 $250，另一則稱維持 Hold、目標價 $90。無法確認，標示為衝突。
  - Stifel 與 Citi 對 12 月財報的評論偏中性，認為市場預期偏高，對營收拐點的持續性仍有保留。

## Retail social

- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 直連被阻擋）。唯一可得的是 Tradestie 聚合頁，顯示 r/wallstreetbets 相關留言約 3 則、偏多，最後紀錄日為 2026-12-17，24 小時內僅 1 則即時串流訊息。樣本太少，不足以判讀零售趨勢。
- StockTwits / X：StockTwits 直連未能取得，只有二手摘要提到 12 月初財報後訊息量大增（摘要稱 24 小時內增加約 700%，情緒標籤為「極高」），零售整體情緒偏多但對估值分歧。確切日期與計數為 DATA_UNAVAILABLE。
- 整體零售情緒：偏多但分歧，信心低。
- 主要議題（依二手摘要歸納）：
  1. 估值：多方認為仍低於分析師目標價，空方認為估值已偏高。
  2. 財報預期：12 月初季報被視為「穩健」，但下一財年指引未給出，引發失望與觀望。
  3. 板塊連動：近一個月的漲幅主要來自資安板塊整體走強（PANW 等），而非 OKTA 自身基本面改善的單獨證據。
- 原始貼文引述：無，因未取得原始貼文，不做引述。

## Insider activity

6 個月窗口（2026-06-25 至 2026-12-25）：淨買入 $0，賣出約 $42.5M（246,341 股）。窗口內沒有公開市場買進。

| 內部人 | 職位 | 賣出次數 | 賣出金額 (USD M) | 區間價格 (USD) |
|---|---|---|---|---|
| MCKINNON TODD | Chief Executive Officer | 3 | 21.9 | 145.63 – 219.63 |
| TIGHE BRETT | Chief Financial Officer | 1 | 12.9 | 158.51 – 167.09 |
| ADDISON JONATHAN JAMES | Officer | 2 | 4.7 | 195.19 – 226.63 |
| KELLEHER ERIC ROBERT | President | 3 | 3.1 | 168.55 – 228.05 |

合計：約 $42.5M（以 yf 的 Value 欄位加總，已以 股數 × 約 $172 平均價粗略核對，量級一致）。

值得注意：
- CEO McKinnon 於 2026-07-08、09-22、12-22 分三次賣出，最近一次在 12 月。
- CFO Tighe 於 2026-09-02 單筆賣出約 $12.9M，另有 41,251 股與 12,012 股的 無金額 紀錄，交易性質未知，標示為 DATA_UNAVAILABLE。
- 12 月內 4 位內部人密集賣出（12-10、12-18、12-21、12-22）。
- 部分交易可能屬於 10b5-1 預定計畫或稅務代扣，yf 無法判定，DATA_UNAVAILABLE。
- 董事端：窗口內多為無金額的獎勵或贈與紀錄（Schellhase、Bernshteyn、Sagan、Kerrest），無實質買進。
- 窗口外唯一公開市場買進：董事 SCHELLHASE DAVID R，2026-04-16，3,712 股，約 $0.27M。

## Ownership shifts

- 內部人持股：0.52%（yf insidersPercentHeld）。
- 機構持股：96.73%，機構家數 1,398（機構持股占流通股 97.24%）。
- 機構集中度趨勢：DATA_UNAVAILABLE。major_holders 只給單一快照，缺乏時間序列，無法判斷機構是增持還是減持，也無法確認快照日期。

## Net sentiment score

- 分析師（bullish，信心中高）：79% 買進，近一個月小幅上調，無賣出評等。
- 零售（mixed 偏 bullish，信心低）：二手摘要顯示訊息量與情緒偏多，但 Reddit 樣本幾乎為零，且估值分歧明顯。
- 內部人（bearish 偏向，信心中）：6 個月約 $42.5M 賣出、零公開市場買進，12 月集中出脫。內部人賣出未必反映基本面看法（可能是計畫性或稅務性），但方向上偏空。
- 綜合：neutral 偏 bullish，信心低至中。分析師與零售同向偏多，內部人方向相反，綜合後接近中性。

Divergence flag：部分成立。
- 零售 vs 分析師：同向（皆偏多），無背離，但零售端資料薄弱。
- 內部人 vs 分析師：反向（分析師偏多、內部人密集賣出），此背離值得留意，但內部人賣出的動機無法從現有資料判定。
- 二手摘要之間也有數字衝突，需要在下游報告中列為不確定項：
  - 近一年漲幅：一則稱約 +128% 年初至今，另一則稱超過 +140%。
  - 股價：Tradestie 顯示 2026-12-22 約 $224.23；另一舊快照顯示約 $75，屬過時資料，不採用。
  - 12 月 1 日財報後 盤後 下跌約 8% 的說法僅見於單一二手來源，未能由一手資料確認。

SENTIMENT REPORT COMPLETE
