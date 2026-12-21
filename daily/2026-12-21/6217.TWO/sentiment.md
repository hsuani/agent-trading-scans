# Sentiment — 6217.TWO 中探針 as of 2026-12-21

**資料完整度：低。** 券商評等、內部人交易、Reddit、StockTwits 均無法取得，本報告的綜合判斷信心偏低。以下凡標示 DATA_UNAVAILABLE 者皆為實際抓取失敗或查無資料，未以推測補上。

## 資料可得性摘要

| 來源 | 狀態 |
|---|---|
| yf recommendations / rec_summary | DATA_UNAVAILABLE（回傳空陣列；Yahoo 端點被代理 403 拒絕，快取亦無） |
| yf insider | DATA_UNAVAILABLE（回傳空陣列，同上） |
| yf major_holders | 有快照資料，無時間序列 |
| Reddit r/stocks、r/wallstreetbets | DATA_UNAVAILABLE（WebFetch 無法連線 www.reddit.com） |
| StockTwits | DATA_UNAVAILABLE（api.stocktwits.com 無法解析，需在 session 網路設定中允許） |
| WebSearch（新聞、法人、社群） | 可用，但多數結果為 2026 年 3 月至 10 月內容，12 月直接評論幾乎查無 |

## Analyst consensus

**買進 / 持有 / 賣出：DATA_UNAVAILABLE。 Consensus 百分比：DATA_UNAVAILABLE。**

- 評等分布與目標價：yf 無資料，WebSearch 未找到 2026 年券商評等或目標價報導。
- 近期評等變動（upgrade / downgrade）：DATA_UNAVAILABLE。
- 間接訊號（經濟日報報導，非正式評等）：法人預期 2026 年半導體測試針營收占比由約 20% 升至約 30%。這是營收結構預估，不是目標價。

## Institutional flow

- 2026 年 12 月 8 日（前一交易日）：時報統計列出外資由賣轉買的個股名單，中探針在內。名單未列買超張數，數量為 DATA_UNAVAILABLE。
- 投信：玩股網與 Yahoo 股市的資料顯示，2026 年 7 月後投信持股比例長期為 0，買賣超多日為 0。
- 先前報告引用的「近 5 日三大法人買超 3,291 張（外資 3,272 張）」來源為櫃買中心注意股相關報導，報導日期接近 2026 年 6 月至 10 月之間，無法確認是否落在本報告基準日前一週。**此數字不作為當前流向依據，僅列為歷史參考。**
- yf major_holders 快照：內部人持股約 17.2%，機構持股約 3.7%（流通股口徑約 4.5%），機構家數 8。無時間序列，無法判斷增減。3.7% 偏低，疑為 yfinance 對台股的口徑問題，需交叉確認。

## Retail social

- **Reddit：** DATA_UNAVAILABLE（被擋）。
- **StockTwits：** DATA_UNAVAILABLE（網域無法解析）。
- **PTT 股票板 / Dcard：** 本次搜尋未直接命中 12 月討論串，DATA_UNAVAILABLE。
- **poorstock 討論區：** 以舊留言為主，另有 2026/09/03 的自動技術分析貼文（機器產生，不計入散戶情緒）。
- **交易所注意股：** 櫃買中心將 6217 列為注意股（2026 年 10 月），理由為本益比、週轉率與當沖比偏高。當日週轉率約 16.18%，當沖量占比約 62.7%，屬交易熱度明顯升高的訊號。
- **Buzz 量：** 無法量化。定性判斷為「2026 年 10 月前後熱度高，12 月缺乏可驗證的散戶討論資料」。

## Retail tilt

無法直接量測。可觀察的代理訊號偏向多頭熱度（注意股、高週轉、外資 12 月初轉買），但這些是交易面而非散戶語意，不等同於散戶看多。

主要主題（來自媒體與交易面推論）：
1. 半導體測試針（測試座加測試針）供應封測廠，AI 晶片封測題材。
2. 轉機股敘事：營收高速成長，但子公司虧損拖累獲利。
3. 注意股與高當沖比帶來的投機風險。
4. 財報品質偏弱：Goodinfo 財報評分最新 28 分、平均 44 分；StatementDog 顯示多項排除檢查未通過，財務風險偏高。

## Insider activity

**Net 6mo：DATA_UNAVAILABLE（買進 / 賣出金額皆無法取得）。**

- yf insider 回傳空陣列。
- WebSearch 找到 Goodinfo 董監持股頁面，但擷取內容未顯示 2026 年董監增減數字。
- 需人工至公開資訊觀測站（mops.twse.com.tw）或櫃買中心董監持股查詢確認。在確認前，不以內部人方向作為情緒判斷依據。

## Ownership shifts

- 內部人持股約 17.2%（快照）。
- 機構持股約 3.7%，機構家數 8。
- 趨勢：DATA_UNAVAILABLE（無時間序列）。

## Net sentiment score

**Composite：中性偏多（信心：低）**

依據：
- 偏多因子：外資 12 月初由賣轉買；營收高成長（先前報告引用之 2026 年上半年營收年增約 37.7%，未於本次重新驗證）；注意股與高週轉顯示資金關注度高。
- 偏空或風險因子：注意股與當沖比過高帶來投機風險；財報評分偏弱；投信長期無買進；機構持股比例低。
- 缺口：分析師評等、內部人交易、散戶社群三大來源皆缺，無法形成可靠的共識判斷。

**Divergence flag：無法判定。** 缺少券商評等，無法比較散戶與分析師傾向是否背離。

本報告為情緒面資料彙整，不含交易建議。

SENTIMENT REPORT COMPLETE
