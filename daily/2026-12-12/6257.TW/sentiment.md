# Sentiment — 6257.TW (矽格 Sigurd Microelectronics) as of 2026-12-12

> 資料完整度偏低。Reddit、StockTwits 無法取得；yf 的 Yahoo 端點不可達；分析師與內部人資料僅有少量或空白回傳。下列結論信心低，不構成交易建議。

## Analyst consensus
目前 rec_summary 回傳 1 家 strongBuy、0 buy、0 hold、0 sell，為單一分析師樣本。最近 3 個期間（0m、-1m、-2m）數字完全相同，看不出評等變化。recommendations 工具回傳的內容與 rec_summary 相同，沒有可辨識的歷史升降評等紀錄。

目標價：WebSearch 的 Investing.com 頁面顯示 12 個月平均目標價 328 TWD，但同樣只有 1 位分析師，且頁面日期不明。近期目標價調整：DATA_UNAVAILABLE。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得，WebFetch 回報無法存取該網域。
- StockTwits：api.stocktwits.com 無法解析，該來源無資料。
- X / 新聞散戶討論：WebSearch 結果多為財經入口網站的技術面與基本面頁面，沒有可歸類為散戶情緒的貼文。
- 聲量（mention count）對比歷史基準：DATA_UNAVAILABLE。
- 散戶傾向：DATA_UNAVAILABLE。
- Themes（從新聞與公告整理，非社群貼文）：
  - AI、ASIC、矽光子與高速運算（HPC）訂單動能（WebSearch 引述的新聞標題，日期不明）。
  - 資本支出：2026 年資本支出預算 59.3 億 TWD，年增 25%；新竹竹東中興三廠預計 2026 年底前完工（新聞引述，發布時點需以原公告為準）。
  - 子公司格星股份現金增資與股東臨時會，有稀釋風險的討論（WebSearch 引述的 Goodinfo 新聞列表，12 月初公告，年份未確認）。

## Insider activity
yf insider 回傳空清單。無法判斷是「6 個月內無交易」還是資料缺漏，因此：
Net 6mo: DATA_UNAVAILABLE（無買賣金額、無職務別紀錄可引用）。

## Ownership shifts
major_holders 單一快照：
- 內部人持股約 7.87%
- 機構持股約 19.28%（流通股比例約 20.93%）
- 機構家數 82 家

機構持股趨勢（季度增減）：DATA_UNAVAILABLE，目前只有單點快照。

## 價格與日期核對（重要）
WebSearch 回傳的股價數字互相矛盾，且日期多為過往快照：
- 約 145.5 TWD，單日下跌約 9%（Goodinfo 頁面）
- 約 207 TWD，52 週區間 75.5 至 279.5 TWD（Investing.com 頁面）
- 約 159.5 TWD（2026 年 11 月初的 nstock 頁面）
- 其他頁面 173 至 247 TWD 不等

無法確認 2026-12-12 的收盤價，本報告不採用任何一個股價做估值判斷。

基本面數字的年份也需留意：「12 月營收 18.03 億、全年營收 195.87 億、年增 7.5%」對應的是 2025 年全年（新聞於 2026 年 1 月公布），不是 2026 年 12 月的最新數字。「前三季稅後獲利約 35.8 億、EPS 7.49」年份未標示。

單位換算核對：35.8 億 TWD ÷ EPS 7.49 TWD ≈ 4.78 億股隱含股數，量級合理。實際流通股數未從工具取得，此為粗估。

## Net sentiment score
Composite: **neutral（信心低）**

- 分析師面：偏多但樣本只有 1 位，權重低。
- 散戶面：無資料。
- 新聞面：AI 與 HPC 訂單敘事偏多；子公司現金增資與資本支出擴張偏中性或偏空（稀釋與現金流壓力）；股價走勢在不同快照之間矛盾，無法判讀。
- 內部人面：無資料。

Divergence flag: **DATA_UNAVAILABLE**。散戶傾向缺失，無法判斷是否與分析師傾向相反。

## 來源狀態
| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | 回傳，單一分析師，無歷史變化 |
| yf insider | 回傳空清單 |
| yf major_holders | 回傳，單一快照 |
| Reddit r/wallstreetbets、r/stocks | 無法存取 |
| StockTwits | 網域無法解析，需在 session 網路設定允許 |
| WebSearch（中文、英文） | 回傳，多為過往快照，日期不一致 |

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師 strongBuy | 1 | 家數（0m 期間） |
| 分析師 buy / hold / sell / strongSell | 0 / 0 / 0 / 0 | 家數 |
| 12 個月平均目標價（單一分析師） | 328 | TWD（日期不明） |
| 近期評等升降 | DATA_UNAVAILABLE | 不適用 |
| Reddit 提及數 | DATA_UNAVAILABLE | 篇數 |
| StockTwits 訊息數 / 多空比 | DATA_UNAVAILABLE | 則數 / 比率 |
| 散戶傾向 | DATA_UNAVAILABLE | 多 / 空 / 混合 |
| 內部人 6 個月淨買賣 | DATA_UNAVAILABLE | TWD 億 |
| 內部人持股比例 | 7.87 | % |
| 機構持股比例 | 19.28 | % |
| 機構家數 | 82 | 家 |
| 機構持股季度變化 | DATA_UNAVAILABLE | % |
| 2026 年資本支出預算 | 59.3 | TWD 億（新聞引述，年增 25%） |
| 綜合情緒 | 中性 | 信心：低 |
| 分歧旗標 | DATA_UNAVAILABLE | 是 / 否 |

SENTIMENT REPORT COMPLETE
