# Sentiment — QUBT as of 2026-12-29

## Analyst consensus
6 buy / 2 hold / 0 sell（strongBuy 0、strongSell 0）。過去四個月（-3m 至 0m）評級分布完全未變，無可見的升降評等紀錄（`recommendations` 回傳的數據與 `rec_summary` 相同）。
- 目標價變動：yf 工具未提供 target price 欄位，DATA_UNAVAILABLE。
- 外部搜尋提到的 Wedbush（Neutral，目標價 12 USD）與 Ascendiant（Buy）為 2025 年 12 月的舊資料，僅供背景，不計入本期共識。

## Retail social
- Reddit：DATA_UNAVAILABLE。r/wallstreetbets 與 r/stocks 搜尋的 WebFetch 被阻擋（無法連線至 reddit.com），無法取樣貼文與聲量。
- StockTwits：DATA_UNAVAILABLE。`api.stocktwits.com` 無法解析（域名不在本次工作階段允許清單內），需在網路設定中開放後才能重試。
- X / 新聞搜尋（WebSearch，可信度中等，為摘要而非原文）：
  - Tradestie 於 12/22 的零售情緒摘要描述 QUBT 為「強烈看多」，但同站的底部型態指標僅 23/100，兩者並不一致。
  - 12/3 有文章將股價上漲歸因於 NSA 發布的後量子密碼遷移建議，以及量子運算板塊情緒回升。
  - 12/9 Zacks 文章指 QUBT 為 Zacks Rank #4（Sell），但預估值呈上修趨勢。
  - TIKR 文章指股價 2026 年迄今下跌約 49%，並稱市值低於現金與投資總額；文章結論為燒錢速度放緩前不宜追買。
- 聲量：無法量化，DATA_UNAVAILABLE（缺少 Reddit / StockTwits 提及數，無法對比典型水準）。
- Themes（僅來自搜尋摘要）：板塊敘事（後量子密碼、量子運算熱潮）、現金價值與燒錢率、Zacks 量化評等偏空。
- 零售傾向：僅能取得單一聚合來源，標示為偏多，信心低。

## Insider activity
過去 6 個月（2026-06-29 至 2026-12-29）公開市場買賣：**淨額 0**（無公開市場買入或賣出紀錄）。
- 期間內僅有獎勵與衍生性證券轉換：CEO HUANG YUPING 於 2026-08-20 有股票獎勵與衍生性證券轉換（約 58 萬股，帳面金額約 476 萬至 523 萬 USD，屬薪酬性質，非買入）。
- 較近期且屬於賣出的紀錄（超過 6 個月窗口）：
  - General Counsel ROBERTS CHRISTOPHER BRUCE，2026-03-11 賣出 78,262 股，約 0.61M USD（均價 7.85）；同日前一天有衍生性證券轉換 40 萬股，約 2.74M USD（轉換價 6.85）。
  - COO BEGLIARBEKOV MILAN，2026-01-07 賣出 2,860 股，約 0.03M USD（11.85）。
- 董事於 2026-04-13 獲得股票獎勵（每人約 22,123 股，約 0.15M USD），屬例行董事薪酬。
- 結論：6 個月內無內部人公開市場買入；2026 年初至 3 月有數筆賣出紀錄，但時間已超出窗口，且金額相對小。

## Ownership shifts
- 內部人持股 12.1%、機構持股 48.7%、機構家數 443（單一快照）。
- 趨勢：DATA_UNAVAILABLE（工具僅回傳當期快照，無法比較季度變化）。

## Net sentiment score
Composite: **neutral**（信心：低）。
- 分析師面：偏多（6 買 / 2 持有 / 0 賣，且持續四個月未變）。
- 量化與基本面面：偏空（Zacks Rank #4，TIKR 指燒錢與現金價值問題）。
- 零售面：偏多但來源單一、無法驗證；Reddit 與 StockTwits 皆缺。
- 內部人面：中性（6 個月無公開市場交易）。

Divergence flag: **部分分歧**。分析師評級偏多，與量化評等（Zacks Sell）方向相反；零售聚合來源亦偏多，與量化及基本面偏空方向相反。因社群資料缺漏，不能確認零售與分析師是否真正背離，故標示為「部分」而非「是」。

SENTIMENT REPORT COMPLETE
