# Sentiment — INTC as of 2026-11-29

注意: 本次資料嚴重不足。yf 工具因無法連上 fc.yahoo.com 而回傳空值, Reddit 與 StockTwits 直接抓取失敗, 下列結論多數只能依賴零散的網路搜尋結果, 信心偏低。

## Analyst consensus

本次 yf rec_summary 與 recommendations 皆回傳空陣列, 無法取得精確的 buy/hold/sell 家數。

替代來源 (網路搜尋, 日期不一):
- Benzinga 彙整共識為 Neutral。
- Piper Sandler 以 Neutral 首次覆蓋, 認為前段漲幅已使上行空間有限。
- JPMorgan (Harlan Sur) 於 10 月由 Underweight 升至 Neutral。
- 目標價分歧極大: Fintel 平均 12 個月目標價約 97.06 USD, 最高 168.00 USD (該頁日期為 11/2, 價格欄位空白, 時效性偏低); Stockchase 的分析師目標價為 53.77 USD, 接近當時股價。
- Fintel 分析師情緒分數 70.00 (偏多), 內部人情緒分數 59.57。

近期股價事件 (依 Trefis 摘要, 未經獨立驗證): 10/30 財報後單日大跌約 28.6%, 11/5 再跌約 10.3%, 原因包含第四季展望偏弱。11/11 單日上漲約 7.5%, 無明確公司新聞。11/18 收盤約 54.67 USD。

## Retail social

- Reddit: 直接 WebFetch 失敗, r/wallstreetbets 與 r/stocks 無法取得近期貼文。替代搜尋顯示的是舊文, 無法確認近期 tilt。
- StockTwits: api.stocktwits.com DNS 解析失敗, 本次未取得資料。
- X / 新聞: 搜尋結果中有 AltIndex 文章稱 INTC 提及數 3,511 次、較前期增加 354%, 但文章日期不明, 且其價格 (約 66.78 USD) 與其他近期數字不一致, 無法採信為本週數據。另一份 247wallst 頁面同時出現「看空 Reddit 聲量飆升」的標題, 與前述聲量數據方向不同, 顯示來源時間點互相衝突。
- 聲量: 無法做出可靠的相對於常態的比較。定性判斷為「偶發高聲量、事件驅動」, 不是持續性的高聲量。
- 散戶 tilt: 無法判定。

## Insider activity

yf insider 回傳空值, 以下來自 SEC Form 4 的搜尋結果, 資料不完整:

| 日期 | 人員 | 職稱 | 交易 | 金額 (USD M) | 備註 |
|---|---|---|---|---|---|
| 2026-02-02 | April Miller (Boise) | EVP | 賣出 20,000 股 @ 49.05 | 約 0.98 | 約減持其持股 15% |
| 2026-11-02 (申報 11-04) | Lip-Bu Tan | CEO | 150,000 股 @ 64.73, 代碼 "P" (買進) | 約 9.71 | 透過家族信託持有; 附註卻描述為賣出, 內容矛盾, 需以 EDGAR 原文核實 |
| 2026-08-14 | Lip-Bu Tan | CEO | 申報存在, 交易細節未取得 | 未知 | 無法判斷買或賣 |
| 2026-10-30 | 未具名 | 未知 | RSU 轉換與代扣, 代扣價 65.99 | 未知 | 通常非公開市場交易 |

6 個月淨額: 已知賣出約 0.98M USD, 已知買進約 9.71M USD (若 11-02 的 "P" 代碼正確)。因其他交易未取得, 無法計算完整淨額, 只能判定「已知部分偏向買進, 但資料不完整」。

## Ownership shifts

本次 major_holders 未取得資料, 無法判斷機構持股集中度的趨勢。

## Net sentiment score

綜合判斷: **中性 (neutral), 信心低**。

- 分析師面: 共識為 Neutral, 目標價分歧極大, 中性偏多。
- 內部人面: 已知部分偏多 (CEO 買進若屬實), 但資料不完整。
- 散戶面: 無可靠的近期資料, 無法評估。
- 價格動能: 財報後大幅下跌後部分反彈, 偏弱勢但有修復跡象。

Divergence flag: **無法判定**。

資料缺口: yf cookie/crumb 連線失敗 (影響 rec_summary、recommendations、insider、major_holders); Reddit 直接抓取被阻擋; api.stocktwits.com 未在允許網域內; Tan 2026-11-02 Form 4 代碼與附註矛盾, 需以 EDGAR 原文確認。

SENTIMENT REPORT COMPLETE
