# Sentiment — SO as of 2026-12-29

> 資料可得性：Reddit、StockTwits 直接端點均無法取得（見下方），X/新聞僅有聚合站摘要。yf 的 `recommendations` 與 `rec_summary` 回傳相同的四期彙總，無個別評等變動歷史，故升降評等明細為 DATA_UNAVAILABLE。資料最新日期約為 2026-12-22（內線交易最後一筆 2026-12-21）。

## Analyst consensus

目前彙總（yf rec_summary，0m）：23 家分析師，Strong Buy 1 / Buy 7 / Hold 12 / Sell 2 / Strong Sell 1，換算為買進側 8（約 35%）、持有 12（約 52%）、賣出側 3（約 13%）。

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 買進側 / 持有 / 賣出側 |
|---|---|---|---|---|---|---|
| 0m（目前） | 1 | 7 | 12 | 2 | 1 | 8 / 12 / 3 |
| -1m | 1 | 7 | 12 | 2 | 1 | 8 / 12 / 3 |
| -2m | 1 | 7 | 13 | 2 | 1 | 8 / 13 / 3 |
| -3m | 1 | 6 | 14 | 2 | 0 | 7 / 14 / 2 |

近三個月趨勢：買進側增加 1 家、持有減少 2 家、賣出側增加 1 家，屬於評等分歧擴大而非明確轉向。

近期調整（聚合網站摘要，日期不明，信心低）：
- Evercore ISI 於 2026-03-05 升至 Outperform；KeyBanc 於 2026-03-04 升至 Sector Weight。
- Morgan Stanley 由 Equal Weight 降至 Underweight（摘要僅寫「mid-December」，年份未能確認）。
- UBS、JP Morgan 維持 Neutral 並下調目標價（日期不明）。
- Investing.com 聚合頁：20 家、7 買 / 14 持有 / 3 賣，平均 12 個月目標價約 100.88（範圍 79 至 114），日期不明。
- Benzinga 韓文頁面提及 Morgan Stanley 於 2026-08-21 設定目標價 89。

股價參考：Trefis 摘要顯示 2026-12-22 約 92.81。內線賣出價落在 82 至 97 區間，與目前價位接近。

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：WebFetch 無法連線（Reddit 端點被拒），本次無樣本。Tilt：DATA_UNAVAILABLE。
- StockTwits：api.stocktwits.com DNS 解析失敗，需於 session 網路設定中允許該網域後才能取得。聚合站 AltIndex 摘要顯示約每日 11 則提及、較三個月前大幅增加（約 1000%），情緒讀數 0/100 偏空；但此為第三方估算，口徑不明。
- X / 新聞：WebSearch 僅找到聚合站與舊論壇討論，未取得近期 X 貼文樣本。TipRanks 社群情緒標示 Very Positive，與 AltIndex 的偏空讀數衝突，兩者衡量方式不同，無法互相校正。
- 舊論壇（Tigerdroppings）：持有人以股息為主要考量，提及殖利率約 4%；但時間點不明，僅作背景參考。
- 新聞標題層面的主題（非散戶）：「Data-Center Tailwinds」（資料中心需求）、「Recent Pullback Provides Opportunity」（回檔即機會）等，偏正面的分析文章標題。

Themes（可取得的資料）：
1. 股息與收益率（持有人導向）。
2. 資料中心用電需求帶來的成長敘事。
3. 股價回檔後的估值機會討論。
4. 員工持股計畫（ESOP）相關股票發行註冊（Simply Wall St 摘要提及 5,000,000 股、約 US$467.85M 的 shelf registration）。

Buzz 量：以聚合站估算約 11 則/日，相對歷史明顯升高；口徑不一致，僅作定性參考。

## Insider activity

6 個月窗口（2026-06-29 至 2026-12-28，以 Start Date 計）：

| 日期 | 內部人 | 職位（資料欄位） | 類型 | 股數 | 金額（USD M） |
|---|---|---|---|---|---|
| 2026-12-09 | ANDERSON BRYAN D | Officer | 賣出 @95.16 | 10,639 | 1.01 |
| 2026-11-06 | SPAINHOUR STERLING A. JR. | Officer | 賣出 @91.81 | 3,333 | 0.31 |
| 2026-09-03 | SENA PETER P III | Officer | 賣出 @88.59 | 4,266 | 0.38 |
| 2026-09-03 | KIM MATTHEW M. | Officer | 賣出 @88.87 | 1,400 | 0.12 |
| 2026-08-06 | SPAINHOUR STERLING A. JR. | Officer | 賣出 @94.02 | 3,333 | 0.31 |
| KIM MATTHEW M. 月度小額賣出（07/01、08/03、09/01、10/01、11/02、12/01，各約 100 股） | KIM MATTHEW M. | Officer | 賣出 | 600 | 0.05 |

Net 6mo（僅計公開市場交易）：買入 $0；賣出約 $2.19M（共 11 筆有金額之賣出：上表 5 筆加上 KIM 月度小額 6 筆；窗口起點前的 2026-06-26 SENA 712 股金額欄位為空，本就不在窗口內，未納入）。

贈與（Stock Gift，$0）：KERR JAMES Y. II 於 2026-12-18（3,300 股）與 2026-12-21（13,165 股）贈與，不計入買賣金額。

Notable：
- 買進：6 個月內無公開市場買進紀錄。
- 最大單筆：ANDERSON BRYAN D（Officer），2026-12-09 賣出約 10,639 股、約 $1.01M，為本窗口內最大金額，發生於年底前。
- CEO WOMACK CHRISTOPHER C. 於窗口內無買賣紀錄（最後一筆為 2026-05-22 欄位為空的交易，窗口前）。
- 資料品質：Position 欄位跨列不一致（例如 KERR JAMES Y. II 同時標示為 President、Officer、Chief Executive Officer），以上職位以原始欄位為準，未自行校正。窗口內多為 Officer 職位，CEO/CFO 無公開市場賣出紀錄。

## Ownership shifts

- 機構持股比例：約 73.66%（流通股比約 73.73%），機構數約 2,800 家。
- 內部人持股比例：約 0.09%。
- 趨勢：yf 僅提供單一時點快照，無歷史比較，趨勢 DATA_UNAVAILABLE。

## Net sentiment score

Composite：中性（neutral），信心：低。

分項判讀：
- 分析師：中性偏多（8 買 / 12 持有 / 3 賣，近三月買進側與賣出側同步增加）。
- 內線：偏空（6 個月約 $2.19M 公開市場賣出、零買進，主要為 Officer 層級，但為年底前集中）。
- 散戶：DATA_UNAVAILABLE（Reddit、StockTwits 無直接樣本；聚合站讀數互相衝突）。
- 機構：中性偏穩（持股比高，無趨勢資料）。

信心低的原因：四類要求來源中，散戶兩項無法直接取得，分析師升降評等歷史缺失，且 WebSearch 多為日期不明的聚合頁。

Divergence flag: N/A（散戶 tilt 無法判定，無法評估與分析師 tilt 是否背離）。

## 資料來源與限制

- yf：`rec_summary`、`recommendations`（內容相同）、`insider`、`major_holders` 均回傳資料；yf 的 cookie/crumb 取得失敗，但資料仍可讀出。部分 yahoo 網域遭 proxy 403。
- Reddit：WebFetch 無法連線，soft-fail。
- StockTwits：api.stocktwits.com 無法解析，需於 session 網路設定允許。
- WebSearch：僅聚合站與舊文，日期多不明，數字未能逐一核對，應以正式分析師報告為準。
- 日期注意：系統當日為 2026-12-28，本報告依指定日期 2026-12-29 標示，內容僅能反映 2026-12-28 前可得資料。

SENTIMENT REPORT COMPLETE
