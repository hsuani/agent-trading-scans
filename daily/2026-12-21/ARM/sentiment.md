# Sentiment — ARM as of 2026-12-21

資料截止說明：今日為 2026-12-20，分析日 2026-12-21。insider 資料最後一筆為 2026-11-19；institutional 持股為 2026-09-30 (13F)；分析日之後的資料一律視為未知。

## Analyst consensus

rec_summary（期間 0m，共 44 家）：8 strong buy / 22 buy / 13 hold / 1 sell / 0 strong sell。
Buy 側（strong buy + buy）占 30/44 ≈ 68%，hold 占 30%，sell 占 2%。

近三個月趨勢（rec_summary 歷史期）：

| 期間 | Buy 側 | Hold | Sell 側 |
|---|---|---|---|
| 0m（現在） | 30 | 13 | 1 |
| -1m | 29 | 14 | 1 |
| -2m | 28 | 14 | 1 |
| -3m | 29 | 12 | 2（含 1 strong sell） |

評論：評級結構近三個月幾乎持平，buy 側維持約 28–30 家，hold 在 12–14 家之間小幅波動，沒有明顯集體升降評等的跡象。

近期評等異動：本次未呼叫 `recommendations` 工具，無法列出逐筆升降評與目標價變動日期。WebSearch 摘要提到 HSBC 升評至 buy（目標價 $205，約 2026-03）、Morgan Stanley 降評（時間未確認）與 Bernstein 目標價 $300，但這些均未能與原始日期逐一核對，僅列為未驗證線索。

目標價：WebSearch 摘要引用一則 2026-12-16 的分析彙整，平均一年目標價約 $267.73，宣稱隱含約 71% 上行空間。這隱含股價約 $157，與 2026-11-19 CFO 賣出價 $189.73 不一致，我無法確認分析日的實際股價，因此不採用此上行空間數字作為結論。

## Retail social

- Reddit（r/stocks、r/wallstreetbets）：WebFetch 兩個 search.json 端點均被工具拒絕（無法存取 www.reddit.com），本次無 Reddit 樣本，依規則軟性略過。
- StockTwits：本次未呼叫（不在本次指定來源內），無資料。
- X / 新聞聲量：WebSearch 僅回傳少量文章，多數為 2025 年或 2026 年初的舊聞，無法判斷 12 月的散戶聲量相對於平常的高低。
- 可取得的散戶色彩（僅限媒體與聚合站，非原始散戶貼文）：2026-12-03 一則 TradingKey 文章提醒股價對機構去槓桿與科技股回檔時的盤中賣壓特別敏感；2026-01-07 的 Motley Fool 文章回顧 2025 年 12 月股價下跌近 20%，屬歷史事件。
- 主要主題（由有限來源歸納）：估值偏高、SoftBank 持股比重大、對 AI 資本支出情緒敏感。
- 散戶整體傾向：無法判定（資料不足），信心極低。

## Insider activity

6 個月窗口（2026-06-21 至 2026-12-21）內，以有明確價格的公開市場交易計算：

- 賣出：約 $8.79M（4 筆，全部為 CFO Jason E. Child 與 Officer Richard Grisenthwaite）
- 買入：$0（公開市場買進無）
- 授予（Grant）：CEO René Haas 於 2026-08-31 取得 64 股（約 $15K，數額極小，屬例行授予）

明細重點：
- CFO Jason E. Child：2026-08-27 以 $255.33 賣出 10,400 股（約 $2.66M）；2026-09-21 以 $300.00 賣出 10,400 股（約 $3.12M）；2026-11-19 以 $189.73 賣出 10,400 股（約 $1.97M）。同一人在 2026-03 至 2026-05 亦多次以 $148–$226 區間賣出，屬持續性賣出。
- Officer Richard Grisenthwaite：2026-11-17 以 $180.40 賣出 5,762 股（約 $1.04M）。
- 2026-11-16 另有多筆無價格的交易（CFO、William Abbey、Spencer Collins、Charlotte Eaton 等），工具未標示交易類型，可能為歸屬或稅務扣繳相關，無法確認為市場賣出，已排除於淨額計算之外。
- 窗口外（2026-06-01 至 06-02 有賣出，合計超過 $7M）未納入計算。

評論：窗口內無任何公開市場買進，賣出集中於 CFO。在部分交易中，賣價高於近期水準，但 11 月的賣價已回落至 $180–$190 區間。部分賣出可能屬 10b5-1 預定計畫，但工具無法確認，本報告不做此假設。

## Ownership shifts

- insidersPercentHeld：0.076%（內部人持股極低）
- institutionsPercentHeld：95.8%，institutionsCount：1,315 家
- 前十大機構持股合計約 3.83%（逐家：Invesco 1.24%、DZ Bank 0.46%、Morgan Stanley 0.36%、Goldman Sachs 0.33%、Capital Research 0.30%、Van Eck 0.28%、Arrowstreet 0.26%、BlackRock 0.21%、FMR 0.20%、Capital International 0.19%）。
- 前十大近一季（2026-09-30）持股變化：增持 6 家（Morgan Stanley +76%、Capital Research +35%、Goldman +21%、Van Eck +13%、BlackRock +9%、Invesco +3%），減持 4 家（FMR -46%、Arrowstreet -33%、DZ Bank -25%、Capital International 約持平）。
- 結論：機構持股集中度低（前十大僅約 4%，但總機構佔比極高，屬廣泛分散），近一季增減混合，無單一方向的明顯趨勢。資料為 9 月底快照，距分析日已逾一季，需留意時效。

## Net sentiment score

- 分析師（analyst）：偏多（bullish）。68% buy 側，無 sell 趨勢惡化，信心：中高。
- 內部人（insider）：偏空（bearish）。6 個月無公開市場買進，約 $8.8M 賣出，集中於 CFO。信心：中（可能含預定計畫）。
- 機構（institutional）：中性（neutral）。持股廣泛，近一季增減混合，且資料已陳舊。信心：低。
- 散戶（retail）：無法判定。Reddit 與 StockTwits 無資料，僅有媒體色彩。信心：極低。

綜合分數：中性（neutral），信心低。分析師偏多的訊號被內部人持續賣出與缺乏散戶資料所抵銷，且機構資料已超過一季。

Divergence flag：是（分析師與內部人方向相反）。分析師 68% 買進，但 CFO 於 2026-09 至 11 月持續賣出，這一落差值得後續追蹤。散戶與分析師的落差因缺乏散戶資料無法判定，旗標不適用。

## 指標摘要

| 指標 | 數值 | 單位 / 備註 |
|---|---|---|
| Analyst buy 側占比（strong buy + buy） | 68% (30/44) | 家數比例 |
| Analyst hold 占比 | 30% (13/44) | 家數比例 |
| Analyst sell 側占比（sell + strong sell） | 2% (1/44) | 家數比例 |
| 近三個月 buy 側變化 | 29 → 30 | 家數 |
| 6 個月內部人公開市場買進 | $0 | USD M |
| 6 個月內部人公開市場賣出 | $8.79 | USD M |
| 6 個月內部人淨買入（買 − 賣） | -$8.79 | USD M |
| 內部人持股比例（insidersPercentHeld） | 0.076% | 占流通股 |
| 機構持股比例（institutionsPercentHeld） | 95.8% | 占流通股 |
| 機構家數（institutionsCount） | 1,315 | 家 |
| 前十大機構合計持股 | 3.83% | 占流通股 |
| 前十大近一季淨增減 | 增 6 / 減 4 | 家數（2026-09-30） |
| 散戶 Reddit 樣本數 | 0 | 工具被拒 |
| 散戶整體傾向 | 無法判定 | — |
| 綜合情緒 | 中性（信心低） | — |
| Divergence flag | 是（分析師 vs 內部人） | — |

SENTIMENT REPORT COMPLETE
