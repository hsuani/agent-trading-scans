# Sentiment — INTC as of 2026-12-20

資料可信度：Reddit 與 StockTwits 皆無法取得（見下方），社群面以 WebSearch 聚合頁為主，時效與樣本都偏弱。Yahoo 端點有 cookie/crumb 失敗與 proxy 403 訊息，但 yf 工具仍回傳資料，數值可用但需留意。

## Analyst consensus

截至 0m 期（yf rec_summary）：**14 buy（含 strongBuy 2）/ 33 hold / 1 sell**，共 48 家（strongSell 0）。

近四期趨勢（家數）：

| 期間 | strongBuy | buy | hold | sell | strongSell | 買方合計 (SB+B) |
|---|---|---|---|---|---|---|
| -3m | 1 | 14 | 32 | 1 | 1 | 15 |
| -2m | 1 | 11 | 36 | 1 | 0 | 12 |
| -1m | 2 | 12 | 34 | 1 | 0 | 14 |
| 0m | 2 | 12 | 33 | 1 | 0 | 14 |

Recent moves：yf 工具只回傳彙總家數，沒有個別券商升降評等明細，也沒有目標價資料，無法列出具體 upgrade/downgrade。近一個月買方家數持平，hold 減 1。WebSearch 聚合資料（日期不一，多為 12 月初至中旬）顯示：StockAnalysis 於 12/11 列示股價約 $54.65、共識 Hold、一年目標均價約 $88.71（低 $60、高 $160）；12/15 一篇文章提到 34 家 Hold。Piper Sandler 9 月首次評等為 neutral、目標約 $110。不同聚合站的目標價均價差異大（約 $97 至 $107），且多數頁面未註明日期，僅供參考。

## Retail social

- Reddit：**無法取得**。r/wallstreetbets 與 r/stocks 的 search.json 均被 WebFetch 拒絕（reddit.com 不可達），依規則 soft-fail。
- 替代來源（WebSearch 聚合，非當日原始貼文）：24/7 Wall St. 於 2026-11-02 的 Reddit 熱門股快照中 INTC 列入，情緒偏空，約 122 則留言、3.2K upvotes。此為唯一確認有日期的 2026 年 Reddit 訊號，且距報告日已超過一個月。
- StockTwits：**無法取得**。api.stocktwits.com 無法解析（DNS 失敗，疑為 session 網路白名單未放行），依規則 soft-fail，未重試。WebSearch 可見 StockTwits 文章（日期未確認，約 2026 年初）描述零售情緒偏多、「Retail Traders Feel Selloff Is Overdone」，另有一篇談及 foundry 裁員傳聞引發零售討論，情緒分歧。
- X：未取得可用資料。
- 聲量（qualitative）：無法與平常基準做量化比較。搜尋結果顯示 2026 年 12 月沒有可辨識的 INTC 社群熱度高峰報導，聲量應屬一般或偏低，但此判斷信心低。
- Themes（自聚合來源歸納）：
  - 代工（foundry）進展與客戶獲取，視為翻身關鍵。
  - 近期 PC 端指引偏弱，股價大跌後的風險與低估爭論。
  - 2027 年 Diamond Rapids 產品量產與 18A 成本下降，被視為後市催化劑。
  - 裁員與 foundry 重整傳聞，屬於負面敘事。

## Insider activity

6 個月窗口（2026-06-20 至 2026-12-20）：**買入約 $19.7M（USD，2 筆公開市場買進），賣出 $0**。

| 日期 | 內部人 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-11-02 | TAN LIP-BU | CEO | 買進 @ $64.73（間接持有） | 150,000 | 9.71 |
| 2026-08-11 | TAN LIP-BU | CEO | 買進 @ $95.00（間接持有） | 105,263 | 10.00 |
| 2026-10-30 | CHANDRASEKARAN NAGASUBRAMANIYAN | COO | 類型未標示（金額空白，疑為授予或歸屬） | 179,698 | — |
| 2026-07-30 | CHANDRASEKARAN NAGASUBRAMANIYAN | CTO | 類型未標示（金額空白） | 33,007 | — |

窗口外的參考紀錄：
- 2026-05-29，CTO Nagasubramaniyan 賣出 21,024 股 @ $118.28，約 $2.49M。
- 2026-05-01，Officer Miller 賣出 40,256 股 @ $99.53，約 $4.01M。
- 2026-02-02，Officer Miller 賣出 20,000 股 @ $49.05，約 $0.98M。
- 2026-01-26，CFO Zinsner 買進 5,882 股 @ $42.50，約 $0.25M。
- 2025-03-21，CEO Tan 獲授予 1,043,406 股 @ $23.96，約 $25.0M（授予，非市場買進）。

Notable：CEO Tan Lip-Bu 在 8 月與 11 月分兩次公開市場買進，股價區間約 $65 至 $95，是本窗口最明確的內部人買進訊號。CFO 在 2026-01 也有小額買進。5 月前後有 CTO、Officer 的賣出，但都在窗口之外。窗口內沒有賣出紀錄。

單位核對：150,000 × 64.73 ≈ 9.71M，105,263 × 95.00 ≈ 10.00M，與 yf 金額一致。

## Net sentiment score

**Composite：neutral 偏 bullish（信心：低至中）**

- 分析師面：neutral。48 家中 14 家買方、33 家 hold、1 家 sell，近期穩定，無明顯趨勢轉變。
- 內部人面：偏 bullish。CEO 兩次公開買進合計約 $19.7M，窗口內無賣出。
- 零售面：無法定量。唯一有日期的 Reddit 訊號（2026-11-02）偏空，StockTwits 資料日期不明且偏多，整體分歧、資料不足。
- 股東結構：機構持股 69.1%（占流通股約 79.3%），機構數 4,551 家，內部人持股 12.9%。僅有單期快照，無法判斷機構集中度趨勢。

**Divergence flag：否（資料不足，部分分歧）。** 分析師面為中性，與零售面的明確方向無法比較，因為 2026-12 零售資料缺失。內部人買進與 11 月 Reddit 偏空快照方向相反，這是較弱的分歧訊號，可能值得後續 Phase 追蹤，但目前樣本不足以下結論。

資料缺口與後續建議：
1. Reddit 與 StockTwits 在本 session 不可用。若要補足零售面，需於網路設定放行 reddit.com 與 api.stocktwits.com，或改由其他授權來源取得。
2. yf 無目標價與個別評等變動明細，建議補抓分析師逐筆評等資料。
3. 機構持股僅有快照，無趨勢資料。

SENTIMENT REPORT COMPLETE
