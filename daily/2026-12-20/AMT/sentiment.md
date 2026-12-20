# Sentiment — AMT as of 2026-12-20

## Analyst consensus
yfinance rec_summary（當期）：23 buy（7 strongBuy + 16 buy）/ 3 hold / 0 sell。過去 3 個月變化很小：buy 由 15 增至 16，hold 維持 3，sell 恆為 0。

近期評等動態：
- Mizuho 由 Neutral 升評為 Outperform，目標價由 $189 上調至 $205，理由是部分負面因素已反映在股價中，且數據中心業務被低估（發布日期於搜尋結果中不明確）。
- RBC 維持 Hold，目標價 $195（2026-04-30）。
- 第三方共識頁面顯示 21 buy / 4 hold / 0 sell，平均 12 個月目標價約 $215，與 yfinance 計數略有出入（不同來源計數口徑不同）。
- yfinance `recommendations` 工具回傳內容與 rec_summary 相同，未提供逐筆升降評等明細，因此無法確認更完整的升降評等時間序列。
- 價格參考：Fox Business 報價頁列 2026-12-10 收盤 $190.64（次級來源）。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 回傳「unable to fetch」，視為 soft-fail，無法列出樣本討論串或計算情緒傾向。
- StockTwits：無法取得。api.stocktwits.com DNS 解析失敗（ENOTFOUND），需於 session 網路設定中放行，目前未使用。
- X / 新聞輿情：WebSearch 僅回傳分析師觀點與財經媒體文章（Yahoo Finance、Barchart、Investing.com 等），未找到可辨識的散戶貼文。提及量無法與歷史基準比較，屬資料缺口。
- 散戶情緒傾向：無法判定（bullish / bearish / mixed 皆無足夠樣本）。
- 主題：無可靠散戶主題。媒體側反覆出現的敘事為「防禦型 REIT，波動期相對穩定」與「數據中心／5G 成長」，但這些是媒體與分析師論述，不是散戶輿情。

## Insider activity
統計區間：2026-06-20 至 2026-12-20（6 個月）。僅計公開市場買賣，排除 Stock Award / Gift 等非市場交易。

Net 6mo: $0.50M buys, $1.32M sells（淨賣出約 $0.82M）

| 日期 | 人員 | 職位 | 類型 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-21 | Kalathur Rajesh | Director | 買進 @ $177.00 | 2,829 | 0.50 |
| 2026-07-29 | Meyer Robert Joseph Jr | Officer | 賣出 @ $178.89 | 5,000 | 0.89 |
| 2026-07-29 | Dowling Ruth T | General Counsel | 賣出 @ $169.54–174.96 | 1,791 | 0.31 |
| 2026-10-30 | Font Juan Hernandez | Officer | 賣出 @ $189.63 | 592 | 0.11 |

備註：
- 唯一買方為董事 Kalathur，金額 $0.50M，為區間內唯一的公開市場買進。
- 賣方為 CEO 以外的高階主管（Meyer、Dowling、Font）。CEO Vondran 與 CFO Smith 在 6 個月內無公開市場賣出紀錄（兩人的大額交易集中在 2026-02 至 2026-03，已超出區間）。
- 金額計算抽查：2,829 × $177.00 ≈ $0.50M，吻合；5,000 × $178.89 ≈ $0.89M，吻合。
- 2026-02 至 2026-03 的大額賣出（Noel、Vondran、Smith，合計數百萬 USD）多與衍生性證券行權同時發生，且不在本區間內。

## Ownership shifts
- 機構持股：98.0%（institutionsCount 2,421）。
- 內部人持股：0.1%。
- 趨勢：工具僅提供當期快照，無法判定機構集中度的季度變化方向。

## Net sentiment score
Composite: **偏多（bullish-leaning）**，信心：**中低**。

依據：
- 分析師面偏多，23 buy / 3 hold / 0 sell，無賣出評等，Mizuho 近期升評。
- 內部人面中性偏空：6 個月淨賣約 $0.82M，但多為高階主管在 $169–189 區間的減持，且有一筆董事買進；金額相對公司規模不大，訊號強度有限。
- 散戶面無資料，故綜合分數的信心受限，無法做散戶與分析師的交叉驗證。

Divergence flag: **無法判定（no）**。散戶傾向資料缺失，無法確認是否與分析師傾向相反。若日後取得 Reddit 或 StockTwits 資料，應重新評估此旗標。

資料限制：
- Reddit 與 StockTwits 無法取得（見上）。
- yfinance 之 Yahoo 端點於本 session 遭 proxy 403 阻擋（cookie/crumb 取得失敗），但 rec_summary、insider、major_holders 仍回傳資料；recommendations 與 rec_summary 內容相同，無法交叉驗證逐筆歷史。
- WebSearch 的分析師共識與評等日期多不明確，評等變動時點應以即時來源確認。

SENTIMENT REPORT COMPLETE
