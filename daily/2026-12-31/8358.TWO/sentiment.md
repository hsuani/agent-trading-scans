# Sentiment — 8358.TWO (金居) as of 2026-12-31

> 資料限制: 今日為 2026-12-30, 報告以 2026-12-31 為基準日。Reddit 與 StockTwits 無法連線 (Reddit 不可達, api.stocktwits.com 網域解析失敗, 需於 session 網路設定允許), 散戶情緒部分改以新聞與 WebSearch 結果代替。Yahoo 相關端點因 proxy 403 失敗, 僅部分 yf 指令回傳資料。無 older daily/ 報告可比對, 無法計算歷史對照。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 當期 (0m) | 2 | 2 | 0 | 0 | 0 | 4 |
| 前1月 (-1m) | 2 | 2 | 0 | 0 | 0 | 4 |
| 前2月 (-2m) | 2 | 1 | 0 | 0 | 0 | 3 |

4 buy / 0 hold / 0 sell (樣本數僅 4 家)。近兩個月無評等下修。最近一期多一家 Buy 評等 (前2月為 3 家), 屬於評等增加而非降評。yf `recommendations` 回傳內容與 `rec_summary` 相同, 僅有彙總計數, 沒有逐筆 upgrade/downgrade 紀錄與目標價變動, 因此目標價變化為 DATA_UNAVAILABLE。

WebSearch 提到先前多家法人目標價在 300 元以上, 但未能確認 2026 年 12 月底的最新目標價, 此項列為未驗證。

## Retail social

- Reddit: DATA_UNAVAILABLE (r/wallstreetbets 與 r/stocks 搜尋皆無法連線, 未取得樣本)。
- StockTwits / X: StockTwits DATA_UNAVAILABLE (網域解析失敗)。X 無直接抓取, 以 WebSearch 新聞與論壇摘要代替。
- 新聞與論壇側寫 (WebSearch, 非散戶原文):
  - 11 月營收約 11.09 億元 (TWD), 年增約 55%, 前 11 月累計年增約 50.4%。
  - 12/3 盤中大漲 9.9% 至 344 元。
  - 12/18 盤中下跌 5.27% 至 260.5 元, 同日董事會通過馬來西亞銅箔廠投資案 (媒體報導約 130 億元 TWD)。
  - 12/23 盤中跌停, 報 218.5 元, 成交量放大, 委買張數遠高於委賣, 但賣壓明顯。
- 聲量: 無 Reddit/StockTwits 數據, 無法與常態比較, 標示為未知。
- 篇幅有限的新聞摘要中, 無法看到散戶原文 (依規定不做大量引用, 此處不引用原文)。

- Tilt: 未知 (無散戶原始樣本)。以新聞標題與股價走勢觀察, 多方論點集中於營收高速成長與 HVLP4 高階銅箔需求; 空方論點集中於股價自高點大幅回落、擴廠資本支出與可能的資金壓力。

- Themes (由新聞推導):
  1. HVLP4 高階銅箔需求與產品卡位
  2. 銅箔漲價效益與 EPS 預估 (口徑不一, 見下方注意事項)
  3. 馬來西亞新廠投資 (約 130 億元 TWD) 的資本支出與稀釋疑慮
  4. 12 月股價大幅震盪, 短線籌碼轉弱

## Insider activity

Net 6mo: DATA_UNAVAILABLE (yf `insider` 回傳空陣列 `[]`, 無法確認是「無交易」還是「資料缺漏」, 因 Yahoo cookie/crumb 取得失敗)。
- 無法標示 CEO/CFO 或其他內部人的買賣方向。
- 單位: 本段若取得資料應以 億 TWD 表示, 目前無數值。

## Ownership shifts

- insidersPercentHeld: 17.94%
- institutionsPercentHeld: 18.88%
- institutionsFloatPercentHeld: 23.00%
- institutionsCount: 53
- 趨勢: DATA_UNAVAILABLE (僅有單一時點快照, 無歷史 major_holders 可比對)。

## 注意事項

- EPS 預估口徑不一: WebSearch 中一則報導指 2026E EPS 約 10.02 元、2027E 約 17.83 元; 另一則指全年約 4.2 元, 但該數字與 2025 年 EPS 4.21 元相符, 疑似為過去年度數字。無法確認哪一個為現行共識, 此處不採用。
- 12/24 至 12/30 之間的股價與法人評等變動未取得, 報告僅反映至 12/23 的新聞資訊。
- 未計算市值 (缺股本與即時股價), 故不涉及 億 / B 換算。

## Net sentiment score

Composite: **中性偏多 (neutral-to-bullish), 信心低**。
- 分析師面: 偏多 (4 buy / 0 sell, 樣本小, 無降評)。
- 散戶面: 無法判斷 (Reddit / StockTwits 皆不可達)。
- 內部人面: 無法判斷 (insider 資料缺漏)。
- 市場情緒 (價格與新聞代理): 12 月自高點大幅回落, 短線情緒偏弱, 與分析師偏多形成張力。

信心低的原因: 三個重要來源中有兩個缺漏, 分析師樣本僅 4 家, 且缺乏 12 月底資料。

Divergence flag: **無法判定 (no)**。缺少散戶原始樣本, 無法確認散戶傾向是否與分析師相反。若僅以價格走勢與分析師評等比較, 可見短線價格表現與分析師偏多方向不一致, 但這屬於價格行為, 不等同於散戶情緒。

SENTIMENT REPORT COMPLETE
