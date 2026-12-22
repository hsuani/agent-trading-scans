# Sentiment — 2455.TW (全新光電) as of 2026-12-22

資料品質總結: 分析師資料完整度中等 (有 yf 計數與網路彙整的目標價)。散戶社群 (Reddit、StockTwits) 來源皆被阻擋，無法量化。內部人交易 yf 回傳空陣列，無法判定是真的零交易或是抓取失敗，標記為 DATA_UNAVAILABLE。網路來源之間股價時點不一致，需留意。

## Analyst consensus

| 期間 | 強力買進 | 買進 | 持有 | 賣出 | 強力賣出 | 合計 |
|---|---|---|---|---|---|---|
| 目前 (0m) | 2 | 8 | 1 | 0 | 0 | 11 |
| 一個月前 (-1m) | 2 | 8 | 1 | 0 | 0 | 11 |
| 兩個月前 (-2m) | 3 | 7 | 1 | 0 | 0 | 11 |
| 三個月前 (-3m) | 3 | 7 | 1 | 0 | 0 | 11 |

資料來源: `pipeline/tools/yf 2455.TW rec_summary`，`recommendations` 回傳的計數與 rec_summary 相同，沒有逐筆升降評等紀錄。

目前 11 位分析師中 10 位為買進 (含強力買進)，佔 91%，賣出為 0。近三個月買進佔比穩定，強力買進由 3 家降為 2 家。

近期評等與目標價 (網路彙整，日期與目標價以各文章為準，並未逐一核對原始報告):

| 日期 | 機構類型 | 評等 | 目標價 (TWD) | 備註 |
|---|---|---|---|---|
| 2025-11 | 澳系外資 | 優於大盤表現 | 236 | 舊資料，可能已過時 |
| 2026-05 | 美系外資 | 持股續抱 | 290 (由 200 上調) | 上調幅度大 |
| 2026-06 | 亞系外資 | 優於大盤表現 | 465 | 預期營收自 6 月起重返成長 |
| 2026-06 | 官股金控旗下投顧 | 買進 | 424 | 2027E EPS 8.48 TWD |
| 2026-07 | Macquarie | 未明 | 600 | 來自彙整文章，未核對原文 |
| 2026-09 | 本土投顧 | 買進 | 600 | 2027E EPS 約 8.33 TWD |
| 2026-11 | 永豐投顧 | 未明 | 431 | 預估 Q3 營收季增 39% |
| 未註明日期 | 一家外資 | 觀望 | 130 | 日期不明，可能為舊報告 |
| 彙整值 | Investing.com 共識 | 強力買進 | 平均 391 | 10 位分析師中 9 位買進，頁面更新時間不明 |

主要近期動向: 目標價自 2026 年 5 月起明顯上調，理由集中在 AI 資料中心帶動的光通訊需求與磷化銦 (InP) 基板供應改善。2026 年第 1 季光電子營收因基板短缺季減 14.6%，後續上修反映供應緩解的預期。

## Retail social

- Reddit: 無法取得。`www.reddit.com` 的 WebFetch 回傳無法存取錯誤 (r/wallstreetbets 與 r/stocks 兩個搜尋端點皆未成功)，此來源 soft-fail。
- StockTwits: 無法取得。`api.stocktwits.com` DNS 解析失敗，本 session 網路設定未允許此網域，需由使用者於 session 網路設定中加入後才能重試。本報告未重複嘗試。
- PTT / Dcard: 一次網路搜尋未找到 2026 年 12 月全新 (2455) 的討論串，無法判斷發文量與傾向。
- X / 新聞: 搜尋結果以新聞標題為主，並非社群原文。與 2455 直接相關的散戶言論沒有找到。
- 聲量 (相對於平常): 無法量化。間接跡象是 2026 年 11 月底至 12 月初，光通訊族群多檔同步漲停 (新聞標題: 「光通訊超過10檔亮燈漲停 受惠AI伺服器升級高速光模組」)，該族群的題材熱度可能帶動散戶關注，但這屬於產業新聞，無法直接歸為 2455 的散戶情緒。
- 傾向: 無法判定。以產業新聞標題看，情緒偏多頭，但沒有社群原文佐證。

Themes (來自新聞與分析師文章，非散戶發言):
- AI 資料中心與高速光模組升級
- 磷化銦 (InP) 基板與磊晶供應改善
- 矽光子 (Silicon Photonics) 題材
- 估值偏高: 文章提及 P/E 約 65 倍 (玩股網頁面，2026-12-10 盤中)

## Insider activity

Net 6mo: DATA_UNAVAILABLE。`pipeline/tools/yf 2455.TW insider` 回傳空陣列。在 yf 的 cookie/crumb 取得失敗且多個 Yahoo 網域被代理阻擋的情況下，空陣列無法區分「6 個月內無內部人交易」與「資料未取得」。未提供買賣金額，也沒有 CEO/CFO 等職位的交易紀錄。台灣的董監事持股申報資料 (公開資訊觀測站) 本 session 也無法存取，建議之後以 MOPS 資料補查。

## Ownership shifts

- 內部人持股: 5.12% (yf major_holders)
- 機構持股: 36.52%，佔流通股 38.49%
- 機構家數: 78
- 趨勢: DATA_UNAVAILABLE。yf 只回傳單一快照，無法比較前期機構持股變化。

## Net sentiment score

Composite: 偏多 (信心: 中低)

理由:
- 分析師面 (信心: 中高): 10/11 買進、0 賣出，近三個月結構穩定，目標價多數落在 424 至 600 TWD 區間，但來源時點分散，部分數字未核對原文。
- 散戶面 (信心: 低): Reddit、StockTwits、PTT/Dcard 皆無資料，只能參考新聞標題的產業熱度，無法判定真實散戶傾向。
- 內部人面 (信心: 無): DATA_UNAVAILABLE。
- 機構面: 機構持股約 36.5%，無趨勢資料，中性。

Divergence flag: 無法判定。散戶面資料不足，無法確認與分析師傾向是否相反，因此不下結論。

資料衝突與注意事項:
- 股價時點不一致: 網路來源分別出現 369.5 TWD (2026-11 某篇新聞，當日漲 8.2%)、332 TWD (玩股，2026-12-10 盤中)、299.5 TWD (Goodinfo 快照，昨收 332，日期不明)。2026-12-22 當日收盤價未取得，需以交易所資料核對。
- 目標價來源混雜: 同一時期的 600 TWD 目標價在不同文章中被歸給本土投顧與 Macquarie，需原始報告確認。
- 2025 年舊資料 (236 TWD、130 TWD 觀望) 可能已被更新評等取代，僅供參考。
- 本報告不構成交易建議。

## Sources

- [全新(2455)個股分析|磷化銦、砷化鎵磊晶、營收配息與 2027 展望](https://my-finance.com.tw/tw/News_detail/2434/2455-vpec-stock-analysis)
- [AI高速傳輸需求爆發!「這大廠」EPS明年挑戰8.3元 法人曝目標價600元](https://www.setn.com/ampnews/1913111)
- [光電子出貨暢旺 法人調升全新獲利預估值及目標價](https://money.udn.com/money/amp/story/5607/9772709)
- [缺料問題改善帶動營運動能 法人調高全新目標價逾六成](https://money.udn.com/money/amp/story/5607/9724549)
- [wantrich.chinatimes.com (2026-05-04)](https://wantrich.chinatimes.com/news/20260504900151-420101)
- [wantrich.chinatimes.com (2026-06-15)](https://wantrich.chinatimes.com/news/20260615900509-420101)
- [wantrich.chinatimes.com (2026-11-11)](https://wantrich.chinatimes.com/news/20261111900007-420101)
- [Visual Photonics consensus estimates (Investing.com)](https://hk.investing.com/equities/visual-photoni-consensus-estimates)
- [Yahoo 股市 major holders 2455.TW](https://tw.stock.yahoo.com/quote/2455.TW/major-holders)
- [玩股網 2455 新聞](https://www.wantgoo.com/stock/2455/news?page=-2)
- [TechNews 2025-12 財報 (2455)](https://finance.technews.tw/2026/01/06/vpec-2455-202512-financial-report/)

SENTIMENT REPORT COMPLETE
