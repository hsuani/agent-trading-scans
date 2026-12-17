# Sentiment — SYM (Symbotic) as of 2026-12-18

資料說明：yf 工具回傳走 cache fallback（Yahoo cookie/crumb 取得失敗，query2.finance.yahoo.com 等主機遭 proxy 403），數值可用但非即時。Reddit 與 StockTwits 主機遭 proxy 封鎖，本次未重試，零社群原文樣本。12-18 之後資料視為未知。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 0m（目前快照） | 0 | 9 | 7 | 1 | 1 | 18 |
| -1m | 0 | 9 | 6 | 2 | 1 | 18 |
| -2m | 1 | 9 | 5 | 2 | 1 | 18 |
| -3m | 1 | 8 | 5 | 2 | 1 | 17 |

目前分布：9 buy / 7 hold / 2 sell（含 strong buy 0、strong sell 1 的合計口徑）。淨買比約 39%。

近三個月趨勢：buy 由 10 降至 9（含 strong buy），hold 由 5 升至 7，sell 由 3 降至 2。整體偏向持平略轉保守，買方家數未明顯流失。

Recent moves：
- yf `recommendations` 只回傳期間彙總，未提供個別升降評等事件，因此逐筆 upgrade/downgrade 與目標價變動 **DATA_UNAVAILABLE**。
- 網路搜尋結果提到 Goldman Sachs 於 12-02 將 SYM 由 Neutral 下調為 Sell，目標價 $47。此為二手摘要，未經券商原始報告或一手來源核實，標示為未驗證。
- 搜尋結果亦提及 Barclays 於 2026-09 給予 Underweight 評等（同樣未經一手核實）。
- 評等彙總來源之間不一致：Earnings Whispers 於 11-13 記為 9 buy / 7 hold / 3 sell；TipRanks 顯示 Hold 共識（13 筆）；Benzinga 顯示 Buy 共識。以 yf 快照為主，其他來源僅供參考。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：**DATA_UNAVAILABLE**。主機遭 proxy 封鎖，依規定未重試。
- StockTwits：**DATA_UNAVAILABLE**。主機遭 proxy 封鎖。
- X / 新聞聊天串：網路搜尋未找到可引用的 12 月社群原文，僅找到財經媒體與評等彙總頁面。
- 聲量：**DATA_UNAVAILABLE**（無社群計數可比對基準）。
- 散戶傾向：無法直接判定。間接訊號偏弱：股價 1 年約 -41% 至 -42%（搜尋摘要），12-10 收盤約 $35.59，單日跌幅明顯。
- 主要議題（來自媒體與評論文章，非社群原文）：
  - 多頭：營收成長、利潤率擴張、backlog 達約 $22.5B（Motley Fool 2026-09 文章）。
  - 空頭：客戶集中度，Walmart 佔去年營收約 85%；估值偏高（Simply Wall St 模型公允價值約 $26.20，判為高估）。
  - 股價動能：相對強度弱，AAII 四季加權相對強度 -11.90%。
- 原文引用：本次無可引用的 Reddit 或 StockTwits 貼文，不產生引文。

## Insider activity

窗口：2026-06-18 至 2026-12-18（6 個月）。資料來源為 yf insider 列表，金額以 USD 計。

Net 6mo：**$3.20M 買入 / $7.16M 賣出，淨賣出約 $3.96M**。

- 買入：1 筆，Director PAGLIUCA STEPHEN G，2026-12-11，100,000 股，價格區間 $31.76–$32.41，約 $3.20M。
- 賣出：25 筆有金額紀錄，合計約 $7.16M。另有 1 筆 KUFFNER 2026-11-23 的 9,749 股處分（無金額欄位），未計入金額。
- 賣出集中於 CTO KUFFNER JAMES J JR（約 $1.80M，含 07-24 約 $0.77M、10-27 約 $0.74M）與 CFO MARTINS IZILDA P（約 $1.40M，含 07-27 約 $1.12M、10-28 約 $0.28M）。
- 其他賣出：Director KANE CHARLES FRANCIS（約 $1.41M，含 12-04 約 $0.99M）、Director KRASNOW TODD J（約 $0.68M，多為每月約 $75–90K 的小額賣出，另有 07-06 約 $0.26M）、officer BOYD WILLIAM MADISON III（約 $0.97M，多次，單筆約 $0.23–0.38M）、ALEXANDER BRIAN DANIEL（約 $0.72M，兩筆）。
- CEO RICHARD COHEN：窗口內無公開市場交易（2025-12-11 有 1,000,000 股贈與紀錄，屬窗口前、且為非交易性質）。
- 10% 以上持有人 SOFTBANK 於 2026-05-27 賣出 5.59M 股（約 $282M），在窗口之外，僅供背景參考。
- 解讀：窗口內以高階主管與董事賣出為主，唯一大額買入來自董事。小額週期性賣出（如 KRASNOW、KANE）形態較像預設交易計畫，但此為推論，未經證實。

## Ownership shifts

- 內部人持股比例：21.1%（yf major_holders）。
- 機構持股比例：81.8%；機構家數 556。
- 機構持股趨勢（季度增減）：**DATA_UNAVAILABLE**，僅有單一快照，無法判定集中度變化方向。

## Net sentiment score

綜合判定：**中性偏空（neutral-to-bearish），信心：低至中**。

依據：
- 分析師：中性偏多但趨於保守（淨買比約 39%，hold 增加，sell 減少），有未經核實的 Goldman Sell 與 Barclays Underweight 訊號拉低。
- 內部人：淨賣出明顯（約 $3.96M），但有一筆大額董事買入，不應過度解讀。
- 散戶：無直接資料，無法計入。
- 價格動能：1 年約 -41%，相對強度弱，偏空。

信心偏低的原因：社群資料完全缺漏（Reddit、StockTwits 封鎖），分析師個別升降評等與目標價變動缺漏，且部分來源日期不明。

Divergence flag：**部分（partial）**。分析師評等仍偏多，但內部人與價格動能偏空，兩者方向不一致。散戶傾向無資料，無法判定是否與分析師反向。

資料缺口：
- 逐筆 upgrade/downgrade 與目標價變動：DATA_UNAVAILABLE
- Reddit / StockTwits 聲量與傾向：DATA_UNAVAILABLE
- 機構持股季度趨勢：DATA_UNAVAILABLE
- Goldman Sell（12-02）與 Barclays Underweight（09）：未經一手來源核實

SENTIMENT REPORT COMPLETE
