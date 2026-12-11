# Sentiment — AMT as of 2026-12-12

資料來源狀態：Reddit（r/wallstreetbets、r/stocks）與 api.stocktwits.com 皆無法存取，列為 DATA_UNAVAILABLE。X 類即時討論在可用的 WebSearch 結果中找不到 2026-12 附近的內容。本報告的散戶面資料缺失，綜合評分因此主要依賴分析師與內部人資料。

## Analyst consensus
yf rec_summary（當期）：7 Strong Buy + 16 Buy = 23 買進 / 3 Hold / 0 Sell（共 26 家）。

近四個月評等分布幾乎不變：買進家數由 15 增至 16（-2m 至 -1m 間增加 1 家），無賣出評等。

近期動向（WebSearch，日期未明確標示，可信度中等）：
- Mizuho 由 Neutral 升為 Outperform，目標價 $205，理由為塔類本業與 data center 業務。
- RBC 維持 Hold，目標價 $195（2026 年春季資料）。
- UBS 維持 Buy，目標價由 $260 下修至 $254（2026-01 資料）。
- 另一聚合站顯示 22 Buy / 3 Hold / 0 Sell，目標價區間 $188–$260，與 yf 數字略有差異（來源統計口徑不同）。

## Retail social
- Reddit：DATA_UNAVAILABLE（r/wallstreetbets、r/stocks 皆封鎖）。
- StockTwits：DATA_UNAVAILABLE（DNS 解析失敗，需於 session 網路設定允許該 host）。
- X / 新聞散戶聊天：WebSearch 結果多為 2025 至 2026 年中的聚合分析文章與舊論壇內容，無法確認 2026-12 的散戶 tilt，不採用。
- 散戶資金流（第三方，非社群來源）：一份 2026-07 的週報顯示小型投資人淨流出約 297 單位、機構淨流入約 728 單位，屬較舊資料，僅供參考。
- Buzz 量：DATA_UNAVAILABLE（無法與一般水準比較）。
- Themes：無可靠樣本，不列。

## Insider activity
統計窗口：2026-06-12 至 2026-12-12（近 6 個月）。金額單位為 USD（M）。

| 日期 | 內部人 | 職稱 | 交易 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-21 | Rajesh Kalathur | Director | 買進 @ $177.00 | 2,829 | 0.50 |
| 2026-07-29 | Robert Joseph Meyer Jr. | Officer | 賣出 @ $178.89 | 5,000 | 0.89 |
| 2026-07-29 | Ruth T. Dowling | General Counsel | 賣出 @ $169.54–$174.96 | 1,791 | 0.31 |
| 2026-10-30 | Juan Hernandez Font | Officer | 賣出 @ $189.63 | 592 | 0.11 |

合計：買進 $0.50M（1 筆，董事）；賣出 $1.32M（3 筆，非 CEO/CFO）。Net 6mo：約 -$0.82M（淨賣出，金額小）。

未列入淨額：2026-10-01 與 2026-03 之 Stock Award（授予股票，非市場交易）；2026-05-28 贈與。2026-02 至 2026-03 CEO Vondran、COO Noel、CFO Smith 之大額行權賣出（約 $6–8M/筆）已超出 6 個月窗口，不計入。CEO / CFO 在窗口內無公開市場交易。

## Ownership shifts
- 機構持股：98.0%（institutionsCount 2,423 家）。
- 內部人持股：0.1%。
- 趨勢（季度間變化）：yf 工具僅回傳當期快照，DATA_UNAVAILABLE。

## Net sentiment score
Composite：**偏多 / 中性偏多（信心：低至中）**

依據：
- 分析師面：偏多，23/26 買進，無賣出，信心高。
- 內部人面：小幅淨賣出（約 -$0.82M），但有一筆董事買進；大額賣出多屬行權後變現，信心中，偏向中性。
- 散戶面：DATA_UNAVAILABLE，不計分。
- 因散戶資料缺失，綜合分數僅反映專業面，信心降為低至中。

Divergence flag：**無法判定（DATA_UNAVAILABLE）**。分析師偏多，但散戶 tilt 無資料，無法確認是否背離。若後續取得 Reddit 或 StockTwits 資料，再重新評估。

## Metrics

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師 Buy（含 Strong Buy） | 23 | 家 |
| 分析師 Hold | 3 | 家 |
| 分析師 Sell | 0 | 家 |
| 近 3 個月買進家數變化 | +1（15→16） | 家 |
| 目標價區間（聚合站） | $188–$260 | USD |
| 內部人 6mo 買進 | 0.50 | USD M（1 筆） |
| 內部人 6mo 賣出 | 1.32 | USD M（3 筆） |
| 內部人 6mo 淨額 | -0.82 | USD M |
| 機構持股比例 | 98.0% | % |
| 內部人持股比例 | 0.1% | % |
| Reddit 提及 / tilt | DATA_UNAVAILABLE | — |
| StockTwits 提及 / tilt | DATA_UNAVAILABLE | — |
| 散戶綜合 tilt | DATA_UNAVAILABLE | — |
| 綜合情緒 | 偏多 / 中性偏多 | 信心：低至中 |
| Divergence flag | DATA_UNAVAILABLE | — |

資料附註：yf 工具的 cookie 與 crumb 取得失敗（Yahoo 網域被代理封鎖），但 recommendations、rec_summary、insider、major_holders 四個端點皆有回傳值。insider 金額已驗算（例：2,829 股 × $177.00 ≈ $500,733）。

SENTIMENT REPORT COMPLETE
