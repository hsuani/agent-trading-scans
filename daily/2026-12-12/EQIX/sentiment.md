# Sentiment — EQIX as of 2026-12-12

> 資料截止: 工具資料最新至 2026-12-02 (insider), 分析師評級為當期快照; WebSearch 最新一筆為 2026-12-08。系統當日為 2026-12-11, 報告日期 2026-12-12 晚於系統日, 以上為實際可取得的最新資料。

## Analyst consensus
yf rec_summary (當期): 33 家 = 6 Strong Buy / 22 Buy / 5 Hold / 0 Sell / 0 Strong Sell, 買入占比約 85%, 賣出 0。
近四期趨勢 (-3m 至 0m): 總家數 34 → 35 → 34 → 33; Buy+Strong Buy 合計 28 → 30 → 29 → 28; Hold 6 → 5 → 5 → 5。整體評級分布穩定, 近兩個月 Buy 家數微降 2 家, 無評級下調至 Sell。

近期動向 (WebSearch, 2026 年 12 月):
- TD Cowen (Michael Elias) 於 2026-12-08 給予目標價 $1,117 (Quiver Quantitative 來源)。
- Investing.com 平均 12 個月目標價約 $1,235, 高點 $1,380、低點 $1,100。
- Quiver 另列 JPMorgan $1,350、Citigroup $1,320 (皆為 10 月底資料, 屬較舊動向)。
- 最近可得股價為 2026-11-26 的 $978.22, 距一致目標價仍有明顯上行空間 (以截至 11-26 的價格推算, 非當週價格)。
- 注意: 不同來源家數不同 (yf 33 家 vs Investing.com 32 家), 且 Raymond James "$250" 目標價疑為資料錯誤, 不採用。
- yf recommendations 工具回傳內容與 rec_summary 相同, 未提供逐筆評級升降級紀錄, 因此個別 upgrade/downgrade 明細 DATA_UNAVAILABLE。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 抓取被擋 (WebFetch 無法連線 www.reddit.com), DATA_UNAVAILABLE。
- StockTwits: 網域無法解析 (api.stocktwits.com 未在允許網路內), DATA_UNAVAILABLE。
- X / 新聞社群: WebSearch 兩次查詢皆未找到 2026 年 12 月的散戶貼文, 僅有新聞聚合與分析師目標價文章, 無法判定散戶口吻。
- 散戶聲量 (buzz volume) 相對常態: DATA_UNAVAILABLE。
- 散戶傾向 (bullish / bearish / mixed): DATA_UNAVAILABLE。
- 主要議題 (themes): DATA_UNAVAILABLE。僅能從新聞標題看到的主流敘事為 AI 基礎設施需求與資料中心擴張, 但這屬於媒體敘事, 不是散戶情緒證據。

## Insider activity
過去 6 個月 (2026-06-11 至 2026-12-11) 以 yf insider 逐筆金額計算:
- 公開市場買入 (open-market buy): 0 筆, $0.00M。
- 有金額的賣出: 9 筆, 合計約 $5.46M。
- 無金額的紀錄 (多為股份歸屬或稅扣性質, 推測, 未經工具確認): 另有若干筆, 未計入金額。

主要交易 (有金額, USD):

| 日期 | 人員 | 職稱 | 性質 | 股數 | 金額 (USD M) |
|---|---|---|---|---|---|
| 2026-08-03 | PAISLEY CHRISTOPHER B. | Director | 賣出 @ ~$1,019 | 4,000 | 4.08 |
| 2026-09-04 | PALADIN MICHAEL SHANE | Officer | 賣出 @ ~$1,035 | 307 | 0.32 |
| 2026-11-06 | PLETCHER KURT | Officer | 賣出 @ ~$1,014 | 198 | 0.20 |
| 2026-12-02 | ABDEL RAOUF F | Officer | 賣出 @ ~$1,001–1,021 | 155 | 0.16 |

其他 5 筆有金額賣出 (PLETCHER、PALADIN、PAISLEY 等) 合計約 $0.71M。

重點觀察:
- 6 個月內沒有 CEO (ADAIRE FOX-MARTIN) 或 CFO (KEITH TAYLOR) 的賣出紀錄。CEO 最近一次有金額賣出為 2026-06-02 (約 $3.10M), 已超出 6 個月窗口。
- 最大單筆為董事 PAISLEY 於 2026-08-03 賣出約 $4.08M, 為窗口內金額最大的交易。
- 2026-12-02 多名高階人員在相近價格區間 (約 $1,001–1,021) 賣出, 可能為既定交易計畫 (10b5-1) 或同一時點的行權後出售, 工具未提供計畫標記, 無法確認。
- 內部人只賣不買, 與分析師全面偏多形成張力, 但內部人賣出在大型股中常見於薪酬與多元化配置, 單看不足以推斷方向。

## Ownership shifts
- 機構持股: yf major_holders 回傳 institutionsPercentHeld = 1.01006 (即約 101%), 超過 100%, 屬明顯資料異常, 不採用為結論。
- 內部人持股 (insidersPercentHeld): 約 0.29%。
- 機構家數 (institutionsCount): 1,998。
- 機構持股變化趨勢 (季度比較): DATA_UNAVAILABLE (工具僅提供單一時點快照)。
- 結論: 股權集中度無法從現有資料判斷趨勢; 機構家數 1,998 顯示持股分散, 但 101% 數字需待來源修正。

## Net sentiment score
- 分析師面: 偏多 (高信心)。當期 85% Buy, 0 Sell, 目標價中位數高於近期股價。
- 內部人面: 偏空 (中信心)。6 個月內僅賣出、無買入, 但金額與人員分布顯示多為例行性配置。
- 散戶面: 無資料 (DATA_UNAVAILABLE)。
- 綜合: 中性偏多 (信心低至中)。理由: 分析師共識強且穩定, 內部人賣出雖一面倒但規模相對市值不大, 散戶端完全缺席, 綜合分數不應視為完整的情緒判斷。

Divergence flag: 無法判定 (散戶資料缺失)。
- 分析師與內部人方向不一致 (分析師偏多、內部人只賣不買) 是可觀察的張力, 但這不是散戶與分析師的背離。
- 若日後補到散戶資料, 才能判斷 retail tilt 是否與分析師相反。

此報告僅彙整情緒資料, 不構成交易建議。

## Metrics table

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| 分析師家數 (總) | 33 | 家 (yf rec_summary) |
| Strong Buy + Buy 占比 | 85% | 28 / 33 |
| Hold 家數 | 5 | 家 |
| Sell + Strong Sell 家數 | 0 | 家 |
| 近 3 個月總家數變化 | 34 → 33 | 家 |
| 最新評級動向 | TD Cowen, PT $1,117 (2026-12-08) | USD 目標價 |
| 一致目標價均值 (Investing.com) | ~$1,235 | USD |
| 最近股價 (2026-11-26) | $978.22 | USD (非當週) |
| 6 個月內部人買入 | 0 | 筆 / $0.00M |
| 6 個月內部人賣出 (有金額) | 9 筆 / $5.46M | USD M |
| 6 個月內最大單筆賣出 | PAISLEY, $4.08M (2026-08-03) | USD M |
| CEO / CFO 6 個月內賣出 | 0 | 筆 (CEO 最近有金額賣出為 2026-06-02) |
| 內部人持股 | ~0.29% | % |
| 機構持股 (異常) | 101.0% | % (疑似資料錯誤, 不採用) |
| 機構家數 | 1,998 | 家 |
| Reddit 提及 / 情緒 | DATA_UNAVAILABLE | — |
| StockTwits 提及 / 情緒 | DATA_UNAVAILABLE | — |
| X / 新聞社群情緒 | DATA_UNAVAILABLE | — |
| 散戶聲量相對常態 | DATA_UNAVAILABLE | — |
| 綜合情緒 | 中性偏多 (信心低至中) | — |
| 散戶與分析師背離 | 無法判定 | — |

SENTIMENT REPORT COMPLETE
