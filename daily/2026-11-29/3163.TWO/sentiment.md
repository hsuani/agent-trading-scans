# Sentiment — 3163.TWO (波若威) as of 2026-11-29

**注意：本次資料大部分來源失效，報告可信度低。**

## Analyst consensus
資料不足，無法給出 buy / hold / sell 分布。
- `yf 3163.TWO recommendations` 與 `rec_summary` 皆回傳空陣列 `[]`。
- yfinance 的 cookie/crumb 取得失敗（ConnectionError），空陣列可能是抓取失敗，不一定代表該股無券商覆蓋。
- 近期升降評等與目標價變動：無資料。
- 網路搜尋未找到 2026 年 11 月的券商評等或目標價資訊。

## Retail social
- Reddit（r/wallstreetbets、r/stocks）：無法取得。WebFetch 回傳 "unable to fetch"，依規則軟失敗，未納入判斷。
- StockTwits：無法取得。`api.stocktwits.com` DNS 解析失敗（ENOTFOUND）。
- X / 新聞聲量：WebSearch 僅找到一則 2025 年 11 月的舊聞（鉅亨網強勢股清單，列出波若威為上櫃量大上漲股），無法代表當前情緒。2026 年 11 月沒有可用的個股觀點或討論。
- 聲量相對典型水準：無法判斷。
- 主題：無資料，無法歸納。
- 散戶傾向：無法判斷（不偏多、不偏空，僅為資料缺失）。

## Insider activity
Net 6mo：無法計算。`yf 3163.TWO insider` 回傳空陣列，與 yfinance 認證失敗並存，無法確認是否真的無內部人交易。
- Notable：無。

## Ownership snapshot（單一時點，無法判斷趨勢）
| 指標 | 數值 |
|---|---|
| 內部人持股比例 | 11.26% |
| 機構持股比例（占總股本） | 10.31% |
| 機構持股比例（占流通股） | 11.62% |
| 機構數量 | 25 |

- 機構持股偏低，約一成，且只有 25 家機構，集中度不高。
- 內部人持股約一成，屬於中等水準。
- 沒有歷史資料，無法判斷近期增減。

## Net sentiment score
Composite: **neutral（信心低）**。
- 分析師端：無資料。
- 散戶端：無資料。
- 內部人端：無資料。
- 唯一有數值的是持股結構，無法直接推出情緒方向。

Divergence flag: **無法判定**。缺少分析師與散戶兩端的資料，不能比較兩者傾向是否相反。

## DATA_UNAVAILABLE 備註
yf recommendations/rec_summary/insider 皆為空陣列且與連線失敗並存；Reddit、StockTwits 無法取得；信心低。

SENTIMENT REPORT COMPLETE
