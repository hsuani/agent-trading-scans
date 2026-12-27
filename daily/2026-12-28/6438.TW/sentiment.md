# Sentiment — 6438.TW (迅得) as of 2026-12-28

> 資料時效注意：系統當日為 2026-12-27，本報告 as-of 日期為 2026-12-28。搜尋結果最新可見資料約至 2026-12 中旬（約 12/11–12），12/15 之後的股價、籌碼與新聞未被納入。Yahoo 端點於本次執行時多數被 proxy 拒絕（HTTP 403），下列 yf 結果需視為低信心。

## Analyst consensus

| 期間 | Strong Buy | Buy | Hold | Sell | Strong Sell | 合計 |
|---|---|---|---|---|---|---|
| 目前 (0m) | 2 | 1 | 0 | 0 | 0 | 3 |
| 一個月前 (-1m) | 1 | 1 | 0 | 0 | 0 | 2 |

3 buy / 0 hold / 0 sell（覆蓋家數僅 3，樣本極小）。
Recent moves: 過去一個月淨增 1 家 Strong Buy，無 Downgrade 紀錄。yf `recommendations` 只回傳彙總家數，無個別券商名稱、評等動作日期與目標價變動，因此目標價變化 = DATA_UNAVAILABLE。

## Retail social

- Reddit (r/wallstreetbets, r/stocks): 依任務規範僅使用 pipeline/tools/yf 與 WebSearch，未呼叫 Reddit 端點，未取得樣本。標記為 NOT_QUERIED（依規範略過），非 DATA_UNAVAILABLE。
- StockTwits: 同上，NOT_QUERIED。
- X / 新聞搜尋: 兩次 WebSearch 未找到明確的散戶多空貼文或論壇討論，搜尋結果以行情站（goodinfo、MONEY LINK、histock、nstock）與新聞（udn、winvest、anue）為主。
- 聲量 (mention volume): DATA_UNAVAILABLE（無可比對的提及次數來源）。
- Retail tilt: 無可直接引用的散戶原文；以市場籌碼代理指標判讀，見下方「Themes」。
- 可引用代表性觀點：DATA_UNAVAILABLE（未取得原文，不捏造引述）。

### Themes（來自新聞與行情站，非散戶原文）

- 基本面正向：1–11 月累計營收約 68.4 億元（NT$6.84B），年增約 15%，行情站稱為 14 年來同期新高；11 月單月營收約 6.54 億元，月減 2.82%、年增 14.7%。
- 展望：董事長於法說會表示看好 2026 年半導體應用成長，預期第 4 季優於第 3 季；新廠預計 2026 年 1 月產能全開，產能可望提升約 20%。（來源為 udn 新聞，屬管理層展望，非獨立研究。）
- 股價與籌碼偏弱：12 月中旬股價單日下跌約 8.82% 至 124 元（同日上市指數約 -5.31%，屬大盤急殺日）；融資餘額連續 6 日下降、融券餘額連續 4 日上升（約至 12/11）。
- 股利：每股現金股利 3 元，除息基準日 2026-12-10，已連續 13 年配息。
- 估值參考：本益比約 17、股價淨值比約 1.66（行情站，日期不一）。
- 數字注意：來源的股價與融資券數字日期不一致，部分頁面停在 2025 年或 2026 年 11 月，引用前需再核對。

## Insider activity

Net 6mo: DATA_UNAVAILABLE。
yf `insider` 回傳空陣列 `[]`。在 Yahoo 端點大量 403 的情況下，無法區分「期間內無申報」與「抓取失敗」，因此不推論為零交易。
Notable: 無可引用的董監事申報紀錄。
（參考：yf `major_holders` 顯示 insidersPercentHeld = 25.2%，為內部人持股比例，不等同近期買賣。）

## Ownership shifts

- insidersPercentHeld: 25.2%
- institutionsPercentHeld: 1.6%（以 shares outstanding 計）
- institutionsFloatPercentHeld: 2.2%（以 float 計）
- institutionsCount: 7
- 趨勢（多期比較）: DATA_UNAVAILABLE（工具僅回傳單期快照）。
- 低信心警示：法人持股 1.6% 對台股上市公司明顯偏低，疑為 Yahoo 資料源對台股的覆蓋或分類問題，不宜直接解讀為法人幾乎不持有。
- 外資與投信買賣超：來源（MONEY LINK）數據停在 2025 年 9 月前後，外資當時多為賣超、投信持股接近零；已過時，不代表 2026 年 12 月狀況。

## Net sentiment score

**Composite: 中性偏多（confidence: 低）**

分項判讀：
- 分析師面：偏多（3/3 買進評等，無賣出，但樣本僅 3 家）。
- 基本面與管理層展望：偏多（營收創同期新高、Q4 展望優於 Q3）。
- 籌碼與價格動能：偏空（12 月中旬大跌、融資減、融券增）。
- 散戶社群：無資料（Reddit、StockTwits 未查詢，X 與論壇未取得有效樣本）。

權重上，分析師與基本面偏多，籌碼面偏弱，社群面缺席，因此整體落在中性偏多，信心低。

Divergence flag: **yes（弱）** — 分析師評等與籌碼代理指標方向相反。但因散戶社群樣本缺失、籌碼資料已超過兩週且含大盤急殺因素，此背離訊號的可靠度有限，不應單獨作為判斷依據。

本報告為情緒彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
