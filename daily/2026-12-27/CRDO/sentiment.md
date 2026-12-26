# Sentiment — CRDO as of 2026-12-27

> 資料時點注意：本次 DATE 為 2026-12-27，但執行環境當日日期為 2026-12-26。內部交易資料最新一筆為 2026-12-11，分析師彙總為當下快照（無逐日時間戳）。

## Analyst consensus

單位：家數（無金額）

| 評等 | 目前（0m） | 一個月前（-1m） | 二個月前（-2m） | 三個月前（-3m） |
|---|---|---|---|---|
| Strong Buy | 6 | 5 | 5 | 5 |
| Buy | 15 | 14 | 14 | 14 |
| Hold | 2 | 1 | 1 | 1 |
| Sell | 0 | 0 | 0 | 0 |
| Strong Sell | 0 | 0 | 0 | 0 |
| 合計 | 23 | 20 | 20 | 20 |

目前為 21 買進（含 Strong Buy）/ 2 持有 / 0 賣出，約 91% 為買進評等。

近期變動：相較一個月前，多 1 家 Strong Buy、1 家 Buy、1 家 Hold，無任何 Sell 評等。`recommendations` 工具只提供家數彙總，無法辨識個別券商的升評或降評名稱，因此逐筆升降評 DATA_UNAVAILABLE。

目標價變動（僅來自 WebSearch 摘要，未經 yf 驗證）：
- 約 12 月初 JPMorgan、Jefferies 在 Q2 財報後下調目標價，股價盤前一度下跌近 10%。
- Needham 維持 Buy（標題可見，日期與目標價數字 DATA_UNAVAILABLE）。
- Barclays 分析師對 AI 網路族群的態度偏悲觀（來源為 TIKR 轉載）。

## Retail social

- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 公開 JSON 被代理以 403 阻擋，依規則未重試）。
- StockTwits：DATA_UNAVAILABLE（API 同樣被阻擋，未重試）。二手報導（TIKR 轉載 StockTwits 資料）指出情緒在單日內從偏空轉為非常看多，訊息量明顯飆升；此為轉述，無法換算為提及次數。
- X：無可直接取得的貼文資料，僅有新聞標題層級的資訊。
- 提及量（相對基準）：無法量化，僅能定性判斷為「事件驅動的高波動期」，DATA_UNAVAILABLE 為正式數字。

Retail tilt：混合偏空（信心：低）。依據為二手新聞摘要，非原始貼文。

主要主題（來自新聞摘要）：
1. 股價大幅回檔：摘要引用的 YTD 跌幅數字不一致（約 15%、18%、29.6%、39%），推測來自不同日期撰寫，無法精確判定當前跌幅。
2. 估值論述：部分評論認為約 10x forward P/E，遠低於三年平均約 60x，被視為「便宜」。
3. 利潤率與客戶集中：空方論點集中在毛利率指引下修，以及單一客戶約佔半數營收。
4. 競爭：Marvell 於 12 月 8 日推出自家 active electrical cable，直接切入 CRDO 原本的主力產品線。
5. 情緒轉折：Barclays 評論稱市場情緒由「狂熱樂觀」轉為「看似無止境的悲觀」。引句（≤15 字）：「endless pessimism」（Barclays 分析師評論，二手轉載）。

## Insider activity

6 個月區間：2026-06-27 至 2026-12-27，幣別 USD。

| 項目 | 金額（M USD） | 筆數 |
|---|---|---|
| 公開市場賣出（Sale） | 157.19 | 27 |
| 公開市場買進（Purchase） | 0.00 | 0 |
| 淨額 | -157.19 | — |
| 贈與（Stock Gift，非市場交易） | — | 3 |
| 授予（Stock Award，非市場交易） | — | 4（10/13 董事會授予） |

賣出依人員拆分（M USD）：

| 內部人 | 職稱 | 金額（M USD） | 備註 |
|---|---|---|---|
| CHENG CHI FUNG | CTO | 78.11 | 高頻定期性賣出，多數為每次 27,500 股 |
| LAM YAT TUNG | COO | 66.98 | 9/25 賣出 100,000 股（約 20.63M USD）與 7/15、7/31 大額賣出 |
| BRENNAN WILLIAM JOSEPH III | CEO | 5.45 | 9/14、10/19 各一筆 |
| FLEMING DANIEL W | CFO | 3.48 | 7/8、10/8 各一筆 |
| LAUFMAN JAMES L | Officer | 1.95 | 持續小額定期賣出 |
| HOSEIN CLYDE R | Director | 0.91 | 7/1 一筆 |
| SUTARDJA PANTAS | Director | 0.33 | 10/12 一筆 |

Notable：
- CTO CHENG CHI FUNG 在 12/11 以約 85.80–90.82 美元賣出 27,500 股（約 2.44M USD），為區間內最近一筆、也是價格最低的賣出，顯示內部人在股價下跌後仍持續減持。
- COO LAM YAT TUNG 12/07 有一筆 200,000 股的贈與（非市場交易，金額 0）。
- CEO BRENNAN 在 6/30 有 50,000 股、CFO FLEMING 在 6/30 有 25,000 股的交易，yf 回傳無價格與金額，分類 DATA_UNAVAILABLE，未計入淨額。
- 區間內無任何公開市場買進。

解讀限制：區間內大部分賣出價位在約 150–270 美元，與目前約 85–90 美元的參考價位差距大。部分賣出可能屬於例行性預定計畫（CTO 的固定股數賣出模式），但 yf 不揭露 10b5-1 計畫資訊，因此無法確認。

## Ownership

- 內部人持股：約 8.98%（yf `major_holders`）
- 機構持股（占流通股）：約 78.13%
- 機構持股（占浮動股）：約 85.84%
- 機構家數：1,344
- 趨勢（季度變化）：DATA_UNAVAILABLE（工具只提供當前快照，無歷史序列）

## Net sentiment score

- 分析師：偏多（21/23 買進，0 賣出）
- 內部人：偏空（6 個月賣出約 157.19M USD，無公開買進）
- 散戶與新聞：混合偏空（僅二手來源，Reddit/StockTwits 不可得）

Composite：**中性偏空**（信心：低至中）。
- 分析師評等結構強烈偏多，但目標價已在近期被下修，表示分析師的正面評等與股價走勢脫節。
- 內部人大額減持為明確偏空訊號，但區間內賣出價位遠高於目前價位，且部分可能為預定計畫。
- 散戶面資料不完整，僅能參考二手報導。

Divergence flag：**是（有條件）**。分析師評等偏多，而新聞與內部人行為偏空，散戶面依二手資料為混合偏空。因 Reddit 與 StockTwits 無法取得，此背離判定的散戶端證據薄弱，需於可取得原始貼文時重新確認。

SENTIMENT REPORT COMPLETE
