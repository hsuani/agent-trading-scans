# Sentiment — TSM as of 2026-12-23

資料完整度注意: Yahoo Finance 端點在代理層遭 403 阻擋, `yf` 工具回傳的內容可能來自快取, 日期不明。Reddit 與 StockTwits API 均無法存取 (見下方各節)。本報告的散戶面資料僅能依賴 WebSearch 摘要, 信心偏低。

## Analyst consensus
21 位分析師: 6 strong buy / 14 buy / 1 hold / 0 sell (買進比例約 95%)。`recommendations` 與 `rec_summary` 回傳內容完全相同, 且四個期間 (0m 至 -3m) 數字皆未變動, 代表工具可能只回傳同一份快照, 無法確認近三個月是否有評等調整。

- 目標價: WebSearch 摘要引用 stockanalysis.com 的 S&P Global 分析師共識平均目標價約 $590.09 USD; Benzinga 的共識目標價約 $520.56 USD。兩者差距約 13%, 來源與樣本期間不同, 不應直接比較。
- 近期調整: 摘要提及 Goldman Sachs 重申買進並上調目標價, 但原始來源與日期未能逐一核對。工具層面無可靠的升降評等明細。
- 價格背景: 摘要引用 ADR 自 2026-10-05 的 $485.80 下跌至 12-07 的 $340.80 (約 -30%), 12-11 收盤約 $330.97。不同來源價格有出入, 僅作趨勢參考。

## Retail social
- Reddit (r/wallstreetbets, r/stocks): 無法存取 (WebFetch 回報 host 遭阻擋)。未取得討論串樣本與語氣比例, 此項缺失, 未作推論。
- StockTwits: API host 無法解析 (該網域未列入本工作階段允許清單), 未直接取得訊息。WebSearch 摘要引用一篇 StockTwits 文章, 指散戶情緒由 bearish 轉為 neutral。
- X / 新聞評論: 以 WebSearch 結果為主, 多為 12 月初至中旬的文章與部分付費推廣內容, 未見 12-16 之後的資料。
- 討論量: 無法量化 (缺乏 Reddit / StockTwits 計數), 不作"高於或低於常態"判斷。
- 語氣 (推估): neutral 偏 mixed。由於樣本主要是媒體與意見文章, 不等同散戶原始發言, 信心低。
- 主要主題 (來自新聞與評論摘要):
  - AI 資金鏈與 hyperscaler 客戶集中度是否造成股價拖累
  - 毛利率稀釋疑慮, 另一方面 Q3 毛利率 66.4% 被視為基本面支撐
  - 地緣政治與美中關係變化
  - 利率與 Fed 升息風險, 高殖利率壓抑成長股估值
  - 「估值被推高 vs 估值已壓縮」的分歧, 部分評論認為營收預估持續上修但股價下跌

## Insider activity
Net 6mo (2026-06-23 至 2026-12-23): 約 $0.81M 買入 (USD), 賣出 0 筆 (工具未列出任何賣出交易)。

| 日期 | 內部人 | 職稱 (工具標示) | 類型 | 股數 | 金額 (M USD) |
|---|---|---|---|---|---|
| 2026-11-17 | BURNS URSULA M | Director | 買入 | 1,375 | 0.50 |
| 2026-11-05 | SPLINTER MICHAEL R | Director | 買入 | 840 | 0.30 |
| 2026-07-28 | TIEN BOR-ZEN | Officer | 買入 | 15 | 0.006 |
| 2026-07-20 | TIEN BOR-ZEN | Officer | 買入 | 10 | 0.004 |

- 6 個月窗口外另有 3 筆買入 (2026-03-31 Burns 約 $0.32M; 2026-04-28 與 2026-05-20 Tien 小額), 未計入上表合計。
- 主要訊號來自 11 月的兩位董事大額買入 (合計約 $0.80M), 買入價 $357-$364 區間, 高於 12 月摘要中提到的低點價位, 屬於逆勢加碼。
- Tien 的買入金額極小, 屬例行性質, 不具強訊號意義。
- 注意: 工具未列出賣出交易, 可能是資料源未涵蓋, 不能直接解讀為零賣出。

## Ownership shifts
- 內部人持股比例: 約 0.022% (ADR 口徑)
- 機構持股比例: 約 15.4%, 機構數量 4,787 家
- 限制: 工具僅回傳單一時點快照, 無法判斷機構集中度趨勢。ADR 持股統計口徑與 Taiwan 主要持股不同, 15.4% 數字僅供參考。

## Net sentiment score
Composite: **偏多 (bullish) 於分析師面; 散戶面中性 (neutral), 信心低**。
- 分析師面: 高度偏多 (95% 買進評等), 信心中高。
- 內部人面: 近 6 個月淨買入, 以董事大額買入為主, 偏多, 信心中。
- 散戶面: 中性, 由 bearish 轉 neutral, 但缺乏 Reddit / StockTwits 原始資料, 信心低。
- 整體綜合: 偏多, 信心中等 (主要由分析師與內部人構成, 散戶部分不足以校準)。

Divergence flag: **部分分歧 (partial)**。分析師與內部人偏多, 散戶 (依 StockTwits 摘要) 偏中性, 並非明顯相反; 但因散戶資料缺失, 此判斷信心低。若取得 Reddit / StockTwits 原始資料後散戶明顯轉空, 則分歧會擴大, 需重新評估。

## 資料缺口與待補項目
1. Yahoo Finance (query1 / query2 / guce / fc) 於代理層 403, `yf` 結果需確認資料時點。
2. Reddit 無法存取, 散戶討論量與語氣缺失。
3. api.stocktwits.com 無法解析, 需於工作階段網路設定中開放才能重試。
4. 分析師評等歷史 (升降評等明細) 無可靠來源, 無法判斷近期調整方向。

## 參考來源 (WebSearch)
- [stockanalysis.com TSM forecast](https://stockanalysis.com/stocks/TSM/forecast/)
- [StockTwits: TSMC a stronger buy after AI selloff, Goldman Sachs says](https://stocktwits.com/news-articles/markets/equity/tsmc-a-stronger-buy-after-ai-selloff-goldman-sachs-says-as-chip-stocks-rally-on-us-china-cooperation-hopes/cNdGTNaRaRq)
- [Benzinga TSM price targets](https://kr.benzinga.com/quote/TSM/price-targets)
- [Yahoo Finance: Analysts see continued upside in TSMC](https://finance.yahoo.com/news/analysts-see-continued-upside-tsmc-064851404.html)
- [247wallst: The AI boom has a billion-dollar backbone](https://247wallst.com/investing/2026/12/08/the-ai-boom-has-a-billion-dollar-backbone-taiwan-semiconductor/)

SENTIMENT REPORT COMPLETE
