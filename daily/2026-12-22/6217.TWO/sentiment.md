# Sentiment — 6217.TWO 中探針 as of 2026-12-22

**資料完整度：低。** 券商評等與內部人交易（yf）為空陣列，Reddit、StockTwits 無法取得。本次僅能用 yf major_holders 快照與 WebSearch 媒體資料形成判斷，綜合信心偏低。DATA_UNAVAILABLE 代表實際抓取失敗或查無資料，未以推測補上。

## 資料可得性摘要

| 來源 | 狀態 |
|---|---|
| yf rec_summary / recommendations | DATA_UNAVAILABLE（回傳空陣列；yahoo 端點遭代理 403 拒絕，快取亦無） |
| yf insider | DATA_UNAVAILABLE（回傳空陣列，同上） |
| yf major_holders | 有快照，無時間序列 |
| Reddit r/stocks、r/wallstreetbets | DATA_UNAVAILABLE（WebFetch 回報無法連線 www.reddit.com） |
| StockTwits | DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許） |
| WebSearch（法人、新聞、營運） | 可用，但多為 2026 年 8 月至 11 月內容，12 月直接評論查無 |

## Analyst consensus

**買進 / 持有 / 賣出：DATA_UNAVAILABLE。 Consensus 百分比：DATA_UNAVAILABLE。**

- 評等分布與目標價：yf 無資料；WebSearch 未找到 2026 年券商評等或目標價報導。
- 近期評等變動（upgrade / downgrade）：DATA_UNAVAILABLE。
- 間接訊號（經濟日報報導，非正式評等）：法人預期 2026 年半導體測試針營收占比由約 20% 升至約 30%，獲利有機會因規模效應轉虧為盈。這是營運預估，不是目標價，發布時間不明。

## Institutional flow

- 外資：2026 年 12 月 8 日前後的法人買賣統計列出中探針為外資由賣轉買的個股之一，未列買超張數（DATA_UNAVAILABLE）。
- 投信：玩股網資料顯示 2026 年 7 月 24 日投信持股為 0。
- 先前報告引用的「近 5 日三大法人買超 3,291 張」來源時間不明，本次未能重新驗證，僅列為歷史參考，不作為當前流向依據。
- yf major_holders 快照：內部人持股約 17.2%，機構持股約 3.7%（流通股口徑約 4.5%），機構家數 8。無時間序列，無法判斷增減。3.7% 偏低，疑為 yfinance 對台股的口徑問題，需交叉確認。

## Retail social

- **Reddit：** DATA_UNAVAILABLE（被擋）。
- **StockTwits：** DATA_UNAVAILABLE（網域無法解析）。
- **X / PTT / Dcard：** 本次搜尋未命中 12 月討論串，DATA_UNAVAILABLE。
- **交易所注意股：** 櫃買中心於 2026 年 10 月將 6217 列為注意股，理由為本益比、週轉率與當沖比偏高。當日週轉率約 16.18%，當沖量占比約 62.7%，顯示交易熱度明顯升高。
- **Buzz 量：** 無法量化。定性判斷為「2026 年 10 月前後熱度高，12 月缺乏可驗證的散戶討論資料」。

## Retail tilt

無法直接量測。可觀察的代理訊號為交易熱度（注意股、高週轉、高當沖比），但這些是交易面指標，不等同於散戶看多或看空。

主要主題（來自媒體與交易面推論）：
1. 半導體測試針（測試座加測試針）供應封測廠，AI 與手機晶片封測題材。
2. 轉機股敘事：2026 年上半年營收高速成長（合併營收約 22.72 億元，年增約 37.7%），但獲利仍受子公司虧損拖累。
3. 股價波動劇烈：媒體報導 11 月初單週跌幅約 28%，2026 年 11 月 10 日報價約 131 元。
4. 投機風險：注意股與高當沖比。

## Operating signals（非情緒來源，但影響情緒基調）

WebSearch 找到的較新營運數據偏空：
- 2026 年 10 月營收約 2.80 億元，年減約 11.0%。
- 2026 年 9 月自結為虧損（EPS 年增率數字異常，以虧損為準）。
- 財報品質偏弱：Goodinfo 財報評分最新 28 分、平均 44 分；StatementDog 多項排除檢查未通過。

上述數字與 12 月 21 日既有報告中「營收高成長」的敘述有落差。上半年高成長與 10 月營收衰退可能同時為真，但 11 至 12 月的營收公告未取得，無法確認趨勢是否延續。

## Insider activity

**Net 6mo：DATA_UNAVAILABLE（買進 / 賣出金額皆無法取得）。**

- yf insider 回傳空陣列。
- 未取得董監持股增減數字。
- 需人工至公開資訊觀測站（mops.twse.com.tw）或櫃買中心董監持股查詢確認。在確認前，不以內部人方向作為情緒判斷依據。

## Ownership shifts

- 內部人持股約 17.2%（快照）。
- 機構持股約 3.7%，機構家數 8。
- 趨勢：DATA_UNAVAILABLE（無時間序列）。

## Net sentiment score

**Composite：中性偏空（信心：低）**

依據：
- 偏多因子：外資 12 月初由賣轉買（媒體報導）；上半年營收年增約 37.7%；交易熱度高。
- 偏空因子：10 月營收年減約 11%；9 月自結虧損；11 月股價大幅回檔；投信長期無買進；財報評分偏弱；機構持股比例低。
- 本次較既有 12 月 21 日報告多出的負面營運數據，使綜合判斷由「中性偏多」下修為「中性偏空」。此判斷信心低，因分析師、內部人與散戶社群三大來源皆缺。

**Divergence flag：無法判定。** 缺少券商評等，無法比較散戶與分析師傾向是否背離。

本報告為情緒面資料彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
