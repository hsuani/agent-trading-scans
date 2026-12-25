# Sentiment — 6213.TW (聯茂) as of 2026-12-25

資料可信度聲明: 本次 Yahoo Finance 相關端點被 agent proxy 以 403 擋下 (query1/query2/fc/guce.yahoo.com)，yf 輸出為快取或不完整資料。搜尋結果多數日期落在 2026 年 7 月至 11 月，未找到 12 月底的即時資料。下列數字應視為「最近可取得」而非「2026-12-25 當日」數值。

## Analyst consensus
共 10 位分析師: 8 buy (3 strong buy + 5 buy) / 1 hold / 1 sell (0 strong sell)。
近四個月分布: 0m 與 -1m 相同 (8 買 / 1 持有 / 1 賣)；-2m 與 -3m 為 7 買 / 1 持有 / 1 賣。近兩個月有一位分析師由非買方評等轉為買方，但 yf 不提供券商名稱與目標價，無法確認個別升降評與目標價變動。

## Retail social
- Reddit: 本次未以 WebFetch 讀取 r/wallstreetbets 與 r/stocks 的 JSON (依任務限制不抓取財經頁面)。以搜尋替代，未找到與 6213.TW 相關的 Reddit 討論串。樣本數 0，無法判斷傾向。
- StockTwits / X: StockTwits 未抓取 (同上限制)。WebSearch 未找到 X 上的實質討論。
- PTT / Dcard: 搜尋未找到討論串。Yahoo 股市個股留言板需登入，無法取得。
- 聲量: 無法量化，無可用樣本。以「小型台股、非散戶熱門標的」推論，聲量可能偏低，但此為推論，非資料。
- 主題 (來自財經新聞與分析文章，非散戶原文):
  - 獲利暴增 (11 月合併營收 63.90 億元，年增 113.2%；前 11 月累計年增 62.8%)
  - 第 3 季毛利率 34.33%，高於前三季平均，但分析文章提醒可能是缺料與漲價的一次性效果
  - 低軌衛星與 AI 高階材料 (CCL) 需求
  - 股價波動大，曾因處置或注意股措施與跌停受關注

## Insider activity
Net 6mo: DATA_UNAVAILABLE。yf insider 回傳空陣列，但因 Yahoo 端點被擋，無法區分「無申報」與「抓取失敗」，不應解讀為零交易。
WebSearch 僅取得 histock 的董監持股比例 19.66% (2026 年 5 月底至 7 月初無變動)，此數字為持股比例而非交易淨額。董監個別申報轉讓明細未取得。
建議直接查 MOPS 董監事持股申報或 Goodinfo 明細 (本次未抓取)。

## Ownership shifts
- insidersPercentHeld: 37.64% (yf major_holders)
- institutionsPercentHeld: 9.69%；institutionsFloatPercentHeld: 15.54%；機構數 59
- 時間序列: yf 只給單一快照，無法判斷趨勢。搜尋結果中有外資持股 19.59% 的 goodinfo 數字，日期不明，不採用。
- 結論: 機構持股比例偏低 (以 float 計 15.54%)，集中度主要來自內部人持股，但缺乏趨勢資料，無法判斷是否集中或分散。

## Net sentiment score
Composite: bullish (信心: 低)。
- 分析師端偏多 (8/10 買方)，屬於最明確的訊號，但為近期快照且缺少目標價資料。
- 散戶端: 無可用樣本，無法評分。
- 內部人端: 無資料。
- 整體偏多的依據僅來自分析師人數分布，未經散戶與內部人交叉驗證，信心低。

Divergence flag: no (無法判定)。散戶端無資料，無法確認是否與分析師傾向相反。

## 資料缺口與來源狀態
- yf recommendations / rec_summary: 有回傳，但 Yahoo 端點被擋，屬快取或降級資料。
- yf insider: 空陣列，視為 DATA_UNAVAILABLE。
- yf major_holders: 有回傳，單一快照。
- Reddit (r/wallstreetbets, r/stocks): 未抓取，搜尋無結果。
- StockTwits: 未抓取。
- X / 新聞: WebSearch 有結果，但多為行情與基本面頁面，日期分散於 7 月至 11 月。

SENTIMENT REPORT COMPLETE
