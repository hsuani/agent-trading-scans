# Sentiment — 6669.TW (緯穎) as of 2026-12-17

> 資料時點注意：本機系統日期為 2026-12-16，報告以 2026-12-17 為標示日期。Reddit、StockTwits、trackserenity 依指示未抓取（視為封鎖）；散戶面改以 WebSearch 補充。yfinance 的 Yahoo 端點於本次執行時多數連線被 proxy 拒絕（403），部分資料來自快取。

## Analyst consensus

**Consensus BUY %：100%（20 家中 20 家評 Buy，含 Strong Buy 6 / Buy 14；Hold 0 / Sell 0 / Strong Sell 0）**。來源為 yf `rec_summary`，屬於快取數字，時點未明確。

- 3 個月趨勢：`-3m` 快照為 Strong Buy 5 / Buy 14（共 19 家），目前為 Strong Buy 6 / Buy 14（共 20 家）。期間無降評、無 Hold 或 Sell 出現，新增 1 家 Strong Buy。
- 近期券商動作（WebSearch 彙整，非原始報告）：
  - 美系外資目標價由 NT$7,147 上調至 NT$10,000，維持買進，為 WebSearch 結果中最高目標（日期為 2026 年 8 月初，來源為 wantrich 報導）。
  - Macquarie 目標價 NT$9,000（2026-07-24）、CLSA 目標價 NT$8,000（2026-07-09），皆為 WebSearch 單篇報導所列。
  - Goldman Sachs NT$4,000（Buy，標示 2026-10-23）、Nomura/Instinet NT$3,320（Buy，標示 2026-11-09），來自 WebSearch 的 stockanalysis 類頁面。
  - 2025 年 9 月曾有美系外資降評至「中立」，之後已多次調升目標價。
- 平均目標價：**DATA_UNAVAILABLE（可靠值）**。各聚合頁數字互相衝突：Investing.com 約 NT$7,526 至 NT$7,569（高 NT$9,500、低 NT$6,000），stockanalysis 類頁面的平均區間為 NT$2,680 至 NT$7,700。不同頁面快照時點不一，無法對齊，故不採用單一平均值。
- 股價參照同樣衝突：部分頁面顯示約 NT$1,550（52 週區間 NT$1,103 至 NT$2,875），另一些顯示約 NT$5,000 至 NT$5,660（52 週高點 NT$5,880）。目前股價 **DATA_UNAVAILABLE**，本報告不據以計算上行空間。

## Retail social

- Reddit：**DATA_UNAVAILABLE**（依指示略過，視為封鎖）。
- StockTwits：**DATA_UNAVAILABLE**（依指示略過，視為封鎖）。
- X / 新聞與論壇（WebSearch）：未找到 PTT 或 Dcard 的近期討論串，無法判讀本週散戶語氣。Mobile01 的 6669 標籤頁只見多年前討論（例如 2025 年 2 月一篇「月 K 收盤無法站上 2105 元 偏空看待」），參考價值低。cnyes 好投網 6669 頁以投顧廣告為主，不作為依據。
- 聯合報系報導（約 2026-10-20）指出市場有多空分歧：多方看重獲利預估與 AI 伺服器出貨加速；空方擔心股本膨脹與除權後的貼權走勢。該文提到 9 月除權後短線最大跌幅約 28% 至 29.8%，一度跌破 NT$2,000。
- 數字存疑：同文稱股票股利約每股 NT$19.82 元，並以「1 張變近 2 張」描述，兩者幅度不一致，本報告不採用，需向公司公告或原始報導核對。
- 散戶語氣：**DATA_UNAVAILABLE（樣本不足以判定）**。只能確認公開媒體與論壇層面的討論有分歧，但缺乏近期且可量化的散戶貼文。
- 聲量：無可靠的提及次數比較，**DATA_UNAVAILABLE**。

- 主要主題（從可得來源歸納）：
  1. AI 伺服器出貨加速與下半年獲利成長（多方）
  2. 除權後貼權與股本稀釋（空方，偏短線籌碼）
  3. 長線成長與短線籌碼之間的分歧

## Insider activity

Net 6mo：**DATA_UNAVAILABLE**。yf `insider` 回傳空清單（可能為 Yahoo 端點被 proxy 拒絕所致，無法區分「無交易」與「資料缺失」）。

- Notable：DATA_UNAVAILABLE。
- 注意：空清單不等於內部人未交易，不應解讀為中性或無交易。

## Ownership shifts

yf `major_holders`（單一快照，時點不明）：
- 內部人持股：42.12%
- 機構持股：28.99%（佔流通股 50.10%）
- 機構家數：361

- 機構持股趨勢（季度變化）：**DATA_UNAVAILABLE**。`inst_holders` 回傳空清單，無法判斷增減。
- 內部人持股 42% 屬高集中度，代表大股東結構穩定，但也意味著浮動籌碼相對有限，對除權後的股價波動有放大效果的可能，此為結構觀察，非買賣建議。

## Net sentiment score

**Composite：偏多（bullish），信心中等偏低。**

- 分析師面：偏多且一致，yf 顯示 100% Buy、近三個月無降評，可信度高。但目標價分歧極大，平均目標價不可靠，因此只能確認方向，不能確認幅度。
- 內部人面：DATA_UNAVAILABLE，無法納入評分。
- 散戶面：DATA_UNAVAILABLE 或樣本不足，無法作為獨立訊號。
- 降低信心的原因：(1) 股價與目標價來源衝突；(2) 散戶與內部人資料缺失；(3) 所有分析師樣本皆為 Buy，缺乏反向意見的對照。

**Divergence flag：無法判定（N/A）。** 分析師面偏多，散戶面因資料不足無法判讀是否與其相反，因此不標示為背離。若日後補到 PTT、Dcard 或 Mobile01 的近期討論，可再比對。

---

| dimension | reading | source |
|---|---|---|
| 分析師 BUY 比例 | 100%（20/20，Strong Buy 6、Buy 14） | yf rec_summary（快取） |
| 分析師近三月動向 | 無降評，新增 1 家 Strong Buy | yf rec_summary（-3m 對比） |
| 近期目標價 | 美系外資 NT$10,000（8 月）、Macquarie NT$9,000、CLSA NT$8,000、Goldman NT$4,000、Nomura NT$3,320，時點與來源不一 | WebSearch（wantrich、stockanalysis、investing 類頁面） |
| 平均目標價 | DATA_UNAVAILABLE（聚合頁數值衝突，NT$2,680 至 NT$7,700） | WebSearch |
| 目前股價 | DATA_UNAVAILABLE（NT$1,550 與 NT$5,000 以上兩組數字並存） | WebSearch |
| Reddit 情緒 | DATA_UNAVAILABLE（依指示略過，視為封鎖） | 未抓取 |
| StockTwits 情緒 | DATA_UNAVAILABLE（依指示略過，視為封鎖） | 未抓取 |
| PTT / Dcard / Mobile01 | DATA_UNAVAILABLE（無近期討論串；Mobile01 僅舊帖） | WebSearch |
| 媒體多空分歧主題 | 多方：AI 伺服器出貨、獲利成長；空方：除權貼權、股本膨脹 | udn 報導（約 2026-10-20），WebSearch |
| 散戶聲量 | DATA_UNAVAILABLE | 無可靠來源 |
| 內部人交易（6 個月） | DATA_UNAVAILABLE（yf insider 回傳空清單） | yf insider |
| 內部人持股 | 42.12% | yf major_holders |
| 機構持股 | 28.99%（佔流通股 50.10%），361 家 | yf major_holders |
| 機構持股趨勢 | DATA_UNAVAILABLE（inst_holders 回傳空清單） | yf inst_holders |
| 綜合情緒 | 偏多，信心中等偏低 | 本報告綜合判斷 |
| 背離旗標 | N/A（散戶資料不足） | 本報告綜合判斷 |

SENTIMENT REPORT COMPLETE
