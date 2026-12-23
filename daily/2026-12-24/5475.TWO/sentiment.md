# Sentiment — 5475.TWO 德宏興業 as of 2026-12-24

資料完整度提醒：Yahoo Finance 端點在本次執行中被代理拒絕（HTTP 403），analyst 與 institutional 明細多數無法取得，下列結論以可得資料為限，屬低信心。

## Analyst consensus

- %BUY / %HOLD / %SELL：DATA_UNAVAILABLE（`rec_summary` 回傳空陣列）
- 歷史評等變動（`recommendations`）：DATA_UNAVAILABLE（回傳空陣列）
- 目標價變動：DATA_UNAVAILABLE
- 說明：台灣櫃買中心（OTC）小型股通常無主流外資券商覆蓋，本身就可能解釋資料為空，不代表評等中性。

## Institutional flow and ownership

| 指標 | 數值 | 說明 |
|---|---|---|
| 內部人持股比例（insidersPercentHeld） | 27.93% | 高度集中，多為大股東與董監持股，非一般 insider 交易 |
| 機構持股比例（institutionsPercentHeld） | 2.73% | 占總股本比例，機構覆蓋極低 |
| 機構占流通股比例（institutionsFloatPercentHeld） | 3.79% | 流通股中機構占比偏低 |
| 機構家數（institutionsCount） | 6 | 家數少，流動性與追蹤度有限 |

- 機構持股「趨勢」（季度增減）：DATA_UNAVAILABLE（`inst_holders` 端點被代理拒絕，HTTP 403）
- 持股集中度變化（`major_holders` 僅給彙總，無歷史比較）：無法判斷近期是增持或減持
- 網路來源提到近 5 日三大法人買超約 806 張、外資買超約 791 張，但來源時間與可信度不明，未能與 Yahoo 資料交叉驗證，僅作參考

## Insider activity

- 6 個月內部人交易（`insider`）：DATA_UNAVAILABLE（回傳空陣列）
- 淨買賣金額：DATA_UNAVAILABLE，故不列 TWD 金額
- Notable：無可驗證資料

## Retail social

- Reddit（r/wallstreetbets、r/stocks）：未執行。本 ticker 為台股櫃買股，美國論壇討論度預期極低，且任務指示以 WebSearch 為主
- StockTwits / X：DATA_UNAVAILABLE（本次未查詢，無可靠來源）
- 台灣社群（WebSearch 結果，CMoney 討論區與其平台 AI 摘要）：
  - 摘要語氣偏悲觀，多數貼文擔心股價大跌後續跌，市場信心偏弱
  - 同時有貼文提到外資大量買超，但另一方認為主力帶動散戶，賣壓與情緒分歧
  - 摘要被歸納為「中性偏觀望」
  - 注意：此摘要為平台自動產生，且多數貼文時間約為 7 月，無法確認是否反映 12 月底情緒
- 量能參考：搜尋結果顯示 2026 年 10 月因連續 5 個營業日達注意交易標準而被列入注意股與處置股（2 分盤撮合），且部分交易日現股當沖比率偏高（最高見 52.49%，為 11 月 9 日的數據），顯示該期間短線投機交易比重高。此為文字來源，未做量化統計
- 主要題材（網友引用，未核實）：Q1 EPS 0.65 元、年增 103.13%；EVT 量產時程傳聞 2027 年

## Themes

1. 短線投機與處置/注意股狀態，波動大、本益比高（搜尋結果提及當日本益比約 161）
2. 外資與法人買超是否為真實長線布局，社群看法分歧
3. 主力與散戶對立敘事，賣壓與獲利了結是主要擔憂
4. EVT 等長線成長題材，多屬網友引述，可信度待查

## Net sentiment score

- 分析師面：DATA_UNAVAILABLE
- 內部人面：DATA_UNAVAILABLE
- 機構面：中性偏弱（機構覆蓋極低，但未見明確流向）
- 散戶面：中性偏觀望，語氣偏悲觀但有分歧
- 綜合：中性（信心：低。主要因分析師與內部人資料缺失，且社群來源時效不明）
- 分歧旗標（retail vs analyst）：無法判定，因 analyst 端無資料。若以散戶偏觀望對比內部人高持股，無明顯反向訊號

資料缺口與後續建議：Yahoo 端點恢復後重跑 `rec_summary`、`recommendations`、`insider`、`inst_holders`；社群面可補查 CMoney 與 PTT Stock 板近 30 日原文。

本報告僅呈現情緒資料，不構成交易建議。

摘要：5475.TWO 無分析師與內部人資料，機構覆蓋極低（6 家，持股約 2.7%），散戶語氣偏悲觀但意見分歧，綜合情緒中性，信心低。

SENTIMENT REPORT COMPLETE
